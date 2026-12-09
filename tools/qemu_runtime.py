#!/usr/bin/env python3
"""Execute the actual .032 copy fragment and tick-hook caller under -M dm32.

This is a CPU/firmware experiment, not an RF decoder or proof of OTA delivery.
The reassembly trace executes the real memcpy and real post-copy counter reload.
"""
import argparse
import hashlib
import json
import os
from pathlib import Path
import socket
import struct
import subprocess
import sys
import tempfile
import time

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'lib'))
from gdb_rsp import RspClient, read_mem, read_pc, read_all_regs
from compile_dmr_packet import BASE, BUFFER, COUNTER, make_plan
from prepare_stock_emulator import FULL_SHA

def ok(c,cmd):
    result=c.command(cmd)
    if result!='OK': raise RuntimeError(f'{cmd[:24]} -> {result}')

def reg(c,n,v): ok(c,f'P{n:x}='+struct.pack('<I',v&0xffffffff).hex())
def word(c,a): return int.from_bytes(read_mem(c,a,4),'little')
def put(c,a,b):
    for i in range(0,len(b),240):
        part=b[i:i+240]; ok(c,f'M{a+i:x},{len(part):x}:{part.hex()}')
def putword(c,a,v):put(c,a,struct.pack('<I',v&0xffffffff))

def until(c,pc):
    ok(c,f'Z0,{pc:x},2')
    try:
        stop=c.command('c')
        actual,_=read_pc(c)
        if actual!=pc: raise RuntimeError(f'expected PC {pc:#x}, got {actual:#x}: {stop}')
    finally:ok(c,f'z0,{pc:x},2')

def pause_after(c,secs):
    c.send_packet('c'); time.sleep(secs); c.sock.sendall(b'\x03'); return c.read_packet()

def freeport():
    with socket.socket() as s:s.bind(('127.0.0.1',0));return s.getsockname()[1]

def fragment(c,frames):
    # Exact instructions at 03025064..03025084; r5=struct, r2=block length,
    # source=sp+0x22. No memcpy or operating-system calls are stubbed.
    sp=0x4e000
    put(c,BASE,bytes(0x3b0));put(c,BASE+0x3b,b'\x0a')
    reg(c,89,0x80000000);reg(c,90,0x10000)
    trace=[]
    for i,frame in enumerate(frames[1:]):
        data=frame[2:];before=word(c,COUNTER)
        destination=(BUFFER+before)&0xffffffff
        put(c,sp+0x22,data)
        reg(c,14,sp);reg(c,5,BASE);reg(c,2,10);reg(c,72,0x03025064)
        until(c,0x03025084)
        got=read_mem(c,destination,10)
        # Counter is deliberately updated after the copy, so block 81 readback differs.
        if i!=81 and got!=data:raise RuntimeError(f'block {i} readback mismatch')
        trace.append(dict(block=i,destination=destination,data=data.hex(),
                          readback=got.hex(),counter_before=before,counter_after=word(c,COUNTER)))
    return trace

def tick(c,stub=None):
    code=0x43000;marker=0x43200;done=0x565f0
    if stub is not None:
        put(c,code,stub);putword(c,marker,0);putword(c,0x423ec,code)
    put(c,done,b'\x3c\x78')
    reg(c,89,0x80000000);reg(c,14,0x48000);reg(c,15,done);reg(c,72,0x10854)
    until(c,done)
    return {'counter':word(c,marker),'gpio_dr':word(c,0x14100000),
            'pc':read_pc(c)[0],'hook':word(c,0x423ec)}

def aprs(c):
    # Run the genuine prologue, overflowing memcpy and epilogue. The intervening
    # NVM/record-list operations are bypassed, so this does not establish RX reachability.
    source=0x45000;top=0x48000;done=0x565f0
    payload=bytearray(range(120))
    for r in range(4,12):struct.pack_into('<I',payload,84+4*(r-4),0xc0de0000+r)
    struct.pack_into('<I',payload,116,done)
    put(c,source,payload);put(c,done,b'\x3c\x78')
    reg(c,89,0x80000000);reg(c,90,0x10000)
    reg(c,14,top);reg(c,15,0x10000);reg(c,72,0x03061fdc)
    until(c,0x03061fe0)
    sp=read_all_regs(c)['r14']
    putword(c,sp+8,source);putword(c,sp+12,len(payload))
    reg(c,72,0x030620b4);until(c,0x030620c0)
    saved=read_mem(c,sp+16+84,36)
    reg(c,72,0x0306212e);until(c,done)
    regs=read_all_regs(c)
    return {'entry_sp':top,'frame_sp':sp,'saved_registers_hex':saved.hex(),
            'regs':regs,'passed':regs['pc']==done and all(regs[f'r{r}']==0xc0de0000+r for r in range(4,12))}

