#!/usr/bin/env python3
"""Boot two DM32 images linked at the decoded modem-burst hardware boundary."""
import argparse,contextlib,json,struct,sys,time,socket,threading,select,hashlib
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];R=ROOT
sys.path.insert(0,str(R/'tools'))
from qemu_runtime import machine,read_mem,word,freeport

def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--sender',type=Path,required=True);p.add_argument('--receiver',type=Path,required=True);p.add_argument('--spinor',type=Path,required=True);p.add_argument('--sender-spinor',type=Path);p.add_argument('--out',type=Path,required=True);p.add_argument('--seconds',type=int,default=300);p.add_argument('--observe-interval',type=int,default=5);p.add_argument('--port-base',type=int,default=40181);p.add_argument('--gps-nmea',type=Path,help='feed a bounded RMC sentence into receiver UART1');p.add_argument('--icount');p.add_argument('--receiver-pins',default='5000:0x27:0;5005:0x26:0');a=p.parse_args();a.out.mkdir(parents=True,exist_ok=False)
 expected=(R/'payloads/bitmap-screen-049-status/screen-grey2.bin').read_bytes();common={'DM32_SPINOR':a.spinor.resolve()};r={'boundary':'two native firmware images; loopback UDP carries decoded modem bursts; no guest-memory or CPU-register writes','sender_sha256':hashlib.sha256(a.sender.read_bytes()).hexdigest(),'receiver_sha256':hashlib.sha256(a.receiver.read_bytes()).hexdigest(),'icount':a.icount,'samples':[]}
 stop=threading.Event();sockets=[];gps_port=freeport() if a.gps_nmea else None;gps_args=['-serial',f'tcp:127.0.0.1:{gps_port},server,nowait'] if gps_port else [];clock_args=['-icount',a.icount] if a.icount else []
 for port in (a.port_base+2,a.port_base+3):
  sock=socket.socket(socket.AF_INET,socket.SOCK_DGRAM);sock.bind(('127.0.0.1',port));sockets.append(sock)
 def bridge():
  with (a.out/'bursts.jsonl').open('w') as log:
   while not stop.is_set():
    for sock in select.select(sockets,[],[],.1)[0]:
     b,_=sock.recvfrom(4096);direction=0 if sock is sockets[0] else 1
     log.write(json.dumps({'host_monotonic_ns':time.monotonic_ns(),'direction':'sender-to-receiver' if direction==0 else 'receiver-to-sender','wire_hex':b.hex()})+'\n');log.flush();sock.sendto(b,('127.0.0.1',a.port_base+1 if direction==0 else a.port_base))
 thread=threading.Thread(target=bridge,daemon=True);thread.start()
 with contextlib.ExitStack() as stack:
  s,_=stack.enter_context(machine(a.sender,a.out/'sender.log',dict(common,DM32_SPINOR=(a.sender_spinor or a.spinor).resolve(),DM32_DMR_LINK_BIND=a.port_base,DM32_DMR_LINK_PEER=a.port_base+2,DM32_MODEM_LOG=(a.out/'sender-modem.log').resolve()),extra_args=clock_args))
  t,_=stack.enter_context(machine(a.receiver,a.out/'receiver.log',dict(common,DM32_DMR_LINK_BIND=a.port_base+1,DM32_DMR_LINK_PEER=a.port_base+3,DM32_MODEM_LOG=(a.out/'receiver-modem.log').resolve(),DM32_PINSEQ=a.receiver_pins,DM32_GRAMDUMP=(a.out/'receiver.rgb565').resolve()),extra_args=clock_args+gps_args))
  if gps_port:
   from gps_reply_packet import validate
   sentence,_=validate(a.gps_nmea.read_bytes())
   def gps_feed():
    with socket.create_connection(('127.0.0.1',gps_port))as gps:
     while not stop.wait(1):gps.sendall(sentence)
   threading.Thread(target=gps_feed,daemon=True).start()
  for elapsed in range(0,a.seconds,a.observe_interval):
   s.send_packet('c');t.send_packet('c');time.sleep(min(a.observe_interval,a.seconds-elapsed));s.sock.sendall(b'\x03');t.sock.sendall(b'\x03');s.read_packet();t.read_packet()
   row={'seconds':min(a.seconds,elapsed+a.observe_interval),'sender_state':list(struct.unpack('<15I',read_mem(s,0x18007400,60))),'sender_hz':word(s,0x3e1dc)*10,'receiver_hz':word(t,0x3e1dc)*10,'receiver_counter':word(t,0x3c5e0),'receiver_idle':word(t,0x426c4),'receiver_draw_count':word(t,0x56f04),'receiver_hash':word(t,0x56f08),'receiver_flags':read_mem(t,0x3c604,4).hex(),'receiver_slot_state':read_mem(t,0x3be8c,20).hex()};actual=read_mem(t,0x18006000,len(expected));row['image_matching_bytes']=sum(x==y for x,y in zip(actual,expected));row['image_chunks_match']=[actual[i:i+640]==expected[i:i+640] for i in range(0,len(expected),640)];r['samples'].append(row)
   if elapsed%30==0:print(json.dumps(row),flush=True)
   if 0x56000<=row['receiver_idle']<0x56f00 and 0<row['receiver_draw_count']<1000000 and row['receiver_hash']==1678077024:break
 stop.set();thread.join(2)
 for sock in sockets:sock.close()
 r['final']=row;r['passed']=0x56000<=row['receiver_idle']<0x56f00 and 0<row['receiver_draw_count']<1000000 and row['receiver_hash']==1678077024;(a.out/'result.json').write_text(json.dumps(r,indent=2)+'\n');print(json.dumps({'passed':r['passed'],'final':row},indent=2));return 0 if r['passed'] else 1
if __name__=='__main__':raise SystemExit(main())
