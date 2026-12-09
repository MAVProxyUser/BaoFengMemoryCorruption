#!/usr/bin/env python3
"""Read-only .049 receive-bounds/RF diagnostic snapshot; no CPS session."""
import argparse,datetime,json,struct,time
from pathlib import Path
from dbg2 import Link,Dbg,CMD
ALLOW={CMD[k]for k in ('PING','INFO','READW','RDLIST','PEEK','REGS','FAULT_GET')}
class ReadOnly(Link):
 def xfer(self,cmd,payload=b'',**kw):
  if cmd not in ALLOW:raise RuntimeError('non-reading debugger command')
  return super().xfer(cmd,payload,**kw)
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--port',required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args();link=ReadOnly(a.port,timeout=2,retries=4);d=Dbg(link,chunk=120)
try:
 assert d.ping()==b'UCOS-DBG1';info=d.info();points={'tick':(0x426d0,4),'idle_hook':(0x426c4,4),'counter':(0x3c5e0,4),'rx_context':(0x3c604,4),'own_id':(0x33cd0,4),'configured_cc':(0x33cb1,1),'received_cc':(0x3c5fe,1),'rx_frequency_10hz':(0x3e1dc,4),'tx_frequency_10hz':(0x3e1e0,4),'aprs_receive_flags':(0x3fdc0,1),'adc_control':(0x11000074,4),'l2_rx_status':(0x11000390,4),'l2_control':(0x11000400,4),'l2_sloton':(0x11000404,4),'l2_txrx':(0x11000408,4)};vals=d.rdlist(list(points.values()));regs={k:v[3]for k,v in zip(points,vals)}
 raw=d.peek(0x18007400,56+48*40);head=struct.unpack_from('<14I',raw);events=[]
 for j in range(max(0,head[5]-48),head[5]):
  x=struct.unpack_from('<7I12s',raw,56+(j%48)*40);events.append(dict(zip(('kind','tick','before','after','flags','slot','cc'),x[:7]))|{'wire_hex':x[7].hex()})
 trace=dict(zip(('magic','headers','blocks','copies','max_counter','events'),head[:6]));trace.update(header_args=list(head[6:10]),block_args=list(head[10:14]),ring=events)
 result={'utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'boundary':'read-only DBG2; no guest or radio memory writes','info':info,'registers':regs,'receive_trace':trace,'rf_trace':d.readw(0x18007c00,7),'cpu':d.regs(),'current_fault_hex':(d.fault_get(0)or b'').hex(),'previous_fault_hex':(d.fault_get(1)or b'').hex()}
finally:link.close()
a.out.parent.mkdir(parents=True,exist_ok=True);a.out.write_text(json.dumps(result,indent=2)+'\n');print(json.dumps({'registers':regs,'receive_trace':{k:v for k,v in trace.items()if k!='ring'}},indent=2))
