#!/usr/bin/env python3
"""Independently construct every exact message a linked agent should send."""
import argparse,json,struct
from pathlib import Path
import build_led_cps as P
from compile_dmr_packet import make_plan,sha
from build_flash_label import fnv
def stage_for_job(bundle,body,job):
 m=json.loads((bundle/'manifest.json').read_text())
 if sha(body)!=m['image_sha256']:raise ValueError('Linked installer image hash mismatch')
 base=m['base'];sectors=(len(body)+4095)//4096;raw=body+b'\xff'*((-len(body))%4096)
 stride=16 if 'activation_patches' in m else 15
 if stride==15 and job==15*sectors:return bytes.fromhex('d014')+P.store_const(P.IDLE,0)+P.imm(0,fnv(body))+P.call(m['symbols']['agent_activate'])+bytes.fromhex('9014')
 if stride==16 and 16*sectors<=job<16*sectors+2:
  code=bytearray((bundle/'activation-template.bin').read_bytes())
  for key,value in [('IMAGE_SIZE',len(body)),('IMAGE_HASH',fnv(body)),('ACTIVATE_ADDR',m['symbols']['agent_activate'])]:
   for off in m['activation_patches'][key]:struct.pack_into('<I',code,off,value)
  return bytes(code)
 sector,part=divmod(job,stride);assert sector<sectors
 if part<14:
  off=(part//2)*640;chunk=raw[sector*4096+off:sector*4096+min(off+640,4096)];mark=P.imm(2,0x42408)+P.ld(3,2)+P.imm(2,0x18004c30)+P.st(3,2)
  prefix=bytes.fromhex('d014')+P.store_const(P.IDLE,0)+mark+P.imm(0,0x18006000+off)+P.imm(1,P.STAGE+76)+P.imm(2,len(chunk))+P.call(0x2b338)+bytes.fromhex('9014');assert len(prefix)==76;return prefix+chunk
 code=bytearray((bundle/'sector-commit-template.bin').read_bytes());address=base+sector*4096
 for name,value in [('dest',address),('end',address+4096),('hash',fnv(raw[sector*4096:(sector+1)*4096]))]:
  for off in m['commit_patches'][name]:struct.pack_into('<I',code,off,value)
 return bytes(code)
def packet_for_job(bundle,body,job):
 stage=stage_for_job(bundle,body,job);p,c,f=make_plan(P.IDLE,struct.pack('<I',P.STAGE),mode='complete_exact',tail=bytes(6),stage=stage,dst=123,src=1234567,cc=1,seq=job%8);return b''.join(x[2:] for x in f[1:]),b''.join(f)
def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--bundle',type=Path,required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args();a.out.mkdir(parents=True,exist_ok=False);m=json.loads((a.bundle/'manifest.json').read_text());body=(a.bundle/'persistent-agent.bin').read_bytes();r=[]
 for job in range(m['agent_messages_per_job']):
  payload,frames=packet_for_job(a.bundle,body,job);(a.out/f'{job:02d}-dmr-records.bin').write_bytes(frames);r.append({'job':job,'payload_sha256':sha(payload),'frames_sha256':sha(frames)})
 (a.out/'manifest.json').write_text(json.dumps(r,indent=2)+'\n');print('Wrote',len(r),'exact expected packets')
if __name__=='__main__':main()
