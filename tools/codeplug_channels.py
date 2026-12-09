#!/usr/bin/env python3
"""List stock DM32 digital channels from a private CPS/data-flash capture."""
import argparse,json
from pathlib import Path

def text(b):return b.split(b'\0',1)[0].split(b'\xff',1)[0].decode('latin1')
def u24(b):return int.from_bytes(b[:3],'little')
def frequency(b):
    digits=b[::-1].hex()
    if any(x not in '0123456789' for x in digits):raise ValueError('invalid BCD frequency')
    return int(digits)*10
def block_map(raw):
    out={}
    for off in range(0x1000,min(len(raw),0xc9000),4096):
        b=raw[off:off+4096]
        if len(b)!=4096 or b[-1] in (0,255):continue
        if b[-1] in out:raise ValueError(f'duplicate live logical block {b[-1]:02x}')
        out[b[-1]]=b
    return out
def channel_location(n):
    if not 1<=n<=4000:raise ValueError('channel number outside 1..4000')
    return (0x12,16+(n-1)*48) if n<=84 else (0x13+(n-85)//85,((n-85)%85)*48)
def decode(raw):
    p=block_map(raw);count=int.from_bytes(p[0x12][:2],'little')
    if not 0<count<=4000:raise ValueError('invalid channel count')
    out=[]
    for n in range(1,count+1):
        bank,off=channel_location(n);b=p[bank][off:off+48]
        if b[24]>>4 not in (1,3) or not text(b[:16]):continue
        cbank=0x42 if n<=2047 else 0x43;coff=2*((n-1) if n<=2047 else (n-2048));c=p[cbank][coff:coff+2];idx=(c[0]>>4)*256+c[1]
        contact=None
        if 1<=idx<=850:
            cb=p[0x44+(idx-1)//170];pos=((idx-1)%170)*24;v=cb[pos:pos+24]
            contact={'index':idx,'name':text(v[2:18]),'id':u24(v[19:22]),'call_type':v[22]}
        ridx=b[43];ids=p[0x67];own=u24(ids[16+ridx*16:19+ridx*16]) if ridx<ids[0] else None
        out.append({'number':n,'name':text(b[:16]),'rx_hz':frequency(b[16:20]),'tx_hz':frequency(b[20:24]),'color_code':b[29]&15,'timeslot':1+((b[29]>>4)&1),'radio_id_index':ridx,'source_id':own,'contact':contact})
    return {'channel_count':count,'digital_channels':out}
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('image',type=Path);p.add_argument('--out',type=Path,required=True);a=p.parse_args();r=decode(a.image.read_bytes());a.out.parent.mkdir(parents=True,exist_ok=True);a.out.write_text(json.dumps(r,indent=2)+'\n');print(json.dumps(r,indent=2))
if __name__=='__main__':main()
