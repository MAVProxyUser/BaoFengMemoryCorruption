	.file	"qr-screen.c"
	.text
	.align	2
	.type	draw, @function
draw:
	push	l0, l1, l2, l3, l4, l5, l6, l7, lr
	subi	sp, sp, 4
	movi	a3, 44512
	rotli	a3, a3, 3	// 356096 0x56f00
	ld.w	a1, (a3, 4)
	jbnez	a1, .L2
	movi	a3, 65535
	st.w	a3, (sp, 0)
	movi	a3, 160
	lsli a3, a3, 1
	movi	a2, 240
	mov	a0, a1
	lrw	t0, 50428776	
	jsr	t0
.L2:
	movi	l3, 65535
	lrw	l0, 50428776	
	movi	a3, 77
	movi	a2, 222
	movi	a1, 57
	movi	a0, 17
	st.w	l3, (sp, 0)
	jsr	l0
	movi	a3, 131
	lsli a3, a3, 1
	movi	a2, 222
	movi	a1, 242
	movi	a0, 17
	st.w	l3, (sp, 0)
	jsr	l0
	movi	a3, 242
	movi	a2, 37
	movi	a1, 77
	movi	a0, 17
	st.w	l3, (sp, 0)
	jsr	l0
	movi	l1, 0
	st.w	l3, (sp, 0)
	movi	a3, 242
	movi	a2, 222
	movi	a1, 77
	movi	a0, 202
	jsr	l0
	movi	l2, 77
	mov	l5, l1
	lrw	l4, .LANCHOR0
	mov	l7, l1
.L3:
	mov	l6, l2
	mov	a2, l5
	addi	l2, l2, 5
	jbr	.L7
.L10:
	mov	a2, l0
.L7:
	addu	a1, l1, a2
	lsri a3, a1, 3
	ldr.b	a3, (l4, a3 << 0)
	andi	a0, a1, 7
	zextb	a3, a3
	asr  a3, a3, a0
	andi	a1, a3, 1
	mov	l0, a2
.L5:
	addi	l0, l0, 1
	cmpnei	l0, 33
	jbf	.L4
	addu	a0, l0, l1
	lsri a3, a0, 3
	ldr.b	a3, (l4, a3 << 0)
	andi	t0, a0, 7
	zextb	a3, a3
	asr  a3, a3, t0
	andi	a0, a3, 1
	cmpne	a1, a0
	jbf	.L5
.L4:
	lsli a0, a2, 2
	addu	a0, a0, a2
	lsli a2, l0, 2
	addu	a2, a2, l0
	addi	a0, a0, 37
	addi	a2, a2, 37
	jbez	a1, .L9
	mov	a3, l7
.L6:
	st.w	a3, (sp, 0)
	mov	a1, l6
	mov	a3, l2
	lrw	t0, 50428776	
	jsr	t0
	cmpnei	l0, 33
	jbt	.L10
	cmpnei	l2, 242
	addi	l1, l1, 33
	jbt	.L3
	movi	l1, 65535
	lrw	l0, 50432176	
	st.w	l1, (sp, 0)
	movi	a3, 0
	lrw	a2, .LANCHOR0+137
	movi	a1, 24
	movi	a0, 8
	jsr	l0
	movi	a0, 145
	st.w	l1, (sp, 0)
	movi	a3, 0
	lrw	a2, .LANCHOR0+154
	movi	a1, 18
	lsli a0, a0, 1
	jsr	l0
	movi	a2, 44512
	rotli	a2, a2, 3	// 356096 0x56f00
	ld.w	a3, (a2, 4)
	addi	a3, a3, 1
	st.w	a3, (a2, 4)
	addi	sp, sp, 4
	pop	l0, l1, l2, l3, l4, l5, l6, l7, lr
.L9:
	mov	a3, l3
	jbr	.L6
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
	jbf	.L19
	movi	a2, 63712
	rotli	a2, a2, 2	// 254848 0x3e380
	ld.w	a0, (a2, 120)
	jbnez	a0, .L19
	push	lr
	st.w	a3, (a1, 0)
	lrw	a3, draw
	movi	a0, 4
	st.w	a3, (a2, 120)
	lrw	a3, 50681248	
	jsr	a3
	pop	lr
.L19:
	rts

	.size	poll, .-poll
	.section	.rodata
	.set	.LANCHOR0,. + 0
	.type	bits, @object
	.size	bits, 137
bits:
	.string	"\177"
	.string	"\223\374\2034k\bvU\201\321\355\032\024\243\333\265\335K7hJ\240\340_UU\177\200\254\332"
	.string	"}d\001|\036\313f\331\236\243OL\223y\215\273\353\016\275\255\003\221\226\023x\362y\221\277\004UR;\351\341\303\033#W'\331xyN}S\340\347\323\037\335\304\265{5\271\237dw\216\205\250\214\240:\363\351\002\303\337"
	.string	"J^\243\376\021KV\tZ\265\215\333U\224\365\243\353\321{~W\377\020\203 ~49\177\313\303\213"
.LC0:
	.string	"TACTICAL WISDUMB"
.LC1:
	.string	"SCAN FOR RESEARCH"
	.ident	"GCC: (GNU) 14.2.0"
