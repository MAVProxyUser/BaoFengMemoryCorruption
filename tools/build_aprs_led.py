#!/usr/bin/env python3
"""Build the measured APRS popup-to-LED payload; never transmits."""
import argparse,json,struct,tempfile
from pathlib import Path
from build_led_cps import ROOT,imm,call,store_const,resident,IDLE,RESIDENT,COUNT,h
from compile_dmr_packet import BUFFER,sha
import build_aprs_packet as APRS
EXPECTED='520f29609f1ea2c3b954c1c416db82a9a472c0c187922d6289ddc6771ca6f918'
def build():
 stage=BUFFER+100;body,n,_=resident();body=body[:n]
 def stub(source):
  return imm(0,RESIDENT)+imm(1,source)+imm(2,len(body))+call(0x2b338)+store_const(COUNT,0)+store_const(IDLE,RESIDENT)+b''.join(h(0x3000|(r<<8)|(44 if r==5 else 0)) for r in range(4,12))+imm(3,0x3047d02)+bytes.fromhex('0c78')
 code=stub(0);code=stub(stage+len(code))+body
 return code,body,{'entry':stage,'return_pc':0x3047d02,'resident':RESIDENT,'idle_hook':IDLE,'stage_length':len(code),'resident_length':len(body),'stage_sha256':sha(code),'field_hex':(b'1'*52+struct.pack('<I',stage)).hex()}
def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--out',type=Path,required=True);p.add_argument('--dst',type=int,default=123);p.add_argument('--iq',choices=['sc16q11'],default='sc16q11');p.add_argument('--no-iq',action='store_true');a=p.parse_args();code,body,layout=build()
 with tempfile.TemporaryDirectory(prefix='aprs-stage-') as d:
  stage=Path(d)/'stage.bin';stage.write_bytes(code)
  APRS.build(argparse.Namespace(out=a.out,dst=a.dst,no_iq=a.no_iq,compact=True,field=3,field_hex=layout['field_hex'],fill='1',length=56,src=1234510,seq=5,append=stage,append_offset=100))
 actual=sha((a.out/'dmr-records.bin').read_bytes())
 if a.dst==123:assert actual==EXPECTED,'packet differs from measured hardware proof'
 layout.update(status='byte-identical to measured APRS LED packet' if a.dst==123 else 'retargeted APRS LED packet',frame_bytes_sha256=actual)
 (a.out/'rx-installer.bin').write_bytes(code);(a.out/'resident-code.bin').write_bytes(body);(a.out/'layout.json').write_text(json.dumps(layout,indent=2)+'\n')
if __name__=='__main__':main()
