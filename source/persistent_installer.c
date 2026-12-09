/* Flash-resident packet producer. Linked below the live codec boundary. */
#include <stdint.h>
#include "persistent_installer_layout.h"
typedef uint32_t u32;typedef uint8_t u8;
#define W(a) (*(volatile u32 *)(uintptr_t)(a))
#define IDLE 0x423fcu
#define BOOT_MARKER 0x43200u
#define DATA ((u8 *)0x18006000u)
#define PACKET ((u8 *)0x18005000u)
#define STAGE ((u8 *)0x18005400u)
#define MARK 0x31525053u
#define PERIOD_TICKS 30000u
struct state {u32 magic0,magic1,phase,enabled,home,target,job,record,next_due,completed,total,wait_until,last_rx,result,version,home_hz,target_hz,setup_result;};
#define S ((volatile struct state *)0x18004c00u)
enum {WAIT=1,SWITCH=2,STREAM=3,DRAIN=4,GAP=5,RETURN=6,START=7,ERROR=8};
extern u8 __image_end[];
const u32 agent_test_mode __attribute__((used,section(".rodata.testmode")))=0;
void __attribute__((noinline,noclone,used)) agent_checkpoint(void){__asm__ volatile("":::"memory");}
extern int persistent_packet(u8[830],const u8*,unsigned);
extern int persistent_record(const u8[830],unsigned,unsigned,u8[12]);
void agent_poll(void);void agent_activate(u32);void agent_restore(void);
static u32 tick(void){return W(0x42408);}
static int due(u32 now,u32 when){return (int32_t)(now-when)>=0;}
static void copy(void *dst,const void *src,u32 n){u8*d=dst;const u8*s=src;while(n--)*d++=*s++;}
static void fill(void *dst,u8 b,u32 n){u8*d=dst;while(n--)*d++=b;}
static int equal(const void *a,const void*b,u32 n){const u8*x=a,*y=b;while(n--)if(*x++!=*y++)return 0;return 1;}
static u32 fnv(const void *p,u32 n){const u8*b=p;u32 h=0x811c9dc5u;while(n--)h=(h^*b++)*0x01000193u;return h;}
static u32 image_size(void){return (u32)(uintptr_t)__image_end-IMAGE_BASE;}
static u32 sectors(void){return (image_size()+4095u)>>12;}
static u32 irq_save(void){return ((u32(*)(void))0x1018c)();}
static void irq_restore(u32 v){((void(*)(u32))0x1019c)(v);}
static int frequency(u32 hz){return W(0x3df50)==hz/10 && W(0x3df54)==hz/10;}
static int queue_empty(void){return !W(0x3c4f0)&&!W(0x3c4f4);}
static void h16(u8*p,u32 x){p[0]=x;p[1]=x>>8;}
static void le32(u8*p,u32 x){for(u32 i=0;i<4;i++)p[i]=x>>(i*8);}
static u32 imm(u8*p,u32 r,u32 v){h16(p,0xea20|r);h16(p+2,v>>16);h16(p+4,0xec00|(r<<5)|r);h16(p+6,v);return 8;}
static u32 store(u8*p,u32 a,u32 v){imm(p,2,a);imm(p+8,3,v);h16(p+16,0xb260);return 18;}
static u32 call(u8*p,u32 a){imm(p,3,a);h16(p+8,0x7bcd);return 10;}
static u32 begin(u8*p){h16(p,0x14d0);return 2+store(p+2,IDLE,0);}
static u32 finish(u8*p,u32 n){h16(p+n,0x1490);return n+2;}
static u32 loader(u32 sector,u32 part){
 u32 off=part*640,n=part==6?256:640,k=begin(STAGE);
 /* Mark receive activity so an already-installed peer postpones its job. */
 k+=imm(STAGE+k,2,0x42408);h16(STAGE+k,0x9260);k+=2;k+=imm(STAGE+k,2,0x18004c30);h16(STAGE+k,0xb260);k+=2;
 k+=imm(STAGE+k,0,0x18006000+off);k+=imm(STAGE+k,1,0x3c040+76);k+=imm(STAGE+k,2,n);k+=call(STAGE+k,0x2b338);k=finish(STAGE,k);
 if(k!=76)return 0;copy(STAGE+k,(const void *)(uintptr_t)(IMAGE_BASE+sector*4096+off),n);return k+n;
}
static u32 commit(u32 sector){
 copy(STAGE,commit_template,sizeof(commit_template));u32 addr=IMAGE_BASE+sector*4096,hash=fnv((void*)(uintptr_t)addr,4096);
 for(u32 i=0;i<sizeof(commit_dest_offsets)/sizeof(*commit_dest_offsets);i++)le32(STAGE+commit_dest_offsets[i],addr);
 for(u32 i=0;i<sizeof(commit_end_offsets)/sizeof(*commit_end_offsets);i++)le32(STAGE+commit_end_offsets[i],addr+4096);
 for(u32 i=0;i<sizeof(commit_hash_offsets)/sizeof(*commit_hash_offsets);i++)le32(STAGE+commit_hash_offsets[i],hash);
 return sizeof(commit_template);
}
static u32 activation(void){copy(STAGE,activation_template,sizeof(activation_template));le32(STAGE+ACT_IMAGE_SIZE_OFFSET,image_size());le32(STAGE+ACT_IMAGE_HASH_OFFSET,fnv((void*)IMAGE_BASE,image_size()));le32(STAGE+ACT_ACTIVATE_ADDR_OFFSET,(u32)(uintptr_t)agent_activate);return sizeof(activation_template);}
static int make_packet(u32 job){
 u32 n,total=sectors()*16;
 if(job>=total&&job<total+2)n=activation();else if(job<total){u32 sector=0,part=job;while(part>=16){part-=16;sector++;}n=part<14?loader(sector,part/2):commit(sector);}else return -1;
 return n?persistent_packet(PACKET,STAGE,n):-2;
}
static void report_init(void){fill((void*)S,0,sizeof(*S));S->magic0=0x52505306;S->magic1=0x31474244;S->enabled=1;S->version=2;S->total=sectors()*16+2;W(BOOT_MARKER)=MARK;}
void agent_cps(const void *data,u32 length){static const u8 stock[8]={6,'D','P','5','7','0','U','V'};if(length==8&&equal(data,stock,8)){data=(void*)S;length=sizeof(*S);}((void(*)(const void*,u32))0x0302b2e8)(data,length);}
static void error(u32 code){S->result=code;S->phase=RETURN;}
static void ui_job(void){
 u32 phase=S->phase;
 if(phase==RETURN){((void(*)(u32,u32))0x030576ec)(S->home,1);S->phase=WAIT;S->next_due=tick()+PERIOD_TICKS+S->total*1100+2000;return;}
 if(phase==SWITCH)((void(*)(u32,u32))0x030576ec)(S->target,1);
 if(!frequency(S->target_hz)){error(0x101);return;}
 u32 rc=((u32(*)(u32,u32,void*))0x0301db6c)(1,0,(void*)&S->setup_result);
 if(rc){error(0x200|rc);return;}
 ((void(*)(void))0x030235b8)();((void(*)(u32))0x0300d0a4)(8);S->record=0;S->phase=STREAM;
}
static void request_ui(void){if(!W(0x3e16c)){W(0x3e16c)=(u32)(uintptr_t)ui_job;((void(*)(u32))0x03054c4c)(4);}}
void agent_poll(void){
 u32 now=tick();if(W(BOOT_MARKER)!=MARK)report_init();if(!S->enabled)return;
 if(*(volatile const u32*)&agent_test_mode){if(now<500)return;for(u32 job=0;job<S->total;job++){S->job=job;S->result=make_packet(job);agent_checkpoint();}S->phase=ERROR;S->enabled=0;return;}
 if(!S->home){if(now<300)return;if(frequency(145525000)){S->home=8;S->target=7;S->home_hz=145525000;S->target_hz=144125000;}else if(frequency(144125000)){S->home=7;S->target=8;S->home_hz=144125000;S->target_hz=145525000;}else return;S->phase=WAIT;S->next_due=now+PERIOD_TICKS;W(0x18000a88)=(u32)(uintptr_t)agent_cps;}
 u32 idle=W(IDLE);if(idle&&idle!=(u32)(uintptr_t)agent_poll)return;
 if(S->phase==WAIT){if(!due(now,S->next_due)||!due(now,S->last_rx+3000))return;if(make_packet(0)){error(0x300);return;}S->job=0;S->result=0;S->phase=SWITCH;}
 if(S->phase==SWITCH||S->phase==START||S->phase==RETURN){request_ui();return;}
 if(S->phase==STREAM){
  if(!frequency(S->target_hz)){error(0x102);return;}
  if(S->record>=148){S->phase=DRAIN;S->wait_until=now+1500;return;}
  u32 flags=irq_save();u8 *slot=((u8*(*)(void))0x03028fb0)();
  if(slot){u32 i=S->record,idx=i<64?1:i-64;int kind=persistent_record(PACKET,S->job&7,idx,slot+5);if(kind<0){irq_restore(flags);error(0x301);return;}slot[3]=(u8)kind;((void(*)(void*))0x03029014)(slot);S->record=i+1;}irq_restore(flags);return;
 }
 if(S->phase==DRAIN){if(queue_empty()){S->phase=GAP;S->wait_until=now+100;}else if(due(now,S->wait_until))error(0x400);return;}
 if(S->phase==GAP&&due(now,S->wait_until)){u32 job=S->job+1;if(job>=S->total){S->completed++;S->phase=RETURN;return;}if(make_packet(job)){error(0x302);return;}S->job=job;S->phase=START;}
}
static int write_sector(u32 dest){
 for(u32 tries=0;tries<3;tries++){
  if(((u32(*)(u32,u32))0x2bde8)(dest,4096))continue;
  if(((u32(*)(u32,u32,void*))0x2beb8)(dest,4096,DATA))continue;
  W(0xe000f004)=1;if(equal((void*)(uintptr_t)dest,DATA,4096))return 1;
 }return 0;
}
static int hook_change(int restore){
 u32 h=fnv((void*)0x030c0000,4096),wanted;
 if(restore){if(h==HOOK_STOCK_OLD||h==HOOK_ALT_OLD)return 1;if(h!=HOOK_STOCK_NEW&&h!=HOOK_ALT_NEW)return 0;wanted=h==HOOK_STOCK_NEW?HOOK_STOCK_OLD:HOOK_ALT_OLD;}
 else{if(h==HOOK_STOCK_NEW||h==HOOK_ALT_NEW)return 1;if(h!=HOOK_STOCK_OLD&&h!=HOOK_ALT_OLD)return 0;wanted=h==HOOK_STOCK_OLD?HOOK_STOCK_NEW:HOOK_ALT_NEW;}
 copy(DATA,(void*)0x030c0000,4096);le32(DATA+0xea6,restore?0x93601275:HOOK_PATCH_WORD);if(fnv(DATA,4096)!=wanted)return 0;return write_sector(0x030c0000);
}
static int label_change(void){u32 h=fnv((void*)0x030bc000,4096);if(h==0x0b7301e5)return 1;if(h!=0xab4a19b9)return 0;copy(DATA,(void*)0x030bc000,4096);le32(DATA+0xd70,0x544e5750);return fnv(DATA,4096)==0x0b7301e5&&write_sector(0x030bc000);}
void agent_activate(u32 image_hash){
 if(fnv((void*)IMAGE_BASE,image_size())!=image_hash)return;
 u32 flags=irq_save();((void(*)(void))0x1023c)();int good=label_change()&&hook_change(0);((void(*)(void))0x10260)();irq_restore(flags);
 if(good){report_init();W(0x18000a88)=(u32)(uintptr_t)agent_cps;W(IDLE)=(u32)(uintptr_t)agent_poll;}
}
void agent_restore(void){u32 flags=irq_save();((void(*)(void))0x1023c)();int good=hook_change(1);((void(*)(void))0x10260)();irq_restore(flags);S->enabled=0;S->result=good?0:0x501;S->phase=ERROR;if(W(IDLE)==(u32)(uintptr_t)agent_poll)W(IDLE)=0;}
