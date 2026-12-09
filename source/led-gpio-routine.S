    .text
    .globl _start
    .align 2
/* tick-hook stub: alternate RED-only / GREEN-only off a divider of the tick counter so BOTH colors
   are visible (both-bits-set shows green only on this bicolor LED). counter@0x43200 also bumped for the
   oracle. caller-saved r0..r3,r12 only; rts.  SHIFT controls speed: phase flips every (1<<SHIFT) ticks. */
    .equ SHIFT, 7                 /* ~128 ticks/color (~1 s at tick rate) */
_start:
    movih   r2, 0x0004
    ori     r2, r2, 0x3200        /* &counter */
    ld.w    r3, (r2, 0)
    addi    r3, r3, 1
    st.w    r3, (r2, 0)           /* counter++ */
    lsri    r1, r3, SHIFT         /* r1 = counter >> SHIFT */
    andi    r1, r1, 1             /* phase (0/1) */
    movih   r0, 0x1410            /* GPIOB DR */
    ld.w    r12, (r0, 0)
    bclri   r12, 0                /* clear red  */
    bclri   r12, 1                /* clear green */
    cmpnei  r1, 0                 /* C = phase!=0 */
    bt      .green
    bseti   r12, 0                /* phase 0 -> RED only */
    br      .wr
.green:
    bseti   r12, 1                /* phase 1 -> GREEN only */
.wr:
    st.w    r12, (r0, 0)
    rts
