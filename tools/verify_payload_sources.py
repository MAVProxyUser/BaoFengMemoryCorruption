#!/usr/bin/env python3
"""Verify the standalone codec, payload sources and archived packet formats."""
import argparse,ast,hashlib,json,struct,subprocess,sys,tempfile
from pathlib import Path
import compile_dmr_packet as L
import build_led_cps as P
import build_lcd_pwned as S
import build_ptt as T
from inspect_dmr_packet import inspect,read_plan,burst_fields
from reproduce_dmr_packet import rebuild
import payload_catalog as C

def main():
 ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--with-toolchain',action='store_true');ap.add_argument('--out',type=Path);a=ap.parse_args();rows=[]
 for f in [*(L.ROOT/'tools').glob('*.py'),*(L.ROOT/'lib').glob('*.py')]:ast.parse(f.read_text(),filename=str(f))
 for n in C.PLANS:C.check(n)
 with tempfile.TemporaryDirectory(prefix='dm32-verify-') as tmp:
  temp=Path(tmp);specs=[('led',P.build()[0]),('screen',S.build()[0]),('tx',T.build()[0]),('hotmic',T.build(True)[0])]
  if a.with_toolchain:
   for script,folder,args in [('build_qr_screen_049.py','qr-screen-049',['--no-iq']),('build_qr_screen_049.py','qr-screen-049-steady',['--no-iq','--steady','--restore-cps']),('build_qr_screen_049.py','qr-screen-049-replace-bitmap',['--no-iq','--restore-cps']),('build_bitmap_screen_049.py','bitmap-screen-049',[]),('build_bitmap_screen_049.py','bitmap-screen-049-status',['--cps-report'])]:
    subprocess.run([sys.executable,str(L.ROOT/'tools'/script),'--out',str(temp/folder),*args],check=True,stdout=subprocess.DEVNULL)
    reference=L.ROOT/'payloads'/folder
    for path in reference.rglob('dmr-records.bin'):assert path.read_bytes()==(temp/folder/path.relative_to(reference)).read_bytes(),str(path)
    rows.append({'payload':folder,'source_matches':True})
   from build_flash_label import assemble
   for key,restore,dry in [('flash',False,False),('flash-probe',False,True),('flash-restore',True,False)]:
    out=temp/key;out.mkdir();specs.append((key,assemble(out,restore,dry)[0]))
  for key,stage in specs:
   recorded=json.loads(C.plan_path(key).read_text());_,_,frames=L.make_plan(P.IDLE,struct.pack('<I',P.STAGE),mode='complete_exact',tail=bytes(6),stage=stage,dst=123)
   assert stage==bytes.fromhex(recorded['staged_hex']),key+' code differs'
   assert L.sha(b''.join([frames[1]]*64+frames))==recorded['frame_bytes_sha256'],key+' packet differs'
   rows.append({'payload':key,'source_matches':True})
  import build_aprs_led as APRS
  from inspect_aprs_packet import inspect as inspect_aprs
  acode,abody,alayout=APRS.build();reference=L.ROOT/'payloads/aprs-led'
  assert acode==(reference/'rx-installer.bin').read_bytes() and abody==(reference/'resident-code.bin').read_bytes()
  subprocess.run([sys.executable,str(L.ROOT/'tools/build_aprs_led.py'),'--no-iq','--out',str(temp/'aprs')],check=True,stdout=subprocess.DEVNULL)
  for filename in ['dmr-records.bin','dmr-message.bin','aprs-content.bin','rx-installer.bin','resident-code.bin']:assert (temp/'aprs'/filename).read_bytes()==(reference/filename).read_bytes(),filename
  assert inspect_aprs(temp/'aprs')['passed']
  subprocess.run([sys.executable,str(L.ROOT/'tools/build_aprs_led.py'),'--no-iq','--dst','456','--out',str(temp/'aprs-retarget')],check=True,stdout=subprocess.DEVNULL)
  ar=inspect_aprs(temp/'aprs-retarget');assert ar['passed'] and ar['destination']==456
  rows.append({'payload':'aprs-led','source_matches':True,'retarget_verified':True})
  import build_led_049 as V49
  code49,body49=V49.build(L.ROOT/'firmware/dm32-01.01.049-update.bin');ref49=L.ROOT/'payloads/led-049'
  assert code49==(ref49/'rx-installer.bin').read_bytes() and body49==(ref49/'resident-code.bin').read_bytes()
  subprocess.run([sys.executable,str(L.ROOT/'tools/build_led_049.py'),'--no-iq','--out',str(temp/'led-049')],check=True,stdout=subprocess.DEVNULL)
  assert (temp/'led-049/dmr-records.bin').read_bytes()==(ref49/'dmr-records.bin').read_bytes()
  trace49=inspect(ref49/'plan.json');assert trace49['passed'] and trace49['messages'][-1]['blocks'][82]['copy_address']=='0x000426c4'
  rows.append({'payload':'led-049','source_matches':True,'redirected_copy_verified':True})
  count=0
  for path in sorted((L.ROOT/'payloads').rglob('*plan.json'))+sorted((L.ROOT/'archive/packets').rglob('plan.json')):
   meta=json.loads(path.read_text())
   if meta.get('schema')!='dm32-packet-lab/1':continue
   r=inspect(path);assert r['passed'],str(path)
   p=rebuild(path,temp/f'packet-{count}');assert p['frame_bytes_sha256']==meta['frame_bytes_sha256'];count+=1
   m,frames,kinds=read_plan(path)
   for raw,kind in set(zip(frames,kinds)):burst_fields(raw,kind,m['cc'])
  src=C.plan_path('screen');changed=rebuild(src,temp/'retarget',dst=456,src=654321,seq=7);r=inspect(temp/'retarget/plan.json');h=r['messages'][-1]
  assert r['passed'] and (h['destination'],h['source'],h['send_seq'])==(456,654321,7)
  assert changed['staged_hex']==json.loads(src.read_text())['staged_hex']
  assert len(S.build('HELLO',270,6,0xf800,0)[0])==712
  assert T.build(hold_ticks=512)[2]['nominal_hold_ticks']==512
  meta,frames,kinds=read_plan(src);bad=temp/'bad';bad.mkdir();raw=bytearray(b''.join(frames));raw[-1]^=1;meta['frame_bytes_sha256']=L.sha(raw);(bad/'dmr-records.bin').write_bytes(raw);(bad/'plan.json').write_text(json.dumps(meta));assert not inspect(bad/'plan.json')['passed']
  if a.with_toolchain:
   subprocess.run([sys.executable,str(L.ROOT/'tools/build_radio_to_radio_led.py'),'--no-iq','--out',str(temp/'onehop')],check=True,stdout=subprocess.DEVNULL)
   ref=L.ROOT/'payloads/radio-to-radio-led'
   for n in ['load-0','load-1','trigger']:assert (temp/'onehop'/n/'dmr-records.bin').read_bytes()==(ref/n/'dmr-records.bin').read_bytes(),n
   assert (temp/'onehop/recipient-dmr-records.bin').read_bytes()==(ref/'recipient-dmr-records.bin').read_bytes()
   rows.append({'payload':'radio-to-radio-led','source_matches':True})
   for script,folder in [('build_led_primitive.py','led-primitive'),('build_persistent_installer.py','installer-source')]:
    subprocess.run([sys.executable,str(L.ROOT/'tools'/script),'--out',str(temp/folder)],check=True,stdout=subprocess.DEVNULL)
   rows.append({'payload':'persistent-installer','source_matches':True})
 from compare_installer_decode import compare
 comparison=compare(L.ROOT/'proofs/persistent-installer/decoded-transfer/dsd.log',L.ROOT/'payloads/persistent-installer')
 assert comparison['passed'],comparison
 report={'passed':True,'with_toolchain':a.with_toolchain,'packet_plans':count+1,'reassembly_packet_plans':count,'aprs_packet_plans':1,'payloads':rows,'installer_messages':comparison['matched_jobs'],'negative_crc_check':True,'parameter_checks':True}
 if a.out:a.out.parent.mkdir(parents=True,exist_ok=True);a.out.write_text(json.dumps(report,indent=2)+'\n')
 print(json.dumps(report,indent=2))
if __name__=='__main__':main()
