/* One finite, addressed DMR transmit job on stock .032. */
.text
.align 2
.global entry,cps_wrapper,switch_channel
.equ DATA,0x18006000
.equ REPORT,0x18007000
.equ PHASE,REPORT+8
.equ INDEX,REPORT+12
.equ IDLE,0x423fc
.equ DEFCB,0x3e16c
.ifndef PROBE
.equ PROBE,0
.endif
.macro call_abs target
 lrw r12,\target
 jsr r12
.endm
entry:
 push r4-r8,r15
 lrw r4,PHASE
 ld.w r3,(r4,0)
 cmpnei r3,0
 bt streaming
 lrw r0,DATA
 lrw r1,DATA+1008
 lrw r2,0x811c9dc5
 lrw r3,0x01000193
hash:
 ld.b r12,(r0,0)
 xor r2,r12
 mult r2,r3
 addi r0,1
 cmpne r0,r1
 bt hash
 st.w r2,(r4,8)
 lrw r3,DATA_HASH
 cmpne r2,r3
 bt bad_hash
 .if PROBE
 movi r3,6
 st.w r3,(r4,0)
 br stop
 .endif
 lrw r2,DEFCB
 ld.w r3,(r2,0)
 cmpnei r3,0
 bt done
 movi r3,1
 st.w r3,(r4,0)
 lrw r3,switch_channel
 st.w r3,(r2,0)
 movi r0,4
 call_abs 0x03054c4c
 br done
bad_hash:
 movi r3,4
 st.w r3,(r4,0)
 br stop
streaming:
 cmpnei r3,2
 bt done
 /* Recheck every burst: ordinary UI activity may reload a channel. */
 lrw r2,0x3df50
 ld.w r0,(r2,0)
 ld.w r1,(r2,4)
 lrw r3,14412500
 cmpne r0,r3
 bt lost_frequency
 cmpne r1,r3
 bt lost_frequency
 ld.w r5,(r4,4)
 lrw r3,148
 cmphs r5,r3
 bt finished
 call_abs 0x1018c
 mov r6,r0
 call_abs 0x03028fb0
 mov r7,r0
 cmpnei r0,0
 bf restore_irq
 /* 64 harmless data bursts acquire sync, then the exact 84 records. */
 movi r2,7
 movi r3,64
 cmphs r5,r3
 bt actual
 lrw r1,DATA+12
 br copy
actual:
 mov r1,r5
 subi r1,64
 cmpnei r1,0
 bt kind_ready
 movi r2,6
kind_ready:
 movi r3,12
 mult r1,r3
 lrw r3,DATA
 addu r1,r3
copy:
 st.b r2,(r7,3)
 addi r0,r7,5
 movi r2,12
 call_abs 0x2b338
 mov r0,r7
 call_abs 0x03029014
 addi r5,1
 st.w r5,(r4,4)
restore_irq:
 mov r0,r6
 call_abs 0x1019c
 br done
finished:
 movi r3,3
 st.w r3,(r4,0)
 br stop
lost_frequency:
 movi r3,5
 st.w r3,(r4,0)
stop:
 lrw r2,IDLE
 movi r3,0
 st.w r3,(r2,0)
done:
 pop r4-r8,r15

switch_channel:
 push r4,r15
 movi r0,7
 movi r1,1
 call_abs 0x030576ec
 lrw r4,PHASE
 lrw r2,0x3df50
 ld.w r0,(r2,0)
 ld.w r1,(r2,4)
 st.w r0,(r4,12)
 st.w r1,(r4,16)
 lrw r3,14412500
 cmpne r0,r3
 bt wrong_frequency
 cmpne r1,r3
 bt wrong_frequency
 /* Match the stock simplex data-send setup before feeding its queue. */
 movi r0,1
 movi r1,0
 lrw r2,REPORT+28
 call_abs 0x0301db6c
 cmpnei r0,0
 bt start_failed
 call_abs 0x030235b8
 movi r0,8
 call_abs 0x0300d0a4
 movi r3,2
 br channel_done
start_failed:
 movi r3,7
 br channel_done
wrong_frequency:
 movi r3,5
channel_done:
 st.w r3,(r4,0)
 pop r4,r15

cps_wrapper:
 cmpnei r1,8
 bt forward
 mov r2,r0
 lrw r3,stock_reply
 movi r13,8
check:
 ld.b r12,(r2,0)
 ld.b r1,(r3,0)
 cmpne r12,r1
 bt mismatch
 addi r2,1
 addi r3,1
 subi r13,1
 cmpnei r13,0
 bt check
 lrw r0,REPORT
 movi r1,32
 br forward
mismatch:
 movi r1,8
forward:
 lrw r3,0x0302b2e8
 jmp r3
stock_reply:
 .byte 6
 .ascii "DP570UV"
