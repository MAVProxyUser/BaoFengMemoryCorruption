#!/usr/bin/env python3
"""Read .049 radio/GPS/RF state or enter its identified vendor update loader."""
import argparse,datetime,json,struct,sys,time
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'tools'))
from dbg2 import Link,Dbg
GPS_FIELDS='magic next reply_to attempts fixes last_tick last_fix powered phase record nblocks setup source stop_at error'.split()
REGS={'tick':0x426d0,'idle_hook':0x426c4,'deferred_ui':0x3e3f8,'own_id':0x33cd0,'rx_frequency_10hz':0x3e1dc,'tx_frequency_10hz':0x3e1e0,'tx_queue_head':0x3c778,'tx_queue_tail':0x3c77c,'call_state':0x3ba38,'call_aux':0x3ba20,'rf_state':0x3e1c0,'gpio_data':0x14020000,'gpio_direction':0x14020004,'pa_dac':0x140f000c,'l2_config':0x11000384,'l2_rx_status':0x11000390,'l2_control':0x11000400,'l2_sloton':0x11000404,'l2_txrx':0x11000408,'l2_send_type':0x11000418,'l2_status':0x1100041c}
REGS.update(rf_task_request=0x38464,rf_tx_tuning=0x38468,rf_rx_tuning=0x3846c,radio_mode_bits=0x3e1e4)
def snapshot(d,full=False,resident_bytes=1240):
 items=[(v,4)for v in REGS.values()];vals=[]
 for i in range(0,len(items),3):vals+=d.rdlist(items[i:i+3])
 r={'time':datetime.datetime.now(datetime.timezone.utc).isoformat(),'registers':{k:v[3]for k,v in zip(REGS,vals)},'gps':dict(zip(GPS_FIELDS,d.readw(0x18007000,15)))}
 h=d.readw(0x18007c00,7);r['rf_trace']=dict(zip('magic enables disables writes last_reg last_value last_tick'.split(),h));r['rf_trace']['cached_registers']={f'{n:02x}':d.readw(0x18007c1c+2*n,1,2)[0]for n in (0x30,0x38,0x39,0x47,0x50,0x52)}
 r['rf_trace']['reads']=dict(zip('count last_reg last_value last_tick'.split(),d.readw(0x18007d1c,4)));r['rf_trace']['readback']={f'{n:02x}':d.readw(0x18007d2c+2*n,1,2)[0]for n in(0x0c,0x62,0x65,0x67)}
 if full:r.update(info=d.info(),cpu=d.regs(),receive_trace=d.readw(0x18007400,14),stage_crc32=d.crc32(0x18006000,resident_bytes)[0],resident_crc32=d.crc32(0x56000,resident_bytes)[0],channel_config_hex=struct.pack('<20I',*d.readw(0x33cac,20)).hex(),call_context_hex=struct.pack('<20I',*d.readw(0x3ba20,20)).hex())
 return r
def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--port',required=True);p.add_argument('--out',type=Path);p.add_argument('--seconds',type=float,default=0);p.add_argument('--interval',type=float,default=1);p.add_argument('command',choices=['ping','snapshot','watch','bootloader']);a=p.parse_args();link=Link(a.port,timeout=2,retries=5);d=Dbg(link,chunk=32)
 try:
  if a.command=='ping':print(d.ping().decode());return
  if a.command=='bootloader':
   assert d.ping()==b'UCOS-DBG1';st,body=link.xfer(0x5f,struct.pack('<I',0x544f4f42),retry=False);assert st==0 and not body;print('Vendor loader entry acknowledged; run the bootloader flasher without probing its handshake.');return
  assert a.out is not None,'--out is required';a.out.parent.mkdir(parents=True,exist_ok=True)
  if a.command=='snapshot':r=snapshot(d,True);a.out.write_text(json.dumps(r,indent=2)+'\n');print(json.dumps(r,indent=2));return
  end=time.monotonic()+a.seconds
  with a.out.open('x')as f:
   while time.monotonic()<end:
    r=snapshot(d);f.write(json.dumps(r)+'\n');f.flush();print(json.dumps({'tick':r['registers']['tick'],'gps':r['gps'],'rf':r['rf_trace'],'l2':{k:v for k,v in r['registers'].items()if k.startswith('l2_')}}),flush=True);time.sleep(a.interval)
 finally:link.close()
if __name__=='__main__':main()
