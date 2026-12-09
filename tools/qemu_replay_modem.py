#!/usr/bin/env python3
"""Replay captured native TX modem bursts into a freshly booted stock receiver."""
import argparse,hashlib,json,socket,sys,time
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
R=ROOT
sys.path.insert(0,str(R/'tools'))
from qemu_runtime import machine,read_mem,word
p=argparse.ArgumentParser(description=__doc__)
p.add_argument('capture',type=Path);p.add_argument('--out',type=Path,required=True)
p.add_argument('--spinor',type=Path,required=True);p.add_argument('--slot',type=int,choices=(0,1));p.add_argument('--gap',type=float,default=.06);p.add_argument('--port-base',type=int,default=41101)
a=p.parse_args();a.out.mkdir(parents=True,exist_ok=False)
frames=[]
for line in a.capture.read_text().splitlines():
 item=json.loads(line);b=bytearray.fromhex(item['wire_hex'])
 if item['direction']!='sender-to-receiver' or int.from_bytes(b[4:8],'big')!=144125000:continue
 if a.slot is not None:b[9]=a.slot
 frames.append(bytes(b))
expected=(R/'payloads/bitmap-screen-049-status/screen-grey2.bin').read_bytes()
env={'DM32_SPINOR':a.spinor.resolve(),'DM32_PINSEQ':'5000:0x27:0;5005:0x26:0','DM32_DMR_LINK_BIND':a.port_base,'DM32_DMR_LINK_PEER':a.port_base+1,'DM32_GRAMDUMP':(a.out/'receiver.rgb565').resolve(),'DM32_MODEM_LOG':(a.out/'modem.log').resolve()}
sock=socket.socket(socket.AF_INET,socket.SOCK_DGRAM)
with machine(ROOT/'firmware/dm32-01.01.049-emulator.bin',a.out/'receiver.log',env)as(c,_):
 c.send_packet('c')
 for b in frames:sock.sendto(b,('127.0.0.1',a.port_base));time.sleep(a.gap)
 time.sleep(4);c.sock.sendall(b'\x03');c.read_packet()
 actual=read_mem(c,0x18006000,len(expected));r={'boundary':'captured native modem output replayed through hardware RX RAM; no debugger writes','frames':len(frames),'slot_override':a.slot,'interburst_seconds':a.gap,'idle':word(c,0x426c4),'draw_count':word(c,0x56f04),'observed_hash':word(c,0x56f08),'image_sha256':hashlib.sha256(actual).hexdigest(),'image_chunks_match':[actual[i:i+640]==expected[i:i+640]for i in range(0,len(expected),640)]}
 r['passed']=actual==expected and 0x56000<=r['idle']<0x56f00 and 0<r['draw_count']<1000000 and r['observed_hash']==1678077024
(a.out/'result.json').write_text(json.dumps(r,indent=2)+'\n');print(json.dumps(r,indent=2));raise SystemExit(0 if r['passed']else 1)
