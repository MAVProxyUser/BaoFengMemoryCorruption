#!/usr/bin/env python3
"""Stage a finite channel-7 DMR transmit job using only stock decoded RX."""
import argparse,json,struct,subprocess,os
from pathlib import Path
import build_led_cps as P
from compile_dmr_packet import ROOT,make_plan,encode_iq,sha
from build_flash_label import fnv
DATA=0x18006000;REPORT=0x18007000
def save_plan(out,plan,content,frames,code=b'',iq=True):
 out.mkdir(parents=True,exist_ok=False)
 frames=[frames[1]]*64+frames
 plan.update(warmup_blocks=64,frame_kinds=['1/2_DATA']*64+['DATA_HEAD']+['1/2_DATA']*(len(frames)-65),frame_bytes_sha256=sha(b''.join(frames)))
 for n,b in [('dmr-message.bin',content),('dmr-records.bin',b''.join(frames)),('rx-installer.bin',code)]: (out/n).write_bytes(b)
 if iq:plan['iq']=encode_iq(plan,frames,out/'transmit.sc16q11','sc16q11',.9);plan['iq']['path']='transmit.sc16q11'
 (out/'plan.json').write_text(json.dumps(plan,indent=2)+'\n')
def main():
 ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--out',type=Path,required=True);ap.add_argument('--no-iq',action='store_true');ap.add_argument('--probe',action='store_true');ap.add_argument('--binutils-dir',type=Path,default=Path(os.environ.get('CSKY_BINUTILS',str(ROOT/'dependencies/binutils-build'))));a=ap.parse_args();a.out.mkdir(parents=True,exist_ok=False)
 code,body,led=P.build();second,content,frames=make_plan(P.IDLE,struct.pack('<I',P.STAGE),mode='complete_exact',tail=bytes(6),stage=code,dst=123,src=1234567,cc=1,seq=0)
 raw=b''.join(frames);assert len(raw)==1008
 (a.out/'recipient-dmr-records.bin').write_bytes(raw)
 (a.out/'recipient-plan.json').write_text(json.dumps(second,indent=2)+'\n')
 # Reuse the proven 83-block execution path for each RAM load. The short
 # returning installer copies its embedded bytes, then clears the idle hook.
 loads=[]
 for index,off in enumerate(range(0,len(raw),640)):
  chunk=raw[off:off+640]
  def loader(src):return bytes.fromhex('d014')+P.store_const(P.IDLE,0)+P.imm(0,DATA+off)+P.imm(1,src)+P.imm(2,len(chunk))+P.call(0x2b338)+bytes.fromhex('9014')
  ins=loader(0);ins=loader(P.STAGE+len(ins));loadcode=ins+chunk;assert len(loadcode)<=742
  p,c,f=make_plan(P.IDLE,struct.pack('<I',P.STAGE),mode='complete_exact',tail=bytes(6),stage=loadcode,dst=123,src=1234567,cc=1,seq=index)
  p['onehop_load']={'address':DATA+off,'length':len(chunk),'sha256':sha(chunk)}
  save_plan(a.out/f'load-{index}',p,c,f,loadcode,iq=not a.no_iq);loads.append(f'load-{index}')
 tc=a.binutils_dir
 subprocess.run([str(tc/'gas/as-new'),'-mcpu=ck803','-EL','--defsym',f'DATA_HASH={fnv(raw)}','--defsym',f'PROBE={int(a.probe)}','-o',str(a.out/'worker.o'),str(ROOT/'source/radio_to_radio_led.S')],check=True)
 subprocess.run([str(tc/'ld/ld-new'),'-Ttext=0x43000','-e','entry','-o',str(a.out/'worker.elf'),str(a.out/'worker.o')],check=True)
 subprocess.run([str(tc/'binutils/objcopy'),'-O','binary','-j','.text',str(a.out/'worker.elf'),str(a.out/'resident-code.bin')],check=True)
 body=(a.out/'resident-code.bin').read_bytes();nm=subprocess.check_output([str(tc/'binutils/nm-new'),'--defined-only',str(a.out/'worker.elf')],text=True);symbols={x.split()[-1]:int(x.split()[0],16) for x in nm.splitlines()}
 def installer(src):
  return bytes.fromhex('d014')+P.store_const(P.IDLE,0)+P.imm(0,P.RESIDENT)+P.imm(1,src)+P.imm(2,len(body))+P.call(0x2b338)+P.store_const(REPORT,int.from_bytes(b'\x06HOP','little'))+P.store_const(REPORT+4,int.from_bytes(b'DBG1','little'))+P.store_const(REPORT+8,0)+P.store_const(REPORT+12,0)+P.store_const(P.CPS_TX,symbols['cps_wrapper'])+P.store_const(P.IDLE,P.RESIDENT)+bytes.fromhex('9014')
 ins=installer(0);ins=installer(P.STAGE+len(ins));code=ins+body
 assert len(code)<=742,len(code)
 p,c,f=make_plan(P.IDLE,struct.pack('<I',P.STAGE),mode='complete_exact',tail=bytes(6),stage=code,dst=123,src=1234567,cc=1,seq=3)
 layout=dict(data=DATA,data_length=len(raw),data_fnv=f'{fnv(raw):08x}',resident=P.RESIDENT,resident_length=len(body),resident_sha256=sha(body),stage_sha256=sha(code),report=REPORT,symbols=symbols,channel=7,frequency_hz=144125000,destination=123,max_hops=1,probe=a.probe,loads=loads)
 p['onehop_payload']=layout;save_plan(a.out/'trigger',p,c,f,code,not a.no_iq)
 (a.out/'manifest.json').write_text(json.dumps(layout,indent=2)+'\n');print(json.dumps(layout,indent=2))
if __name__=='__main__':main()
