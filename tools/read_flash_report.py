#!/usr/bin/env python3
"""Read the versioned OTA flash-worker report through normal CPS PSEARCH."""
import argparse,json,struct,sys,time
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
MAGIC=b'\x06FLDBG1!'
MAGIC2=b'\x06FLDBG2!'
FIELDS=('status','initial_fnv','erase_rc','program_rc','attempts','menu_word','descriptor_mode','final_fnv')
def decode(raw):
    if not ((len(raw)==40 and raw[:8]==MAGIC) or (len(raw)==52 and raw[:8]==MAGIC2)):return {'reply_hex':raw.hex(),'error':'not a complete flash-worker report'}
    fields=FIELDS+(('cache_control','quad_enable','lcsfc_baudr') if len(raw)==52 else ())
    r=dict(zip(fields,struct.unpack('<'+'I'*len(fields),raw[8:])));r['reply_hex']=raw.hex()
    r['status_name']={0:'not started',1:'running',2:'verified',3:'sector guard rejected',4:'erase/program/readback failed',5:'read-only preflight passed'}.get(r['status'],'unknown')
    r['menu_bytes']=struct.pack('<I',r['menu_word']).decode('ascii','replace')
    for n in ('initial_fnv','final_fnv'):r[n+'_hex']=f"{r[n]:08x}"
    for n in ('erase_rc','program_rc'):r[n+'_signed']=struct.unpack('<i',struct.pack('<I',r[n]))[0]
    return r
def query(port,timeout=3):
    if '://' not in port:
        sys.path.insert(0,str(ROOT/'tools'))
        from cps_client import Port
        p=Port(port)
        try:
            p.write(b'PSEARCH');head=p.read(8,timeout)
            return head+p.read(44 if head==MAGIC2 else 32,timeout) if head in (MAGIC,MAGIC2) else head
        finally:p.close()
    import serial
    s=serial.serial_for_url(port,115200,timeout=.05,do_not_open=True);s.rts=False;s.dtr=False;s.open()
    try:
        s.reset_input_buffer();s.write(b'PSEARCH');s.flush();end=time.monotonic()+timeout;r=bytearray()
        length=8
        while len(r)<length and time.monotonic()<end:
            r.extend(s.read(length-len(r)))
            if len(r)==8:length=52 if bytes(r)==MAGIC2 else 40 if bytes(r)==MAGIC else 8
        return bytes(r)
    finally:s.close()
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--port',required=True);p.add_argument('--out',type=Path);p.add_argument('--timeout',type=float,default=3);a=p.parse_args();r=decode(query(a.port,a.timeout));text=json.dumps(r,indent=2)+'\n'
    if a.out:a.out.write_text(text)
    print(text,end='')
    if 'error' in r:raise SystemExit(1)
if __name__=='__main__':main()
