#include <stdint.h>
typedef uint32_t u32;typedef uint8_t u8;
#define W(a) (*(volatile u32 *)(a))
#define RECT ((void(*)(u32,u32,u32,u32,u32))0x3017b68)
#define TEXT ((void(*)(u32,u32,const char*,u32,u32))0x30188b0)
#define POST ((void(*)(u32))0x30555a0)
static const u8 bits[]={127,0,147,252,131,52,107,8,118,85,129,209,237,26,20,163,219,181,221,75,55,104,74,160,224,95,85,85,127,128,172,218,0,125,100,1,124,30,203,102,217,158,163,79,76,147,121,141,187,235,14,189,173,3,145,150,19,120,242,121,145,191,4,85,82,59,233,225,195,27,35,87,39,217,120,121,78,125,83,224,231,211,31,221,196,181,123,53,185,159,100,119,142,133,168,140,160,58,243,233,2,195,223,0,74,94,163,254,17,75,86,9,90,181,141,219,85,148,245,163,235,209,123,126,87,255,16,131,32,126,52,57,127,203,195,139,0};
static unsigned black(unsigned x,unsigned y){unsigned i=y*33+x;return (bits[i>>3]>>(i&7))&1;}
static void draw(void){
 if(!W(0x56f00+4))RECT(0,0,240,320,0xffff);
 RECT(37-4*5,77-4*5,37+(33+4)*5,77,0xffff);
 RECT(37-4*5,77+33*5,37+(33+4)*5,77+(33+4)*5,0xffff);
 RECT(37-4*5,77,37,77+33*5,0xffff);
 RECT(37+33*5,77,37+(33+4)*5,77+33*5,0xffff);
 for(unsigned y=0;y<33;y++)for(unsigned x=0;x<33;){
  unsigned start=x,g=black(x,y);do{x++;}while(x<33&&black(x,y)==g);
  RECT(37+start*5,77+y*5,37+x*5,77+(y+1)*5,g?0:0xffff);
 }
 TEXT(8,24,"TACTICAL WISDUMB",0,0xffff);TEXT(290,18,"SCAN FOR RESEARCH",0,0xffff);
 W(0x56f00+4)++;
}
void poll(void){u32 phase=W(0x426d0)>>7;if(phase==W(0x56f00)||W(0x3e3f8))return;W(0x56f00)=phase;W(0x3e3f8)=(u32)draw;POST(4);}
