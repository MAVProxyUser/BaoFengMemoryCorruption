#include <stdint.h>
typedef uint32_t u32;typedef uint8_t u8;
#define W(a) (*(volatile u32 *)(a))
#define RECT ((void(*)(u32,u32,u32,u32,u32))0x03017b68)
#define POST ((void(*)(u32))0x030555a0)
static const u8 *const pixels=(const u8 *)0x18006000;
static unsigned grey(unsigned i){return (pixels[i>>2]>>((i&3)*2))&3;}
static void draw(void){
 u32 h=0x811c9dc5;for(unsigned i=0;i<3072;i++)h=(h^pixels[i])*0x01000193;
 W(0x56f08)=h;if(h!=0x64056c60u)return;
 for(unsigned y=0;y<128;y++)for(unsigned x=0;x<96;){
  unsigned start=x,g=grey(y*96+x);do{x++;}while(x<96&&grey(y*96+x)==g);
  unsigned v=g*85,c=((v>>3)<<11)|((v>>2)<<5)|(v>>3);
  RECT(start*5/2,y*5/2,x*5/2,(y+1)*5/2,c);
 }W(0x56f04)++;
}
void poll(void){u32 phase=W(0x426d0)>>7;if(phase==W(0x56f00)||W(0x3e3f8))return;W(0x56f00)=phase;W(0x3e3f8)=(u32)draw;POST(4);}

void cps_reply(const void *data,u32 length){
 static const u8 identity[8]={6,'D','P','5','7','0','U','V'};const u8 *s=data;unsigned i=0;
 if(length==8){for(;i<8&&s[i]==identity[i];i++);}
 if(i==8){volatile u32 *r=(volatile u32 *)0x56f20u;u32 h=0x811c9dc5,ch=h,left=640,index=8;for(i=0;i<3072;i++){h=(h^pixels[i])*0x01000193;ch=(ch^pixels[i])*0x01000193;if(--left==0||i==3071){r[index++]=ch;ch=0x811c9dc5;left=640;}}r[0]=0x504d4206;r[1]=0x21393430u;r[2]=h;r[3]=0x64056c60u;r[4]=W(0x56f04u);r[5]=W(0x426c4u);r[6]=W(0x3e3f8u);r[7]=W(0x426d0u);data=(const void *)r;length=52;}
 ((void(*)(const void*,u32))0x302b72cu)(data,length);
}
