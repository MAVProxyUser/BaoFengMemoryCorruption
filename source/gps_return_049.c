/* RX-installed .049 GPS reporter using stock GPS state and native modem queue. */
#include <stdint.h>
#ifndef GPS_REPLY_DESTINATION
#define GPS_REPLY_DESTINATION 0u
#endif
typedef uint32_t u32;typedef uint8_t u8;
#define W(a) (*(volatile u32 *)(uintptr_t)(a))
#define B(a) (*(volatile u8 *)(uintptr_t)(a))
#define NOW W(0x426d0)
#define EMPTY (!W(0x3c778)&&!W(0x3c77c))
#define CALL(a) ((void(*)(void))(a))
struct state {u32 magic,next,reply_to,attempts,fixes,last_tick,last_fix,powered,phase,record,nblocks,setup,source,stop_at,error;u8 data[160],header[12];};
#define S ((volatile struct state*)0x18007000u)
enum {WAIT=0,START,STREAM,DRAIN,STOP};
static u32 crc16(const volatile u8*p,u32 n){u32 c=0;while(n--){c^=*p++<<8;for(u32 j=0;j<8;j++)c=((c<<1)^((c&0x8000)?0x1021:0))&65535;}return c^0x3333;}
static u32 crc9(const volatile u8*p,u32 seq){u32 c=0;for(u32 i=0;i<87;i++){u32 b=i<80?(p[i/8]>>(7-i%8))&1:(seq>>(86-i))&1,h=c>>8;c=(c<<1)&511;if(h^b)c^=0x59;}return c^0x10f;}
static u32 crc32(const volatile u8*p,u32 n){u32 c=0;for(u32 i=0;i<n;i++){c^=(u32)p[i^1]<<24;for(u32 j=0;j<8;j++)c=(c<<1)^((c&0x80000000)?0x04c11db7:0);}return c;}
static void build(void){static const u8 prefix[9]={0,0,0,0,0x12,0x27,0x7e,0x27,0x7e};static const char nofix[]="$GPTXT,01,01,02,NO FIX*3B\r\n";for(u32 i=0;i<160;i++)S->data[i]=0;for(u32 i=0;i<9;i++)S->data[i]=prefix[i];S->last_fix=B(0x38c6c);const volatile u8*p=(S->last_fix&0x40)?(void*)0x38c79:(const void*)nofix;u32 n=0;while(n<120&&p[n]){S->data[9+n]=p[n];n++;}if(S->last_fix&0x40)S->fixes++;n+=9;while((n+4)%10)S->data[n++]=0;u32 crc=crc32(S->data,n);for(u32 i=0;i<4;i++)S->data[n+i]=crc>>(8*i);S->nblocks=(n+4)/10;for(u32 i=0;i<12;i++)S->header[i]=0;S->header[0]=0x43;S->header[1]=0x30;for(u32 i=0;i<3;i++){S->header[2+i]=S->reply_to>>(16-8*i);S->header[5+i]=S->source>>(16-8*i);}S->header[8]=0x80|S->nblocks;S->header[9]=(S->attempts&7)<<4;crc=crc16(S->header,10);S->header[10]=crc>>8;S->header[11]=crc;}
static void job(void){u32 t=NOW;if(!S->powered){if((W(0x14040004)&5)!=5)((u32(*)(void))0x0301d884)();((void(*)(u32))0x030116cc)(1);S->powered=1;}if(S->phase==STOP){CALL(0x3023340)();((void(*)(u32,u32))0x3058098)(7,1);CALL(0x305b9cc)();S->phase=WAIT;return;}if(S->phase!=START||!EMPTY)return;u32 rc=((u32(*)(u32,u32,void*))0x301df4c)(1,0,(void*)&S->setup);if(rc){S->error=0x200|rc;S->phase=WAIT;return;}S->error=0;build();S->attempts++;CALL(0x2b50c)();CALL(0x3023a0c)();((void(*)(u32))0x300d0a4)(8);S->record=0;S->phase=STREAM;S->stop_at=t+2000;}
void gps_init(void){for(u32 i=0;i<sizeof(*S)/4;i++)((volatile u32*)S)[i]=0;S->magic=0x31535047;S->reply_to=GPS_REPLY_DESTINATION?GPS_REPLY_DESTINATION:W(0x3c28c);S->source=W(0x33cd0);S->next=NOW+300;}
void gps_poll(void){u32 t=NOW;S->last_tick=t;if(W(0x3e1dc)!=14412500||W(0x3e1e0)!=14412500)return;if(S->phase==WAIT&&(int32_t)(t-S->next)>=0&&EMPTY){S->next=t+1500;S->phase=START;}if(S->phase==STREAM){if(S->record>=68+S->nblocks){S->phase=DRAIN;return;}u32 f=((u32(*)(void))0x1018c)();u8*p=((u8*(*)(void))0x3029410)();if(p){u32 i=S->record,h=i>=64&&i<68,seq=i<64?0:i-68;p[3]=h?6:7;if(h){for(u32 j=0;j<12;j++)p[5+j]=S->header[j];}else{const volatile u8*d=S->data+seq*10;u32 c=crc9(d,seq);p[5]=(seq<<1)|(c>>8);p[6]=c;for(u32 j=0;j<10;j++)p[7+j]=d[j];}((void(*)(void*))0x3029474)(p);S->record++;}((void(*)(u32))0x1019c)(f);return;}if(S->phase==DRAIN&&EMPTY){S->phase=STOP;S->stop_at=t+50;}if((S->phase==START||(S->phase==STOP&&(int32_t)(t-S->stop_at)>=0))&&!W(0x3e3f8)){W(0x3e3f8)=(u32)job;((void(*)(u32))0x30555a0)(4);}}
