#!/usr/bin/env python3
"""Build uniquely identified ordinary and malformed APRS regression packets."""
import argparse,json,tempfile
from pathlib import Path
import build_aprs_packet as A
from build_aprs_led import build
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--out',type=Path,required=True);p.add_argument('--dst',type=int,default=123);p.add_argument('--marker-id',type=int,default=1234591);a=p.parse_args();a.out.mkdir(parents=True,exist_ok=False)
code,body,layout=build()
with tempfile.TemporaryDirectory(prefix='dm32-bounds-')as td:
 stage=Path(td)/'stage.bin';stage.write_bytes(code)
 for kind,src,seq,field,field_hex,compact,append in [('normal',a.marker_id+1,7,None,None,False,None),('malformed',a.marker_id,6,3,layout['field_hex'],True,stage)]:
  A.build(argparse.Namespace(out=a.out/kind,dst=a.dst,no_iq=False,compact=compact,field=field,field_hex=field_hex,fill='1',length=56 if field else 0,src=src,seq=seq,append=append,append_offset=100))
  if kind=='malformed':
   (a.out/kind/'rx-installer.bin').write_bytes(code)
   (a.out/kind/'resident-code.bin').write_bytes(body)
   (a.out/kind/'layout.json').write_text(json.dumps(layout,indent=2)+'\n')
(a.out/'manifest.json').write_text(json.dumps({'destination':a.dst,'normal_source_id':a.marker_id+1,'malformed_source_id':a.marker_id,'malformed_field_hex':layout['field_hex']},indent=2)+'\n')
