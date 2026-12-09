#!/usr/bin/env python3
"""Require native radio-to-radio RX to reach the real vendor loader handshake."""
import argparse,contextlib,json,socket,sys,time
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT/'tools'))
from qemu_runtime import machine,freeport,read_mem,word
from test_dbg2_receiver_049 import receive
def main():
 p=argparse.ArgumentParser();p.add_argument('--sender',type=Path,required=True);p.add_argument('--receiver',type=Path,required=True);p.add_argument('--spinor',type=Path,required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args();a.out.mkdir(parents=True,exist_ok=False);common={'DM32_SPINOR':a.spinor.resolve()};base=43101
 with contextlib.ExitStack()as stack:
  tx,_=stack.enter_context(machine(a.sender,a.out/'sender.log',dict(common,DM32_DMR_LINK_BIND=base,DM32_DMR_LINK_PEER=base+1,DM32_MODEM_LOG=(a.out/'sender-modem.log').resolve())))
  rx,uart=stack.enter_context(machine(a.receiver,a.out/'receiver.log',dict(common,DM32_DMR_LINK_BIND=base+1,DM32_DMR_LINK_PEER=base,DM32_MODEM_LOG=(a.out/'receiver-modem.log').resolve())))
  tx.send_packet('c');rx.send_packet('c');time.sleep(195)
  rx.sock.sendall(b'\x03');rx.read_packet();state={'registers':rx.command('g'),'idle_hook':word(rx,0x426c4),'counter':word(rx,0x3c5e0),'own_id':word(rx,0x33cd0),'loader_task_entry':word(rx,0x125a4),'stage_hex':read_mem(rx,0x3c2c8,32).hex()};rx.send_packet('c');(a.out/'state.json').write_text(json.dumps(state,indent=2)+'\n')
  with socket.create_connection(('127.0.0.1',uart),timeout=5)as s:
   s.settimeout(5);s.sendall(b'R');r1=receive(s,1);s.sendall(b'M\0\0\0\1');r2=receive(s,3);s.sendall(b'\x06');r3=receive(s,9);result={'boundary':'native two-image DMR path; no guest memory/register writes','loader_handshake':[x.hex()for x in(r1,r2,r3)]};(a.out/'result.json').write_text(json.dumps(result,indent=2)+'\n');assert(r1,r2,r3)==(b'\x06',b'M\x01\x09',b'BFUV32-V2')
 result['passed']=True;(a.out/'result.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result))
if __name__=='__main__':main()
