#!/usr/bin/env python3
"""Read the stock settings for bench channels 7 and 8 through CPS."""
import argparse,json,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT/'lib'))
import serial,dm32_cps_common as C
from codeplug_channels import frequency,u24
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--port',required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args();s=serial.Serial(port=None,baudrate=115200,timeout=3,exclusive=True);s.port=a.port;s.rts=False;s.dtr=False;s.open()
try:
 C.settle_after_open(s);model=C.handshake(s);version=C.decode_vframe(1,C.query_vframe(s,1));region=C.decode_vframe(10,C.query_vframe(s,10));C.enter_programming_mode(s);pages={}
 for i in range(1,min(255,region['end_addr']//4096)+1):
  tag=C.read_logical_block_id(s,i*4096)
  if tag in (0x12,0x67):pages[tag]=i*4096
 assert len(pages)==2,pages
 ids=C.read_memory(s,pages[0x67],256);rows=[]
 for n in (7,8):
  b=C.read_memory(s,pages[0x12]+16+(n-1)*48,48);idx=b[43];rows.append({'number':n,'rx_hz':frequency(b[16:20]),'tx_hz':frequency(b[20:24]),'mode':b[24]>>4,'aprs_receive':bool(b[26]&4),'color_code':b[29]&15,'timeslot':1+((b[29]>>4)&1),'radio_id_index':idx,'source_id':u24(ids[16+idx*16:19+idx*16])if idx<ids[0]else None})
 s.write(b'E');s.flush()
finally:s.close()
r={'model':model,'firmware':version,'channels':rows};a.out.parent.mkdir(parents=True,exist_ok=True);a.out.write_text(json.dumps(r,indent=2)+'\n');print(json.dumps(r,indent=2))
