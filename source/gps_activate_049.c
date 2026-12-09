/* Validate every staged byte before installing the GPS resident. */
#include <stdint.h>
#include "gps_activate_generated.h"
#define W(a) (*(volatile uint32_t *)(uintptr_t)(a))
void activate(void){const volatile uint8_t*p=(void*)0x18006000;uint32_t h=0x811c9dc5;for(uint32_t i=0;i<RESIDENT_BYTES;i++)h=(h^p[i])*0x01000193;W(0x426c4)=0;W(0x3c5e0)=0;*(volatile uint16_t*)0x3c606=0;W(0x18000a88)=0x0302b72c;if(h!=RESIDENT_FNV)return;((void(*)(void*,const void*,uint32_t))0x2b338)((void*)0x56000,(const void*)p,RESIDENT_BYTES);((void(*)(void))GPS_INIT)();W(0x426c4)=GPS_POLL;}