import contextlib
HOOKS={'idle': 271356, 'stat': 271360, 'switch': 272212, 'tick': 271340}
@contextlib.contextmanager
def machine(image, logfile,extra_env=None,extra_args=None):
    port=freeport();serial=freeport()
    env=dict(os.environ,DM32_ADC_CH2='0x3ff',DM32_RAM_FILL='noise:1')
    if extra_env:env.update({k:str(v) for k,v in extra_env.items()})
    cmd=[os.environ.get('QEMU_BINARY',str(ROOT/'dependencies/qemu/build/qemu-system-cskyv2')),'-M','dm32','-cpu','ck803','-L',os.environ.get('QEMU_BIOS',str(ROOT/'dependencies/qemu/pc-bios')),'-display','none','-monitor','none','-serial',f'tcp:127.0.0.1:{serial},server,nowait','-S','-gdb',f'tcp:127.0.0.1:{port}','-kernel',str(image.resolve())]
    if extra_args:cmd.extend(map(str,extra_args))
    with logfile.open('w') as log:
        p=subprocess.Popen(cmd,env=env,stdout=log,stderr=log);c=None
        try:
            for _ in range(150):
                try:c=RspClient('127.0.0.1',port,timeout=20);break
                except OSError:
                    if p.poll() is not None:raise RuntimeError('QEMU exited')
                    time.sleep(.1)
            if c is None:raise RuntimeError('GDB unavailable')
            c.command('?');until(c,0x10854);pause_after(c,2)
            yield c,serial
        finally:
            if c:c.close()
            p.terminate()
            try:p.wait(5)
            except subprocess.TimeoutExpired:p.kill();p.wait()

def state(c):
    return dict(tick=word(c,0x42408),counter=word(c,0x43200),gpio=word(c,0x14100000),
                hooks={k:word(c,v) for k,v in HOOKS.items()},
                idle_window=read_mem(c,0x423e8,40).hex(),switch_window=read_mem(c,0x42748,32).hex(),
                cps_table=read_mem(c,0x18000a84,16).hex())
def cps_query(c,port):
    from cps_client import query_reply
    c.send_packet('c')
    try:
        return query_reply(f'socket://127.0.0.1:{port}')
    finally:
        c.sock.sendall(b'\x03');c.read_packet()

def receiver(c,frames,header_copies=1,warmup_blocks=0):
    """Run complete stock header and block handlers with decoded RXBUF inputs.

    The blank-codeplug boot has ID zero. Configure its ordinary in-RAM own-ID
    field to the packet destination, and supply received CC metadata.
    The stock header handler itself sets the confirmed/sequence/bitmap state.
    """
    done=0x4f000;put(c,done,bytes.fromhex('3c78'))
    reg(c,89,0x80000000);reg(c,90,0x10000)
    cc=read_mem(c,0x33a45,1);put(c,0x3c376,cc)
    configured_id=word(c,0x33a64)
    destination=int.from_bytes(frames[warmup_blocks][2:5],'big')
    put(c,0x33a64,struct.pack('<I',destination))
    def invoke(pc,frame,r0):
        put(c,0x160004b0,frame);reg(c,14,0x4e000);reg(c,15,done);reg(c,0,r0);reg(c,72,pc);until(c,done)
    for f in frames[:warmup_blocks]:invoke(0x03024fd8,f,7)
    frames=frames[warmup_blocks:]
    for f in frames[:header_copies]:invoke(0x030249d4,f,6)
    header=read_mem(c,BASE,0x60).hex();trace=[]
    for i,f in enumerate(frames[header_copies:]):
        before=word(c,COUNTER);invoke(0x03024fd8,f,7)
        trace.append(dict(block=i,counter_before=before,counter_after=word(c,COUNTER),
                          next_sequence=read_mem(c,BASE+0x3c,1).hex(),crc9=read_mem(c,BASE+0x388,2).hex()))
    put(c,0x33a64,struct.pack('<I',configured_id))
    return {'boundary':'decoded RXBUF at 0x160004b0','configured_id_before':configured_id,'configured_id_for_test':destination,'received_cc':cc.hex(),'header_state':header,'blocks':trace}

REGS={'tick':0x42408,'current_tcb':0x42238,'work_mode':0x11000100,'l2_txrx':0x11000408,'fm_ptt':0x11000560,'dac_powerdown':0x140f0000,'dac_b':0x140f000c,'gpio_a_dr':0x140d0000,'gpio_b_dr':0x14100000,'gpio_b_input':0x14100050,'ptt_flags':0x3a270+0x14,'ptt_down_handler':0x18000838,'ptt_up_handler':0x180008a4}
def values(c):return {k:word(c,a) for k,a in REGS.items()}
