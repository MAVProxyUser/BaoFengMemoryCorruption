/* Read-only observation hooks; no payload or stock radio state is written. */
#include <stdint.h>
typedef uint32_t u32; typedef uint16_t u16;
#define W(a) (*(volatile u32 *)(uintptr_t)(a))
struct rf_trace {u32 magic,enables,disables,writes,last_reg,last_value,last_tick;u16 regs[128];u32 reads,last_read_reg,last_read_value,last_read_tick;u16 read_regs[128];};
#define R ((volatile struct rf_trace*)0x18007c00u)
#define rf_enable_original ((void(*)(void))0x2b440)
#define rf_disable_original ((void(*)(void))0x2b4a0)
#define rf_write_original ((void(*)(u32,u32))0x2c2f4)
#define rf_read_original ((u32(*)(u32))0x2c33c)
void rf_trace_init(void){for(u32 i=0;i<sizeof(*R)/4;i++)((volatile u32*)R)[i]=0;R->magic=0x39544652;}
void trace_rf_enable(void){R->enables++;R->last_tick=W(0x426d0);rf_enable_original();}
void trace_rf_disable(void){R->disables++;R->last_tick=W(0x426d0);rf_disable_original();}
void trace_rf_write(u32 reg,u32 value){R->writes++;R->last_reg=reg;R->last_value=value;R->last_tick=W(0x426d0);if(reg<128)R->regs[reg]=(u16)value;rf_write_original(reg,value);}
u32 trace_rf_read(u32 reg){u32 value=rf_read_original(reg);R->reads++;R->last_read_reg=reg;R->last_read_value=value;R->last_read_tick=W(0x426d0);if(reg<128)R->read_regs[reg]=(u16)value;return value;}
