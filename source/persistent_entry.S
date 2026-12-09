.section .entry,"ax"
.global entry
entry:
 push r15
 bsr agent_poll
 lrw r3,0x423fc
 ld.w r3,(r3,0)
 lrw r2,agent_poll
 cmpne r3,r2
 bt return_hook
 movi r3,0
return_hook:
 pop r15
