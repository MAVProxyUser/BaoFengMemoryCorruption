#!/usr/bin/env python3
"""Prove an RX-installed GPS resident returns through two native modem paths."""
import argparse,contextlib,json,socket,struct,threading,select,sys,time,hashlib
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];R=ROOT;sys.path.insert(0,str(R/'tools'))
from qemu_runtime import machine,read_mem,word,freeport
from gps_reply_packet import validate

def main():
 p=argparse.ArgumentParser();p.add_argument('--sender',type=Path,required=True);p.add_argument('--receiver',type=Path,default=ROOT/'firmware/dm32-01.01.049-emulator.bin');p.add_argument('--spinor',type=Path,required=True);p.add_argument('--nmea',type=Path,required=True);p.add_argument('--out',type=Path,required=True);p.add_argument('--seconds',type=int,default=150);p.add_argument('--resident-bytes',type=int,default=1240);p.add_argument('--port-base',type=int,default=42301);a=p.parse_args();a.out.mkdir(parents=True,exist_ok=False);stop=threading.Event();gps_ready=threading.Event();socks=[];uart=freeport();sentence,fix=validate(a.nmea.read_bytes());rows=[];burstcount=[0,0]
 for n in (2,3):s=socket.socket(socket.AF_INET,socket.SOCK_DGRAM);s.bind(('127.0.0.1',a.port_base+n));socks.append(s)
 def bridge():
  with(a.out/'bursts.jsonl').open('w')as f:
   while not stop.is_set():
    for s in select.select(socks,[],[],.1)[0]:
     b,_=s.recvfrom(4096);d=0 if s is socks[0]else 1;burstcount[d]+=1;f.write(json.dumps({'host_monotonic_ns':time.monotonic_ns(),'direction':'sender-to-receiver'if d==0 else'receiver-to-sender','wire_hex':b.hex()})+'\n');f.flush();s.sendto(b,('127.0.0.1',a.port_base+1 if d==0 else a.port_base))
 bridge_thread=threading.Thread(target=bridge,daemon=True);bridge_thread.start();common={'DM32_SPINOR':a.spinor.resolve()}
 with contextlib.ExitStack()as stack:
  s,_=stack.enter_context(machine(a.sender,a.out/'sender.log',dict(common,DM32_DMR_LINK_BIND=a.port_base,DM32_DMR_LINK_PEER=a.port_base+2,DM32_MODEM_LOG=(a.out/'sender-modem.log').resolve())))
  t,_=stack.enter_context(machine(a.receiver,a.out/'receiver.log',dict(common,DM32_DMR_LINK_BIND=a.port_base+1,DM32_DMR_LINK_PEER=a.port_base+3,DM32_MODEM_LOG=(a.out/'receiver-modem.log').resolve(),DM32_PINSEQ='5000:0x27:0;5005:0x26:0'),extra_args=['-serial',f'tcp:127.0.0.1:{uart},server,nowait']))
  gps=socket.create_connection(('127.0.0.1',uart))
  def feed():
   while not stop.is_set() and not gps_ready.wait(.2):pass
   if stop.is_set():return
   while not stop.is_set():
    for ch in sentence:
     if stop.wait(.002):return
     gps.sendall(bytes([ch]))
    if stop.wait(1):return
  threading.Thread(target=feed,daemon=True).start()
  for elapsed in range(0,a.seconds,5):
   s.send_packet('c');t.send_packet('c');time.sleep(5);s.sock.sendall(b'\x03');t.sock.sendall(b'\x03');s.read_packet();t.read_packet();ss=struct.unpack('<16I',read_mem(s,0x18007400,64));rs=struct.unpack('<8I',read_mem(t,0x18007000,32));row={'seconds':elapsed+5,'sender':list(ss),'receiver':list(rs),'nmea':read_mem(s,0x180074e0,128).split(b'\0')[0].decode('ascii','replace'),'gps_ring':read_mem(t,0x2ff80,8).hex(),'gps_ring_start':read_mem(t,0x386a4,100).hex(),'gps_flags':read_mem(t,0x38c6c,1).hex(),'gps_rmc':read_mem(t,0x38c79,150).split(b'\0')[0].decode('ascii','replace'),'sender_adc_control':hex(word(s,0x11000074)),'receiver_adc_control':hex(word(t,0x11000074)),'receiver_hz':word(t,0x3e1dc)*10,'receiver_idle':hex(word(t,0x426c4)),'receiver_counter':word(t,0x3c5e0),'resident_bytes':a.resident_bytes,'staged_sha256':hashlib.sha256(read_mem(t,0x18006000,a.resident_bytes)).hexdigest(),'resident_sha256':hashlib.sha256(read_mem(t,0x56000,a.resident_bytes)).hexdigest(),'bursts':list(burstcount)};rows.append(row);print(json.dumps(row),flush=True)
   if rs[0]==0x31535047 and rs[7]:gps_ready.set()
   if ss[12]>=3:break
  stop.set();gps.close()
 bridge_thread.join(2)
 for s in socks:s.close()
 passed=rows[-1]['sender'][12]>=3 and rows[-1]['nmea']==sentence.strip().decode();r={'passed':passed,'boundary':'two native firmware images, GPS UART input, loopback DMR2 modem link; no guest memory or register writes','sender_sha256':hashlib.sha256(a.sender.read_bytes()).hexdigest(),'receiver_sha256':hashlib.sha256(a.receiver.read_bytes()).hexdigest(),'synthetic_fix':fix,'samples':rows};(a.out/'result.json').write_text(json.dumps(r,indent=2)+'\n');return 0 if passed else 1
if __name__=='__main__':raise SystemExit(main())
