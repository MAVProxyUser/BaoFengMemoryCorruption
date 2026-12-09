/* Stock .049 display transmitter. The flashed build is bench-channel scoped. */
#include <stdint.h>
#include "display_carousel_generated.h"
typedef uint32_t u32;typedef uint8_t u8;
#ifndef W
#define W(a) (*(volatile u32 *)(uintptr_t)(a))
#endif
struct state {u32 magic,phase,channel_index,display,packet,repeat,record,next_due,started,wait_until,completed,error,setup_result,records_queued,last_tick;u32 channel,rx_hz,tx_hz,destination,source,group,cc,slot,screen_second,channel_count,beeps,prng,configured_source;};
#ifndef CAROUSEL_STATE
#define CAROUSEL_STATE 0x18007400u
#endif
#define S ((volatile struct state *)CAROUSEL_STATE)
#define READ ((void(*)(u32,u32,void*,u32))FLASH_READ)
#define RECT ((void(*)(u32,u32,u32,u32,u32))FILL_RECT)
#define TEXT ((void(*)(u32,u32,const char*,u32,u32))DRAW_TEXT)
enum {WAIT=1,SELECT=2,START=3,STREAM=4,DRAIN=5,GAP=6,STOP=7,SETTLE=8};
static u32 now(void){return W(OS_TICK);}
static int due(u32 t,u32 d){return (int32_t)(t-d)>=0;}
static int frequency(void){return W(FREQUENCY_PAIR)==S->rx_hz/10&&W(FREQUENCY_PAIR+4)==S->tx_hz/10;}
static int empty(void){return !W(TX_QUEUE_HEAD)&&!W(TX_QUEUE_TAIL);}
static const struct packet *packet(void){return &packets[S->display?6:S->packet];}
static void retry(u32 error){S->error=error;S->phase=WAIT;S->next_due=now()+PERIOD_TICKS;}
static u32 le24(const u8*p){return p[0]|((u32)p[1]<<8)|((u32)p[2]<<16);}
static u32 bcd(const u8*p){u32 v=0;for(int i=3;i>=0;i--){if((p[i]&15)>9||(p[i]>>4)>9)return 0;v=v*100+(p[i]>>4)*10+(p[i]&15);}return v*10;}
static int read_channel(u32 n){
 u8 b[48],c[24];u32 bank=n<=84?0x12:0x13+(n-85)/85,off=n<=84?16+(n-1)*48:((n-85)%85)*48;
 READ(bank,off,b,48);u32 mode=b[24]>>4;if(mode!=1&&mode!=3)return 0;
 u32 rx=bcd(b+16),tx=bcd(b+20);if(!rx||!tx)return 0;
 if(!ALL_CHANNELS_EMULATION&& !((n==7&&rx==144125000&&tx==144125000)||(n==8&&rx==145525000&&tx==145525000)))return 0;
 READ(n<=2047?0x42:0x43,2*(n<=2047?n-1:n-2048),c,2);u32 ci=(c[0]>>4)*256+c[1];if(!ci||ci>850)return 0;
 READ(0x44+(ci-1)/170,((ci-1)%170)*24,c,24);u32 dest=le24(c+19),group=c[22]==4;
 if(BENCH_PRIVATE_DESTINATION){dest=BENCH_PRIVATE_DESTINATION;group=0;}
 READ(0x67,16+(u32)b[43]*16,c,3);u32 src=le24(c);if(!src||!dest)return 0;
 S->channel=n;S->rx_hz=rx;S->tx_hz=tx;S->destination=dest;S->configured_source=src;S->group=group;S->cc=b[29]&15;S->slot=1+((b[29]>>4)&1);return 1;
}
static void new_source(void){u32 x=S->prng;if(!x)x=0x9e3779b9u^now()^W(0x14000004u)^S->configured_source;if(!x)x=0x6d2b79f5u;do{x^=x<<13;x^=x>>17;x^=x<<5;S->source=1+x%0xffffeeu;}while(S->source==S->configured_source||S->source==S->destination);S->prng=x;}
static int next_channel(void){u8 c[2];READ(0x12,0,c,2);u32 count=c[0]|((u32)c[1]<<8);if(!count||count>4000)return 0;S->channel_count=count;u32 n=S->channel_index;for(u32 i=0;i<count;i++){if(++n>count)n=1;if(read_channel(n)){S->channel_index=n;return 1;}}return 0;}
static char *decimal(char*p,u32 n){char r[10];u32 i=0;do{r[i++]=(char)('0'+n%10);n/=10;}while(n);while(i)*p++=r[--i];*p=0;return p;}
static char *append(char*p,const char*s){while(*s)*p++=*s++;*p=0;return p;}
static void screen(void){char line[40],*p;u32 remain=due(now(),S->next_due)?0:(S->next_due-now()+99)/100;
 RECT(0,151,240,303,0);TEXT(156,8,"TACTICAL WISDUMB",0xffff,0);
 p=append(line,S->phase==WAIT?"NEXT IN ":"SENDING ");if(S->phase==WAIT){p=decimal(p,remain/60);*p++=':';*p++='0'+remain%60/10;*p++='0'+remain%10;*p=0;}else p=decimal(p,S->packet+1);TEXT(180,8,line,0xffff,0);
 p=append(line,"CH ");p=decimal(p,S->channel);p=append(p,"  ");p=decimal(p,S->tx_hz/1000000);*p++='.';u32 f=S->tx_hz/1000%1000;*p++='0'+f/100;*p++='0'+f/10%10;*p++='0'+f%10;*p=0;TEXT(204,8,line,0xffff,0);
 TEXT(228,8,S->display?"QR CODE":"GREYSCALE ART",0xffff,0);
 p=append(line,"CC ");p=decimal(p,S->cc);p=append(p," TS ");p=decimal(p,S->slot);p=append(p," ID ");decimal(p,S->destination);TEXT(252,8,line,0xffff,0);
 p=append(line,S->error?"ERROR ":"TXID ");if(!S->error&&!S->source)p=append(p,"AUTO");else p=decimal(p,S->error?S->error:S->source);if(!S->error){p=append(p," #");decimal(p,S->completed);}TEXT(276,8,line,0xffff,0);
}
static void header(u8*p){p[0]=(p[0]&0x7f)|(S->group?0x80:0);u32 d=S->destination,s=S->source;for(u32 i=0;i<3;i++){p[2+i]=d>>(16-8*i);p[5+i]=s>>(16-8*i);}u32 crc=0;for(u32 i=0;i<10;i++){crc^=(u32)p[i]<<8;for(u32 j=0;j<8;j++)crc=((crc<<1)^((crc&0x8000)?0x1021:0))&65535;}crc^=0x3333;p[10]=crc>>8;p[11]=crc;}
void carousel_init(void){volatile u32*p=(volatile u32*)S;for(u32 i=0;i<sizeof(*S)/4;i++)p[i]=0;S->magic=0x31535754;S->phase=WAIT;S->channel_index=6;S->next_due=PERIOD_TICKS;S->screen_second=~0u;}
void carousel_cps(const void*data,u32 length){static const u8 stock[8]={6,'D','P','5','7','0','U','V'};const u8*p=data;u32 same=length==8;for(u32 i=0;same&&i<8;i++)if(p[i]!=stock[i])same=0;if(same){u8 reply[8+sizeof(*S)];static const u8 tag[8]={6,'T','W','S','0','4','9','!'};for(u32 i=0;i<8;i++)reply[i]=tag[i];for(u32 i=0;i<sizeof(*S);i++)reply[8+i]=((volatile u8*)S)[i];((void(*)(const void*,u32))CPS_TRANSMIT)(reply,sizeof(reply));return;}((void(*)(const void*,u32))CPS_TRANSMIT)(data,length);}
static void telemetry(u32 t){
#if SERIAL_TELEMETRY
 static const u8 stock[8]={6,'D','P','5','7','0','U','V'};
 if(t>=300&&(u32)(t-W(0x180074f0u))>=100){W(0x180074f0u)=t;carousel_cps(stock,8);}
#else
 (void)t;
#endif
}
static void ui_job(void){
 u32 phase=S->phase;
 if(phase==STOP){((void(*)(void))STOP_DATA_CALL)();S->phase=GAP;S->wait_until=now()+100;return;}
 if(phase!=WAIT&&phase!=SELECT&&phase!=START)return;
 if(phase==WAIT){if(!S->channel){u32 old=S->channel_index;next_channel();S->channel_index=old;}screen();return;}
 if(phase==SELECT){if(!next_channel()){retry(0x100);screen();return;}new_source();((void(*)(void))LOCAL_BEEP)();S->beeps++;((void(*)(u32,u32))SELECT_CHANNEL)(S->channel,1);S->wait_until=now()+150;S->phase=SETTLE;screen();return;}
 screen();if(phase!=START)return;
 if(!frequency()){retry(0x101);return;}if(!empty())return;
 u32 rc=((u32(*)(u32,u32,void*))DATA_CALL_SETUP)(1,0,(void*)&S->setup_result);
 if(rc){if(due(now(),S->wait_until))retry(0x200|rc);return;}
 ((void(*)(void))RF_UNMUTE)();((void(*)(void))START_DATA_CALL)();((void(*)(u32))POST_TX_EVENT)(8);S->record=0;S->wait_until=now()+2500;S->phase=STREAM;
}
static void request_ui(void){if(!W(DEFERRED_UI)){W(DEFERRED_UI)=(u32)(uintptr_t)ui_job;((void(*)(u32))POST_UI)(4);}}
void carousel_poll(void){u32 t=now();S->last_tick=t;telemetry(t);if(t>=300)W(CPS_TX_SLOT)=(u32)(uintptr_t)carousel_cps;
 if(S->phase==WAIT&&due(t,S->next_due)&&empty()){S->started=t;S->next_due=t+PERIOD_TICKS;S->packet=0;S->repeat=0;S->error=0;S->wait_until=t+2000;S->phase=SELECT;}
 if(S->phase==SETTLE&&due(t,S->wait_until)){S->phase=START;S->wait_until=t+2000;}
 if(S->phase==SELECT||S->phase==START||(S->phase==STOP&&due(t,S->wait_until))){request_ui();return;}
 if(S->phase==WAIT&&t>=300&&S->screen_second!=t/100){S->screen_second=t/100;request_ui();}
 if(S->phase==STREAM){if(!frequency()){retry(0x102);return;}if(S->record>=PACKET_RECORDS){S->phase=DRAIN;S->wait_until=t+2000;return;}
 u32 flags=((u32(*)(void))IRQ_SAVE)();u8*slot=((u8*(*)(void))TX_ALLOC)();if(slot){u32 i=S->record,is_header=i>=64&&i<64+HEADER_COPIES,index=i<64?1:is_header?0:i-64-HEADER_COPIES+1;const u8*src=packet()->records+12*index;slot[3]=is_header?6:7;for(u32 n=0;n<12;n++)slot[5+n]=src[n];if(is_header)header(slot+5);((void(*)(void*))TX_ENQUEUE)(slot);S->record=i+1;S->records_queued++;}((void(*)(u32))IRQ_RESTORE)(flags);if(due(t,S->wait_until))retry(0x301);return;}
 if(S->phase==DRAIN){if(empty()){S->phase=STOP;S->wait_until=t+10;}else if(due(t,S->wait_until))retry(0x302);return;}
 if(S->phase==GAP&&due(t,S->wait_until)){if(++S->repeat<2){S->phase=START;S->wait_until=t+2000;return;}S->repeat=0;if(!S->display&&++S->packet<6){S->phase=START;S->wait_until=t+2000;return;}S->completed++;S->display^=1;S->channel=0;S->phase=WAIT;if(due(t,S->next_due))S->next_due=t+100;}
}
