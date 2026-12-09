#!/usr/bin/env python3
"""Check firmware inventory, known anchors, scanner rejection, and code annotations."""
import argparse,hashlib,json,tempfile,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
from firmware_scan_core import image
from scan_stock_firmware import scan

def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--out',type=Path,required=True);p.add_argument('--cache',type=Path,default=ROOT/'runs/firmware-disassembly-cache');a=p.parse_args();db=json.loads((ROOT/'firmware/signatures.json').read_text());catalog=json.loads((ROOT/'firmware/catalog.json').read_text());profiles={};checks={}
 for row in catalog['images']:
  path=ROOT/'firmware'/row['path'];assert hashlib.sha256(path.read_bytes()).hexdigest()==row['sha256'];m=json.loads((ROOT/'firmware/profiles'/(path.stem+'.json')).read_text());assert m['sha256']==row['sha256'];profiles[m['version']]=m
 checks['catalog_hashes']=len(catalog['images']);checks['distinct_images']=len(profiles)
 known={'DM32.01.01.032':{'dmr.block':0x3024fd8,'dmr.buffer':0x3c02e,'os.idle_hook':0x423fc,'cps.tx_slot':0x18000a88,'flash.menu_text':0x30bcd70},'DM32.01.01.049':{'dmr.block':0x302542c,'dmr.buffer':0x3c2b6,'os.idle_hook':0x426c4,'os.tick':0x426d0},'DM32.NRFB.01.050':{'cps.transmit':0x302b960,'cps.tx_slot':0x18000a90}}
 for version,values in known.items():
  for key,addr in values.items():assert profiles[version]['symbols'][key]['address']==addr,(version,key)
 checks['known_hardware_and_duplicate_uart_anchors']=True
 assert all(m['geometry']['reassembly_core_verified'] and m['geometry']['aprs_store_layout_verified'] and m['geometry']['aprs_popup_layout_verified'] for m in profiles.values());checks['all_three_copy_layouts_verified']=True
 m=profiles['DM32.00.01.048'];assert not m['placement']['reference_flash_agent_window']['complete_image_bytes_present'];assert m['symbols']['flash.program'].get('body_present') is False;checks['truncated_image_not_invented']=True
 original=ROOT/'firmware/dm32-01.01.049-update.bin';raw=original.read_bytes()
 with tempfile.TemporaryDirectory(prefix='dm32-scanner-check-') as tmp:
  d=Path(tmp);app=d/'application.bin';app.write_bytes(raw[256:]);r=scan(app,db,a.cache)
  assert r['symbols']==profiles['DM32.01.01.049']['symbols'];checks['raw_application_equivalence']=True
  altered=bytearray(raw);off=0x30254b8-0x300c000+256;altered[off:off+32]=bytes(32);bad=d/'changed-copy.bin';bad.write_bytes(altered);r=scan(bad,db,a.cache)
  assert not r['geometry']['reassembly_core_verified'] and not r['payload_dependencies']['reassembly']['resolved'] and r['geometry']['redirected_block'] is None;checks['changed_copy_rejected']=True
  bad.write_bytes(b'not a firmware image')
  try:image(bad)
  except ValueError:checks['unknown_layout_rejected']=True
  else:raise AssertionError('unknown layout accepted')
 import inspect_dmr_packet as D,inspect_aprs_packet as A
 for rel in ['led-cps','led-049','lcd-pwned','ptt-burst','hotmic','flash-pwnt/apply','radio-to-radio-led/load-0','radio-to-radio-led/trigger']:
  path=ROOT/'payloads'/rel/'plan.json';meta=json.loads(path.read_text());r=D.inspect(path,code=True);assert r['passed'];msg=b''.join(bytes.fromhex(b['data_hex']) for b in r['messages'][-1]['blocks'])
  for region in r['machine_code']['regions']:
   data=msg[region['message_offset']:region['message_offset']+region['length']];assert hashlib.sha256(data).hexdigest()==region['sha256']
   for q in region['instructions']:
    off=q['message_offset'];b=bytes.fromhex(q['bytes']);assert msg[off:off+len(b)]==b
 r=A.inspect(ROOT/'payloads/aprs-led',code=True);assert r['passed'];checks['annotated_bytes_match_packets']=True
 import build_led_for_firmware as B,compile_dmr_packet as L,struct
 old=L.BASE,L.BUFFER,L.COUNTER
 built=[]
 try:
  for row in {r['sha256']:r for r in catalog['images']}.values():
   path=ROOT/'firmware'/row['path'];m=profiles[row['version']];code,body,layout=B.build(path,m,0x56000)
   plan,content,frames=L.make_plan(layout['idle_hook'],struct.pack('<I',layout['stage']),mode='complete_exact',tail=bytes(6),stage=code,dst=123)
   assert len(frames)==84 and content[18:18+len(code)]==code
   if row['version']=='DM32.01.01.049':
    assert code==(ROOT/'payloads/led-049/rx-installer.bin').read_bytes()
    assert b''.join([frames[1]]*64+frames)==(ROOT/'payloads/led-049/dmr-records.bin').read_bytes()
   built.append(row['version'])
 finally:L.BASE,L.BUFFER,L.COUNTER=old
 checks['led_candidates_built_from_profiles']=built;checks['led_049_matches_physical_packet']=True
 result={'passed':True,'checks':checks};a.out.parent.mkdir(parents=True,exist_ok=True);a.out.write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))
if __name__=='__main__':main()
