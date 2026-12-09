/* Read-only receive-path instrumentation for stock DM32 .049. */
#include <stdint.h>
typedef uint32_t u32; typedef uint8_t u8;
#define W(a) (*(volatile u32 *)(a))
#define B(a) (*(volatile u8 *)(a))
struct event {u32 kind,tick,before,after,flags,slot,cc;u8 wire[12];};
struct trace {u32 magic,headers,blocks,copies,max_counter,events,header_args[4],block_args[4];struct event ring[48];};
#define S ((volatile struct trace *)0x18007400)
typedef u32 (*handler)(u32,u32,u32,u32);
static u32 hash(u32 a,u32 n){const volatile u8*p=(void*)a;u32 h=0x811c9dc5;while(n--)h=(h^*p++)*0x01000193;return h;}
static void event(u32 kind,u32 before){u32 i=S->events++%48;volatile struct event*e=&S->ring[i];e->kind=kind;e->tick=W(0x426d0);e->before=before;e->after=W(0x3c5e0);e->flags=W(0x3c604);e->slot=W(0x3be8c);e->cc=B(0x3c5fe)|((u32)B(0x33cb1)<<8);for(u32 j=0;j<12;j++)e->wire[j]=B(0x160004b0+j);}
void trace_init(void){volatile u32*p=(void*)S;for(u32 i=0;i<sizeof(*S)/4;i++)p[i]=0;S->magic=0x39545852;}
u32 trace_header(u32 a,u32 b,u32 c,u32 d){u32 before=W(0x3c5e0);S->headers++;S->header_args[0]=a;S->header_args[1]=b;S->header_args[2]=c;S->header_args[3]=d;u32 r=((handler)0x03024e28)(a,b,c,d);event(6,before);return r;}
u32 trace_block(u32 a,u32 b,u32 c,u32 d){u32 before=W(0x3c5e0);S->blocks++;S->block_args[0]=a;S->block_args[1]=b;S->block_args[2]=c;S->block_args[3]=d;u32 r=((handler)0x0302542c)(a,b,c,d);u32 after=W(0x3c5e0);if(after!=before){S->copies++;if(after<=900&&after>S->max_counter)S->max_counter=after;}if(after!=before||S->blocks%64==0)event(a,before);return r;}
void trace_cps(const void*data,u32 n){const u8*p=data;u32 same=n==8&&p[0]==6&&p[1]=='D'&&p[2]=='P'&&p[3]=='5';if(same){u32 r[24];r[0]=0x39545806;r[1]=0x21393430;r[2]=sizeof(*S);r[3]=0x3d0;r[4]=W(0x426d0);r[5]=W(0x3c5e0);r[6]=W(0x3c604);r[7]=W(0x426c4);r[8]=W(0x3e3f8);r[9]=W(0x56f04);r[10]=hash(0x18006000,3072);r[11]=hash(0x56000,552);for(u32 i=0;i<5;i++)r[12+i]=hash(0x18006000+i*640,i==4?512:640);r[17]=W(0x33cd0);r[18]=W(0x3e1dc)*10;r[19]=W(0x3e1e0)*10;r[20]=W(0x3beb0);r[21]=W(0x3be8c);r[22]=W(0x3c5f8);r[23]=W(0x33cac);((void(*)(const void*,u32))0x0302b72c)(r,sizeof(r));((void(*)(const void*,u32))0x0302b72c)((void*)S,sizeof(*S));((void(*)(const void*,u32))0x0302b72c)((void*)0x3c25c,0x3d0);
#if GPS_TRACE
u32 g[8]={0x31525047,B(0x38c6c),hash(0x18006000,1236),hash(0x56000,1236),W(0x426c4),W(0x3c28c),W(0x3e1e0)*10,W(0x33cd0)};((void(*)(const void*,u32))0x0302b72c)(g,sizeof(g));((void(*)(const void*,u32))0x0302b72c)((void*)0x18007000,256);((void(*)(const void*,u32))0x0302b72c)((void*)0x38c79,150);
#endif
return;}((void(*)(const void*,u32))0x0302b72c)(data,n);}
void trace_poll(void){if(W(0x426d0)>=300)W(0x18000a88)=(u32)trace_cps;}
