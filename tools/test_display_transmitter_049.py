#!/usr/bin/env python3
"""Run the actual scheduler C against a 50-record, 60-ms consumer contract."""
import argparse,json,shutil,struct,subprocess
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
R=ROOT
HOST=r'''#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <assert.h>
struct state;extern struct state host_state;
static uint32_t *host_word(uint32_t);
static uint32_t host_irq(void);static void host_restore(uint32_t);
static unsigned char *host_alloc(void);static void host_enqueue(void*);
static void host_select(uint32_t,uint32_t);static uint32_t host_setup(uint32_t,uint32_t,void*);
static void host_read(uint32_t,uint32_t,void*,uint32_t);static void host_beep(void);static void host_rect(uint32_t,uint32_t,uint32_t,uint32_t,uint32_t);static void host_text(uint32_t,uint32_t,const char*,uint32_t,uint32_t);static void host_cps(const void*,uint32_t);
static void host_unmute(void);static void host_stop(void);static void host_start(void);static void host_event(uint32_t);static void host_post(uint32_t);
#define W(a) (*host_word(a))
#define CAROUSEL_STATE (&host_state)
#include "display_carousel.c"
struct state host_state;
static uint32_t cps_v,beeps_v,telemetry_v,timer_v=0x12345678;
static unsigned char codeplug[0x1000000];
static uint32_t tick_v,freq_v=14552500,deferred_v,head_v,tail_v,queued,selected=8,setup_count,channel_ready,muted;
static unsigned char slot[36];static FILE *capture;
static uint32_t *host_word(uint32_t a){
 if(a==0x180074f0u)return &telemetry_v;if(a==0x14000004u)return &timer_v;if(a==CPS_TX_SLOT)return &cps_v;if(a==OS_TICK)return &tick_v;if(a==FREQUENCY_PAIR||a==FREQUENCY_PAIR+4)return &freq_v;
 if(a==DEFERRED_UI)return &deferred_v;if(a==TX_QUEUE_HEAD)return &head_v;if(a==TX_QUEUE_TAIL)return &tail_v;abort();
}
static uint32_t host_irq(void){return 0;}static void host_restore(uint32_t f){assert(!f);}
static unsigned char *host_alloc(void){return queued<50?slot:0;}
static void host_enqueue(void*p){assert(p==slot&&queued<50);queued++;head_v=tail_v=queued;fwrite(&selected,4,1,capture);fwrite(slot+3,1,1,capture);fwrite(slot+5,12,1,capture);}
static void host_select(uint32_t ch,uint32_t reload){assert(reload==1&&(ch==7||ch==8));selected=ch;freq_v=ch==7?14412500:14552500;channel_ready=tick_v+150;printf("SELECT %u %u\n",tick_v,ch);}
static uint32_t host_setup(uint32_t a,uint32_t b,void*p){assert(a==1&&!b&&!queued&&tick_v>=channel_ready);*(uint32_t*)p=0;setup_count++;return 0;}
static void host_read(uint32_t bank,uint32_t off,void*p,uint32_t n){for(unsigned i=0x1000;i<0xc9000;i+=4096)if(codeplug[i+4095]==bank){for(unsigned j=0;j<n;j++)((unsigned char*)p)[j]=codeplug[i+off+j];return;}abort();}
static void host_beep(void){beeps_v++;muted=1;}static void host_rect(uint32_t a,uint32_t b,uint32_t c,uint32_t d,uint32_t e){}static void host_text(uint32_t a,uint32_t b,const char*c,uint32_t d,uint32_t e){}static void host_cps(const void*a,uint32_t b){}
static void host_unmute(void){muted=0;}static void host_stop(void){assert(!queued);}static void host_start(void){assert(!muted);}static void host_event(uint32_t n){assert(n==8);}
static void host_post(uint32_t n){assert(n==4);deferred_v=0;ui_job();}
int main(int argc,char**argv){assert(argc==3);FILE*f=fopen(argv[2],"rb");assert(f);assert(fread(codeplug,1,sizeof(codeplug),f)>=0xc9000);fclose(f);capture=fopen(argv[1],"wb");assert(capture);carousel_init();
 for(tick_v=0;tick_v<90000&&S->completed<4;tick_v++){
  if(tick_v%6==0&&queued){queued--;head_v=tail_v=queued;}
  for(unsigned n=0;n<32;n++)carousel_poll();
  assert(!S->error);
 }
 fclose(capture);assert(S->completed==4&&S->records_queued==28*PACKET_RECORDS&&setup_count==28&&!queued&&beeps_v==4);
 printf("RESULT %u %u %u %u\n",S->completed,S->records_queued,setup_count,tick_v);return 0;
}
'''
def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--all-configured',action='store_true');p.add_argument('--bitmap',type=Path,default=R/'payloads/screen-receiver-049');p.add_argument('--qr',type=Path,default=R/'payloads/screen-receiver-049/qr');p.add_argument('--spinor',type=Path,required=True);p.add_argument('--bundle',type=Path,required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args();a.out.mkdir(parents=True,exist_ok=False)
 manifest=json.loads((a.bundle/'manifest.json').read_text());private=manifest.get('bench_private_destination',0)
 h=(a.bundle/'display_carousel_generated.h').read_text();mapping={'RF_UNMUTE':'host_unmute','IRQ_SAVE':'host_irq','IRQ_RESTORE':'host_restore','TX_ALLOC':'host_alloc','TX_ENQUEUE':'host_enqueue','SELECT_CHANNEL':'host_select','DATA_CALL_SETUP':'host_setup','START_DATA_CALL':'host_start','STOP_DATA_CALL':'host_stop','POST_TX_EVENT':'host_event','POST_UI':'host_post','FLASH_READ':'host_read','LOCAL_BEEP':'host_beep','FILL_RECT':'host_rect','DRAW_TEXT':'host_text','CPS_TRANSMIT':'host_cps'}
 import re
 for key,value in mapping.items():h=re.sub(r'^#define '+key+r' .+$','#define '+key+' ((uintptr_t)'+value+')',h,flags=re.M)
 (a.out/'display_carousel_generated.h').write_text(h);shutil.copy2(ROOT/'source/display_carousel.c',a.out/'display_carousel.c');host=HOST
 if a.all_configured:
  import sys;sys.path.insert(0,str(ROOT/'tools'));from codeplug_channels import decode
  channels=decode(a.spinor.read_bytes())['digital_channels'];channels=sorted(channels,key=lambda x:(x['number']<=6,x['number']));cycles=len(channels);packets=sum(12 if i%2==0 else 2 for i in range(cycles));total=packets*151
  host=host.replace('freq_v=14552500','freq_v=14552500,txfreq_v=14552500').replace('if(a==FREQUENCY_PAIR||a==FREQUENCY_PAIR+4)return &freq_v;','if(a==FREQUENCY_PAIR)return &freq_v;if(a==FREQUENCY_PAIR+4)return &txfreq_v;').replace('(ch==7||ch==8)','ch>=1&&ch<=4000').replace('freq_v=ch==7?14412500:14552500;','freq_v=S->rx_hz/10;txfreq_v=S->tx_hz/10;').replace('tick_v<90000&&S->completed<4',f'tick_v<{(cycles+1)*18000}&&S->completed<{cycles}').replace('S->completed==4&&S->records_queued==28*PACKET_RECORDS&&setup_count==28&&!queued&&beeps_v==4',f'S->completed=={cycles}&&S->records_queued=={total}&&setup_count=={packets}&&!queued&&beeps_v=={cycles}')
 (a.out/'host.c').write_text(host)
 subprocess.run(['cc','-std=c11','-O2','-Wall','-Wextra','-Wno-misleading-indentation','-Wno-unused-parameter',str(a.out/'host.c'),'-o',str(a.out/'scheduler-test')],check=True)
 run=subprocess.run([str(a.out/'scheduler-test'),str(a.out/'transmitted.bin'),str(a.spinor)],check=True,text=True,capture_output=True);raw=(a.out/'transmitted.bin').read_bytes();assert len(raw)==(total if a.all_configured else 4228)*17
 import sys;sys.path.insert(0,str(R/'lib'));import dmr_packets as D
 sys.path.insert(0,str(ROOT/'tools'));from codeplug_channels import decode
 inventory=decode(a.spinor.read_bytes())['digital_channels'];by_number={x['number']:x for x in inventory}
 if not a.all_configured:channels=[by_number[n] for n in (7,8,7,8)];total=4228;packets=28
 expected=[];source_ids=[];cursor=0
 for i,ch in enumerate(channels):
  received=raw[(cursor+64)*17+5:(cursor+64)*17+17];source=int.from_bytes(received[5:8],'big');assert 0<source<0xfffff0 and source not in (ch['source_id'],private or ch['contact']['id']);assert source not in source_ids;source_ids.append(source)
  folders=[a.qr] if i%2 else [*(a.bitmap/('load-%02d'%j) for j in range(5)),a.bitmap/'activate']
  for folder in folders:
   q=json.loads((folder/'plan.json').read_text());frames=bytearray((folder/'dmr-records.bin').read_bytes());frames[768:780]=D.build_confirmed_header(83,private or ch['contact']['id'],source,group=False if private else ch['contact']['call_type']==4,send_seq=q['send_seq'])
   for repeat in range(2):
    for j in [*range(64),*([64]*4),*range(65,148)]:expected.append(struct.pack('<I',ch['number'])+bytes([6 if j==64 else 7])+frames[12*j:12*j+12])
   cursor+=302
 assert raw==b''.join(expected),'queued bytes differ from expected headers and measured payload bodies'
 switches=[list(map(int,line.split()[1:])) for line in run.stdout.splitlines() if line.startswith('SELECT ')];assert switches==[[18000*(i+1),ch['number']] for i,ch in enumerate(channels)]
 r={'passed':True,'boundary':'actual sender C and private codeplug; capacity-50 queue contract; no RF','bench_private_destination':private,'records_compared':total,'packets_compared':packets,'switches_tick_channel':switches,'batch_source_ids':source_ids,'stdout':run.stdout};(a.out/'result.json').write_text(json.dumps(r,indent=2)+'\n');print(json.dumps(r,indent=2))

if __name__=='__main__':main()
