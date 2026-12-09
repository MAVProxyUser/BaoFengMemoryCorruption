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
