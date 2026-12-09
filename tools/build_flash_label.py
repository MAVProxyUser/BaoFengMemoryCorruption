#!/usr/bin/env python3
"""Build the .032 one-sector PWNT persistence payload and exact OTA frames."""
import argparse,json,struct,subprocess,os
from pathlib import Path
import build_led_cps as P
from compile_dmr_packet import ROOT,make_plan,encode_iq,sha
from prepare_stock_emulator import FULL_SHA
REPORT=0x18007000
STATUS=REPORT+8
BUFFER=0x18006000
SECTOR=0x030bc000

def fnv(data):
    v=0x811c9dc5
    for x in data:v=((v^x)*0x01000193)&0xffffffff
    return v
def assemble(out,restore=False,dry_run=False):
    stock=(ROOT/'firmware/dm32-01.01.032-stock.bin').read_bytes()
    assert sha(stock)==FULL_SHA
    sector=stock[0xbc000:0xbd000];patched=bytearray(sector);patched[0xd70:0xd74]=b'PWNT'
    assert sector[0xd70:0xd78]==b'Menu\0\0\0\0'
    assert fnv(sector)==0xab4a19b9 and fnv(patched)==0x0b7301e5
    iram=stock[0xc07d8:0xdf804]
    for addr,size,digest in ((0x1018c,16,'4d3f93a38787ce2aea61e3c22229bf15043bae6ee3320c6c034deb5de94f2fdd'),
                             (0x1019c,8,'c9da53436ec2f8c20e27320aeb9b93e119fc86ecc6ad43343a99fc6d98f6fe63'),
                             (0x2bde8,132,'21a42517c53ec45a0532bb40e44a388bec9d235ba71dfe4773be6e5c5273c0e3'),
                             (0x2beb8,200,'731a5f08bc6b45cc9dda368f052b56019032c28c7b1737c6b04a3406079dc535')):
        assert sha(iram[addr-0x10000:addr-0x10000+size])==digest,hex(addr)
    tc=Path(os.environ.get('CSKY_BINUTILS',str(ROOT/'dependencies/binutils-build')))
    subprocess.run([str(tc/'gas/as-new'),'-mcpu=ck803','-EL','--defsym',f'RESTORE={int(restore)}','--defsym',f'DRYRUN={int(dry_run)}','-o',str(out/'worker.o'),str(ROOT/'source/flash_label.S')],check=True)
    subprocess.run([str(tc/'ld/ld-new'),'-Ttext=0x43000','-e','entry','-o',str(out/'worker.elf'),str(out/'worker.o')],check=True)
    subprocess.run([str(tc/'binutils/objcopy'),'-O','binary','-j','.text',str(out/'worker.elf'),str(out/'resident-code.bin')],check=True)
    body=(out/'resident-code.bin').read_bytes()
    symbols=subprocess.check_output([str(tc/'binutils/nm-new'),'--defined-only',str(out/'worker.elf')],text=True)
    wrapper=int(next(x.split()[0] for x in symbols.splitlines() if x.split()[-1]=='cps_wrapper'),16)
    def installer(src):
        return (bytes.fromhex('d014')+P.store_const(P.IDLE,0)+P.imm(0,P.RESIDENT)+P.imm(1,src)+P.imm(2,len(body))+P.call(0x2b338)+P.store_const(REPORT,int.from_bytes(b'\x06FLD','little'))+P.store_const(REPORT+4,int.from_bytes(b'BG2!','little'))+P.store_const(STATUS,0)+P.store_const(P.CPS_TX,wrapper)+P.store_const(P.IDLE,P.RESIDENT)+bytes.fromhex('9014'))
    ins=installer(0);ins=installer(P.STAGE+len(ins));code=ins+body
    if len(code)>742:raise ValueError(f'stage is {len(code)} bytes; maximum is 742')
    return code,body,dict(stage=P.STAGE,resident=P.RESIDENT,installer_length=len(ins),resident_length=len(body),stage_sha256=sha(code),resident_sha256=sha(body),sector=SECTOR,buffer=BUFFER,status=STATUS,report=REPORT,draw_text=REPORT+0x40,cps_wrapper=wrapper,dry_run=dry_run,restore=restore,source_sector_sha256=sha(patched if restore else sector),expected_sector_sha256=sha(sector if restore else patched),erase=0x2bde8,program=0x2beb8)
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--dst',type=int,default=123);p.add_argument('--restore',action='store_true');p.add_argument('--dry-run',action='store_true');p.add_argument('--iq',choices=['sc16q11','cs8']);p.add_argument('--out',type=Path,required=True);a=p.parse_args();a.out.mkdir(parents=True,exist_ok=False)
    code,body,layout=assemble(a.out,a.restore,a.dry_run)
    plan,content,frames=make_plan(P.IDLE,struct.pack('<I',P.STAGE),mode='complete_exact',tail=bytes(6),stage=code,dst=a.dst,src=1234567,cc=1,seq=0)
    frames=[frames[1]]*64+frames
    plan.update(warmup_blocks=64,frame_kinds=['1/2_DATA']*64+['DATA_HEAD']+['1/2_DATA']*83,frame_bytes_sha256=sha(b''.join(frames)),flash_payload=layout)
    for n,b in [('rx-installer.bin',code),('dmr-message.bin',content),('dmr-records.bin',b''.join(frames))]:(a.out/n).write_bytes(b)
    if a.iq:
        plan['iq']=encode_iq(plan,frames,a.out/('transmit.'+a.iq),a.iq,.9);plan['iq']['path']='transmit.'+a.iq
    (a.out/'plan.json').write_text(json.dumps(plan,indent=2)+'\n');print(json.dumps(layout,indent=2))
if __name__=='__main__':main()
