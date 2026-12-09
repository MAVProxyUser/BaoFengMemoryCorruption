#!/usr/bin/env python3
"""Measure consecutive OTA staging messages in a natively booted .049 receiver."""
import argparse,hashlib,json,socket,struct,sys,time
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];R=ROOT;sys.path[:0]=[str(R/'tools'),str(R/'lib')]
from qemu_runtime import machine,read_mem,word
from dmr_packets import build_confirmed_header
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--out',type=Path,required=True);p.add_argument('--spinor',type=Path,required=True);p.add_argument('--bundle',type=Path,default=R/'payloads/bitmap-screen-049-status');p.add_argument('--private',action='store_true');p.add_argument('--unique-source',action='store_true');p.add_argument('--gap',type=float,default=2);p.add_argument('--icount');p.add_argument('--header-copies',type=int,default=1);p.add_argument('--messages',type=int,choices=range(1,6),default=2);a=p.parse_args();a.out.mkdir(parents=True,exist_ok=False)
r={'boundary':'native stock .049 receiver, loopback decoded modem input, debugger reads only','private':a.private,'unique_source':a.unique_source,'gap':a.gap,'header_copies':a.header_copies,'messages':a.messages,'icount':a.icount,'receptions':[]};sock=socket.socket(socket.AF_INET,socket.SOCK_DGRAM)
with machine(ROOT/'firmware/dm32-01.01.049-emulator.bin',a.out/'receiver.log',{'DM32_SPINOR':a.spinor.resolve(),'DM32_DMR_LINK_BIND':40301,'DM32_DMR_LINK_PEER':40302,'DM32_MODEM_LOG':(a.out/'modem.log').resolve()},extra_args=['-icount',a.icount] if a.icount else None)as(c,_):
 for mi in range(a.messages):
  folder=a.bundle/('load-%02d'%mi);plan=json.loads((folder/'plan.json').read_text());raw=bytearray((folder/'dmr-records.bin').read_bytes());src=1234567+mi if a.unique_source else 1234567;raw[768:780]=build_confirmed_header(83,123 if a.private else 1,src,group=not a.private,send_seq=plan['send_seq']);target=plan['screen_load']
  for repeat in range(2):
   c.send_packet('c')
   for n in [*range(64),*([64]*a.header_copies),*range(65,148)]:sock.sendto(b'DMR2'+struct.pack('>I',145525000)+bytes([1,0,6 if n==64 else 7,12])+raw[n*12:n*12+12]+bytes(12),('127.0.0.1',40301));time.sleep(.06)
   time.sleep(a.gap);c.sock.sendall(b'\x03');c.read_packet();got=read_mem(c,target['address'],target['length']);row={'message':mi,'repeat':repeat,'source':src,'matched':hashlib.sha256(got).hexdigest()==target['sha256'],'counter':word(c,0x3c5e0),'idle':word(c,0x426c4),'header_state':read_mem(c,0x3c25c,0x60).hex(),'modem_control':hex(word(c,0x11000400)),'queue_head':hex(word(c,0x3c778)),'rx_flags':read_mem(c,0x3c604,4).hex(),'slot_state':read_mem(c,0x3be8c,20).hex(),'channel_mode':read_mem(c,0x33cac,8).hex(),'rx_type':hex(word(c,0x3beb0))};r['receptions'].append(row);(a.out/'result.json').write_text(json.dumps(r,indent=2)+'\n');print(json.dumps(row),flush=True)
r['passed']=all(any(x['message']==i and x['matched']for x in r['receptions'])for i in range(a.messages));(a.out/'result.json').write_text(json.dumps(r,indent=2)+'\n')
