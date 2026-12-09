	.file	"qr-screen.c"
	.text
	.align	2
	.type	draw, @function
draw:
	push	l0, l1, l2, l3, l4, l5, l6, lr
	subi	sp, sp, 4
	movi	l0, 65535
	movi	a1, 0
	movi	a3, 160
	mov	a0, a1
	lrw	t0, 50428776	
	lsli a3, a3, 1
	movi	a2, 240
	st.w	l0, (sp, 0)
	jsr	t0
	lrw	l1, 50432176	
	movi	a3, 0
	lrw	a2, .LANCHOR0
	movi	a1, 24
	movi	a0, 8
	st.w	l0, (sp, 0)
	jsr	l1
	movi	a0, 145
	st.w	l0, (sp, 0)
	movi	a3, 0
	lrw	a2, .LANCHOR0+17
	movi	a1, 18
	lsli a0, a0, 1
	movi	l2, 0
	jsr	l1
	lrw	l3, .LANCHOR0+35
	movi	l1, 77
	mov	l6, l2
.L2:
	mov	l5, l1
	movi	t0, 0
	addi	l1, l1, 5
	lrw	l4, 50428776	
.L6:
	addu	a2, t0, l2
	lsri a3, a2, 3
	ldr.b	a3, (l3, a3 << 0)
	andi	a1, a2, 7
	zextb	a3, a3
	asr  a3, a3, a1
	andi	a2, a3, 1
	jbnez	a2, .L8
	addi	t0, t0, 1
.L4:
	cmpnei	t0, 33
	jbt	.L6
	cmpnei	l1, 242
	addi	l2, l2, 33
	jbt	.L2
	movi	a2, 44512
	rotli	a2, a2, 3	// 356096 0x56f00
	ld.w	a3, (a2, 4)
	addi	a3, a3, 1
	st.w	a3, (a2, 4)
	addi	sp, sp, 4
	pop	l0, l1, l2, l3, l4, l5, l6, lr
.L8:
	mov	l0, t0
.L3:
	addi	l0, l0, 1
	cmpnei	l0, 33
	jbf	.L5
	addu	a2, l0, l2
	lsri a3, a2, 3
	ldr.b	a3, (l3, a3 << 0)
	andi	a1, a2, 7
	zextb	a3, a3
	asr  a3, a3, a1
	andi	a2, a3, 1
	jbnez	a2, .L3
.L5:
	lsli a0, t0, 2
	lsli a2, l0, 2
	addu	a0, a0, t0
	addu	a2, a2, l0
	st.w	l6, (sp, 0)
	mov	a3, l1
	addi	a2, a2, 37
	mov	a1, l5
	addi	a0, a0, 37
	jsr	l4
	mov	t0, l0
	jbr	.L4
	.size	draw, .-draw
	.align	2
	.global	poll
	.type	poll, @function
poll:
	movi	a3, 9856
	bseti	a3, a3, 18	// 272000 0x42680
	movi	a1, 44512
	rotli	a1, a1, 3	// 356096 0x56f00
	ld.w	a3, (a3, 80)
	lsri a3, a3, 7
	ld.w	a2, (a1, 0)
	cmpne	a2, a3
	jbf	.L18
	movi	a2, 63712
	rotli	a2, a2, 2	// 254848 0x3e380
	ld.w	a0, (a2, 120)
	jbnez	a0, .L18
	push	lr
	st.w	a3, (a1, 0)
	lrw	a3, draw
	movi	a0, 4
	st.w	a3, (a2, 120)
	lrw	a3, 50681248	
	jsr	a3
	pop	lr
.L18:
	rts

	.size	poll, .-poll
	.section	.rodata
	.set	.LANCHOR0,. + 0
.LC0:
	.string	"TACTICAL WISDUMB"
.LC1:
	.string	"SCAN FOR RESEARCH"
	.type	bits, @object
	.size	bits, 137
bits:
	.string	"\177"
	.string	"\223\374\2034k\bvU\201\321\355\032\024\243\333\265\335K7hJ\240\340_UU\177\200\254\332"
	.string	"}d\001|\036\313f\331\236\243OL\223y\215\273\353\016\275\255\003\221\226\023x\362y\221\277\004UR;\351\341\303\033#W'\331xyN}S\340\347\323\037\335\304\265{5\271\237dw\216\205\250\214\240:\363\351\002\303\337"
	.string	"J^\243\376\021KV\tZ\265\215\333U\224\365\243\353\321{~W\377\020\203 ~49\177\313\303\213"
	.ident	"GCC: (GNU) 14.2.0"
