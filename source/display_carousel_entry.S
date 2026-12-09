.section .entry,"ax"
.global startup_entry,idle_entry
startup_entry:
 push r15
 bsr carousel_init
 lrw r3,0x2e158
 jsr r3
 pop r15
idle_entry:
 push r15
 bsr carousel_poll
 lrw r3,0x426c4
 ld.w r3,(r3,0)
 pop r15
