#!/usr/bin/env python3
"""Build a guarded stock .049 display transmitter; never flashes hardware."""
import argparse,hashlib,json,os,struct,subprocess,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
R=ROOT
PATCH=Path(os.environ.get('DM32_PATCH_TOOLS',str(ROOT/'dependencies/dm32uv-re')))
sys.path.insert(0,str(PATCH/'tools/src/dm32_patch_tools'))
from build_patch import encode_branch,decode_branch
BASE=0x030e2000;LIMIT=0x030e8000;STATE=0x18007400
SHA049='03107b6f600e7fa95105af8324cff349c0f17fe30db249c14d11e79baa8da97a'
def sha(b):return hashlib.sha256(b).hexdigest()
def writej(p,j):p.write_text(json.dumps(j,indent=2)+'\n')
def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--out',type=Path,required=True);p.add_argument('--all-configured-emulation',action='store_true');p.add_argument('--serial-telemetry',action='store_true');p.add_argument('--bench-private-destination',type=int,default=0);p.add_argument('--bitmap',type=Path,default=R/'payloads/screen-receiver-049');p.add_argument('--qr',type=Path,default=R/'payloads/screen-receiver-049/qr');a=p.parse_args();assert 0<=a.bench_private_destination<0xfffff0;a.out=a.out.resolve();a.out.mkdir(parents=True,exist_ok=False)
 stock=(R/'firmware/dm32-01.01.032-stock.bin').read_bytes();update=(R/'firmware/dm32-01.01.049-update.bin').read_bytes();assert sha(update)==SHA049;assert sha(stock)=='df224c5ec2e3fb7be294b98a1e06e71b82974bd07be3c9388f307c219c74e868'
 prof=json.loads((R/'firmware/profiles/DM32.01.01.049-03107b6f600e.json').read_text());sym=lambda k:prof['symbols'][k]['address']
 body=update[256:];assert body[0x17340:0x17350]==bytes.fromhex('d2146d12618323e908006c12608363e4');base=stock[:0xc000]+body+b'\xff'*(0x100000-0xc000-len(body));assert len(base)==0x100000 and base[BASE-0x3000000:LIMIT-0x3000000]==b'\xff'*(LIMIT-BASE)
 (a.out/'stock-049-base.bin').write_bytes(base);(a.out/'stock-049-base.bin.sha256').write_text(sha(base)+'  stock-049-base.bin\n')
 m=json.loads((a.bitmap/'manifest.json').read_text());assert m['messages']==['load-00','load-01','load-02','load-03','load-04','activate']
 folders=[a.bitmap/n for n in m['messages']]+[a.qr];records=[];packet_info=[]
 for folder in folders:
  q=json.loads((folder/'plan.json').read_text());raw=(folder/'dmr-records.bin').read_bytes();assert sha(raw)==q['frame_bytes_sha256'] and q['warmup_blocks']==64 and q['dst']==123 and q['src']==1234567;assert len(raw)==148*12;records.append(raw[64*12:]);packet_info.append({'name':folder.name,'firmware':q['firmware'],'records_sha256':q['frame_bytes_sha256'],'record_count':148})
 assert len({x['firmware'] for x in packet_info})==1
 names={'OS_TICK':'os.tick','FREQUENCY_PAIR':'radio.frequency_pair','TX_QUEUE_HEAD':'dmr.tx_queue_head','TX_QUEUE_TAIL':'dmr.tx_queue_tail','SELECT_CHANNEL':'dmr.select_channel','DATA_CALL_SETUP':'dmr.data_call_setup','START_DATA_CALL':'dmr.start_data_call','POST_TX_EVENT':'dmr.post_tx_event','DEFERRED_UI':'ui.deferred_callback','POST_UI':'ui.post_event','IRQ_SAVE':'os.irq_save','IRQ_RESTORE':'os.irq_restore','TX_ALLOC':'dmr.tx_alloc','TX_ENQUEUE':'dmr.tx_enqueue'}
 names.update({'CPS_TRANSMIT':'cps.transmit','CPS_TX_SLOT':'cps.tx_slot'})
 assert base[prof['startup']['iram_flash']-0x3000000+0x1b50c:prof['startup']['iram_flash']-0x3000000+0x1b514]==bytes.fromhex('d01400e04d009014')
 h='#define SERIAL_TELEMETRY '+str(int(a.serial_telemetry))+'u\n#define BENCH_PRIVATE_DESTINATION '+str(a.bench_private_destination)+'u\n#define RF_UNMUTE 0x0002b50cu\n#define HEADER_COPIES 4u\n#define PACKET_RECORDS (147u+HEADER_COPIES)\n#define PERIOD_TICKS 18000u\n#define ALL_CHANNELS_EMULATION '+str(int(a.all_configured_emulation))+'u\n#define FLASH_READ 0x0300f780u\n#define STOP_DATA_CALL 0x03023340u\n#define LOCAL_BEEP 0x030682f8u\n#define FILL_RECT 0x03017b68u\n#define DRAW_TEXT 0x030188b0u\n'+''.join('#define '+k+' '+hex(sym(v))+'u\n' for k,v in names.items())
 h+='static const unsigned channel_number[2]={7,8};\nstatic const unsigned channel_hz[2]={144125000,145525000};\nstruct packet {const unsigned char *records;};\n'
 for i,b in enumerate(records):h+=f'static const unsigned char records_{i}[]={{'+','.join(hex(v) for v in b)+'};\n'
 h+='static const struct packet packets[]={'+','.join('{records_'+str(i)+'}' for i in range(7))+'};\n';(a.out/'display_carousel_generated.h').write_text(h)
 tc=Path(os.environ.get('CSKY_BINUTILS',str(ROOT/'dependencies/binutils-build')));gcc=Path(os.environ.get('CSKY_GCC',str(ROOT/'dependencies/gcc-build/gcc/xgcc')))
 subprocess.run([str(gcc),'-B',str(gcc.parent)+'/', '-mcpu=ck803s','-mlittle-endian','-mno-high-registers','-msoft-float','-Os','-ffreestanding','-fno-builtin','-fno-stack-protector','-I',str(a.out),'-S',str(ROOT/'source/display_carousel.c'),'-o',str(a.out/'carousel.s')],check=True)
 objects=[]
 for name,src in [('carousel',a.out/'carousel.s'),('entry',ROOT/'source/display_carousel_entry.S')]:
  obj=a.out/(name+'.o');subprocess.run([str(tc/'gas/as-new'),'-mcpu=ck803','-EL',str(src),'-o',str(obj)],check=True);objects.append(obj)
 (a.out/'carousel.ld').write_text('ENTRY(startup_entry)\nSECTIONS { . = '+hex(BASE)+'; .text : { *(.entry) *(.text*) *(.rodata*) } __image_end = .; /DISCARD/ : { *(.comment) *(.note*) *(.eh_frame*) } ASSERT(__image_end <= '+hex(LIMIT)+', "display transmitter exceeds flash window") }\n')
 elf=a.out/'carousel.elf';subprocess.run([str(tc/'ld/ld-new'),'-T',str(a.out/'carousel.ld'),'-Map',str(a.out/'carousel.map'),'-o',str(elf),*map(str,objects)],check=True);subprocess.run([str(tc/'binutils/objcopy'),'-O','binary','-j','.text',str(elf),str(a.out/'carousel.bin')],check=True)
 blob=(a.out/'carousel.bin').read_bytes();symbols={x.split()[-1]:int(x.split()[0],16) for x in subprocess.check_output([str(tc/'binutils/nm-new'),'-n',str(elf)],text=True).splitlines() if len(x.split())==3};assert symbols['startup_entry']==BASE and symbols['__image_end']==BASE+len(blob)
 start=0x0300c074;idle_flash=prof['startup']['iram_flash']+0x6ce;assert base[start-0x3000000:start-0x3000000+4]==bytes.fromhex('81e27210');assert start+2*decode_branch(bytes.fromhex('81e27210'))[1]==0x2e158;assert base[idle_flash-0x3000000:idle_flash-0x3000000+4]==bytes.fromhex('75126093')
 claims={'allocations':[{'name':'display_carousel_code','space':'flash','start':hex(BASE),'end_exclusive':hex(LIMIT),'owner':'stock .049 display transmitter','source':'display_carousel.c'},{'name':'display_carousel_state','space':'sram','start':hex(STATE),'end_exclusive':hex(STATE+0x100),'owner':'stock .049 display transmitter','source':'display_carousel.c'}]};writej(a.out/'allocations.json',claims)
 sites=[(start,bytes.fromhex('81e27210'),encode_branch(start,symbols['startup_entry'],'bsr')),(idle_flash,bytes.fromhex('75126093'),encode_branch(0x106ce,symbols['idle_entry'],'bsr'))]
 patch={'name':'display_carousel_049','description':'Fixed channel-7/channel-8 display transmitter','base_image':'stock-049-base.bin','base_sha256':sha(base),'output_image':'patched-program-memory.bin','allocations':['display_carousel_code','display_carousel_state'],'allow_occupied':[{'start':hex(x),'end_exclusive':hex(x+4),'justification':'Version-identified startup/relocated idle callback splice'} for x,_,_ in sites],'data':[{'name':'display_transmitter','addr':hex(BASE),'parts':[{'bytes':blob.hex()}]}],'splices':[{'name':'hook_'+str(i),'addr':hex(x),'expect':old.hex(),'bytes':new.hex()} for i,(x,old,new) in enumerate(sites)]};writej(a.out/'patch.json',patch)
 subprocess.run([sys.executable,str(PATCH/'tools/src/dm32_patch_tools/build_manifest_patch.py'),str(a.out/'patch.json'),'--extra-allocations',str(a.out/'allocations.json'),'--require-claims','--out',str(a.out/'checked-patch')],check=True)
 patched=(a.out/'checked-patch/patched-program-memory.bin').read_bytes();assert patched[:0xc000]==base[:0xc000] and patched[0xe8000:]==base[0xe8000:];assert patched[0xc67e6:0xc67ea]==bytes.fromhex('20e90400')
 app=patched[0xc000:0xe8000];vendor=update[:256]+app;flashable=a.out/'DM32.01.01.049-Tactical-Wisdumb-Display-Transmitter.bin';
 if not a.all_configured_emulation:flashable.write_bytes(vendor)
 (a.out/'display-transmitter-049-app.bin').write_bytes(app)
 qemu=bytearray(patched);qemu[0xc67e6:0xc67ea]=bytes.fromhex('036c036c');qemu[0xb10c:0xb110]=bytes.fromhex('ff18ffff');(a.out/'QEMU_ONLY_DO_NOT_FLASH.bin').write_bytes(qemu)
 report={'firmware':'DM32.01.01.049','receiver_firmware':packet_info[0]['firmware'],'period_seconds':180,'period_ticks':18000,'channels':[{'number':7,'frequency_hz':144125000},{'number':8,'frequency_hz':145525000}],'addressing':('private bench destination '+str(a.bench_private_destination) if a.bench_private_destination else 'selected channel TX contact')+'; fresh source ID per complete image batch','bench_private_destination':a.bench_private_destination,'serial_telemetry':a.serial_telemetry,'color_code':'selected channel','timeslot':'selected channel','transmissions_per_packet':2,'header_copies':4,'channel_settle_ticks':150,'rf_unmute':0x2b50c,'on_air_records_per_packet':151,'packets':packet_info,'flash_base':BASE,'flash_bytes':len(blob),'state':STATE,'symbols':symbols,'splices':[{'flash_address':x,'before':old.hex(),'after':new.hex()} for x,old,new in sites],'flashable_file':flashable.name,'flashable_sha256':sha(vendor),'application_bytes':len(app),'qemu_sha256':sha(qemu),'channel_policy':'all configured DMR channels; emulator only' if a.all_configured_emulation else 'physical bench channels 7 and 8, with frequency guards','status':'built; QEMU and physical transmitter verification pending'};writej(a.out/'manifest.json',report);print(json.dumps({k:v for k,v in report.items() if k not in ('symbols','packets')},indent=2))
if __name__=='__main__':main()
