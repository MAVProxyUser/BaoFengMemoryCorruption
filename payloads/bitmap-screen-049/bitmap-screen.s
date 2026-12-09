	.file	"bitmap-screen.c"
	.text
	.align	2
	.type	draw, @function
draw:
	movi	a2, 49155
	rotli	a2, a2, 13	// 402677760 0x18006000
	lrw	a1, -2128831035	
	movih	t0, 256
	addi	t0, t0, 403	// 16777619 0x1000193
	lrw	a0, 402680832	
.L2:
	ld.b	a3, (a2, 0)
	addi	a2, a2, 1
	cmpne	a2, a0
	xor	a3, a3, a1
	mult	a1, a3, t0
	jbt	.L2
	movi	a2, 44512
	rotli	a2, a2, 3	// 356096 0x56f00
	st.w	a1, (a2, 8)
	lrw	a2, -359522784	
	cmpne	a3, a2
	jbt	.L16
	push	l0, l1, l2, l3, l4, l5, l6, l7, lr
	subi	sp, sp, 4
	movi	l1, 0
	mov	l2, l1
	mov	l4, l1
	movi	l3, 49155
	rotli	l3, l3, 13	// 402677760 0x18006000
	lrw	l7, 50428776	
.L4:
	lsri l6, l2, 1
	addi	l2, l2, 5
	lsri l5, l2, 1
	mov	a1, l4
	jbr	.L7
.L9:
	mov	a1, l0
.L7:
	addu	a0, a1, l1
	lsri a3, a0, 2
	andi	a2, a0, 3
	ldr.b	a3, (a3, l3 << 0)
	addu	a2, a2, a2
	zextb	a3, a3
	asr  a3, a3, a2
	andi	a2, a3, 3
	mov	l0, a1
.L6:
	addi	l0, l0, 1
	cmpnei	l0, 96
	jbf	.L5
	addu	t0, l0, l1
	lsri a3, t0, 2
	andi	a0, t0, 3
	ldr.b	a3, (a3, l3 << 0)
	addu	a0, a0, a0
	zextb	a3, a3
	asr  a3, a3, a0
	andi	a0, a3, 3
	cmpne	a2, a0
	jbf	.L6
.L5:
	lsli t0, a2, 2
	addu	t0, t0, a2
	lsli a3, t0, 4
	addu	t0, t0, a3
	lsri a3, t0, 3
	lsli a0, a1, 2
	lsri t0, t0, 2
	addu	a0, a0, a1
	lsli t0, t0, 5
	lsli a1, a3, 11
	or	t0, t0, a1
	lsli a2, l0, 2
	or	t0, t0, a3
	addu	a2, a2, l0
	st.w	t0, (sp, 0)
	mov	a3, l5
	lsri a2, a2, 1
	mov	a1, l6
	lsri a0, a0, 1
	jsr	l7
	cmpnei	l0, 96
	jbt	.L9
	addi	l1, l1, 96
	cmpnei	l1, 12288
	jbt	.L4
	movi	a2, 44512
	rotli	a2, a2, 3	// 356096 0x56f00
	ld.w	a3, (a2, 4)
	addi	a3, a3, 1
	st.w	a3, (a2, 4)
	addi	sp, sp, 4
	pop	l0, l1, l2, l3, l4, l5, l6, l7, lr
.L16:
	rts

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
	jbf	.L22
	movi	a2, 63712
	rotli	a2, a2, 2	// 254848 0x3e380
	ld.w	a0, (a2, 120)
	jbnez	a0, .L22
	push	lr
	st.w	a3, (a1, 0)
	lrw	a3, draw
	movi	a0, 4
	st.w	a3, (a2, 120)
	lrw	a3, 50681248	
	jsr	a3
	pop	lr
.L22:
	rts

	.size	poll, .-poll
	.ident	"GCC: (GNU) 14.2.0"
