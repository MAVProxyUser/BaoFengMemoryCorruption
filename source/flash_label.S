/* .032-only, one-sector OTA persistence worker. Linked at 0x43000.
 * FNV-1a guards the complete stock sector; readback compares all 4096 bytes.
 * Every destructive call has the single constant destination 0x030bc000.
 */
    .text
    .align 2
    .global entry, cps_wrapper
    .equ SECTOR, 0x030bc000
    .equ BUFFER, 0x18006000
    .equ REPORT, 0x18007000
    .equ STATUS, REPORT+8
    .equ DRAW_TEXT, REPORT+0x40
    .equ IDLE,   0x000423fc
    .equ DEFCB,  0x0003e16c
    .ifndef RESTORE
    .equ RESTORE, 0
    .endif
    .ifndef DRYRUN
    .equ DRYRUN, 0
    .endif
    .if RESTORE
    .equ EXPECT_HASH, 0x0b7301e5
    .equ FINAL_HASH, 0xab4a19b9
    .equ EXPECT_WORD, 0x544e5750
    .equ REPLACE_WORD, 0x756e654d
    .else
    .equ EXPECT_HASH, 0xab4a19b9
    .equ FINAL_HASH, 0x0b7301e5
    .equ EXPECT_WORD, 0x756e654d
    .equ REPLACE_WORD, 0x544e5750
    .endif

    .macro call_abs target
    lrw r12, \target
    jsr r12
    .endm

entry:
    push r4-r11, r15
    lrw r2, IDLE
    movi r3, 0
    st.w r3, (r2, 0)
    movi r5, 1
    lrw r2, STATUS
    st.w r5, (r2, 0)
    movi r3, 0
    subi r3, 2
    st.w r3, (r2, 8)
    st.w r3, (r2, 12)
    movi r3, 0
    st.w r3, (r2, 16)
    lrw r0, 0x030bcd70
    ld.w r3, (r0, 0)
    st.w r3, (r2, 20)
    lrw r0, 0x0002be74
    ld.w r0, (r0, 0)
    ld.w r3, (r0, 0)
    st.w r3, (r2, 24)
    lrw r0, 0xe000f000
    ld.w r3, (r0, 0)
    st.w r3, (r2, 32)
    lrw r0, 0x11000030
    ld.w r3, (r0, 44)
    st.w r3, (r2, 36)
    ld.w r3, (r0, 0)
    st.w r3, (r2, 40)
    call_abs 0x0001018c
    mov r4, r0
    call_abs 0x0001023c

    lrw r0, SECTOR
    bsr hash_sector
    lrw r2, STATUS
    st.w r0, (r2, 4)
    lrw r1, FINAL_HASH
    cmpne r0, r1
    bf success
    lrw r1, EXPECT_HASH
    cmpne r0, r1
    bt guard_failed
    lrw r2, 0x030bcd70
    ld.w r0, (r2, 0)
    lrw r1, EXPECT_WORD
    cmpne r0, r1
    bt guard_failed

    lrw r0, BUFFER
    lrw r1, SECTOR
    lrw r2, 0x1000
    call_abs 0x0002b338
    lrw r2, BUFFER + 0xd70
    lrw r3, REPLACE_WORD
    st.w r3, (r2, 0)
    .if DRYRUN
    movi r5, 5
    br unlock
    .endif
    movi r6, 3
retry:
    lrw r2, STATUS
    ld.w r3, (r2, 16)
    addi r3, 1
    st.w r3, (r2, 16)
    lrw r0, SECTOR
    lrw r1, 0x1000
    call_abs 0x0002bde8
    lrw r2, STATUS
    st.w r0, (r2, 8)
    cmpnei r0, 0
    bt again
    lrw r0, SECTOR
    lrw r1, 0x1000
    lrw r2, BUFFER
    call_abs 0x0002beb8
    lrw r2, STATUS
    st.w r0, (r2, 12)
    cmpnei r0, 0
    bt again
    .if DRYRUN == 0
    /* Program flash is cached on the real CK803. Invalidate the old XIP
     * lines before comparing, otherwise a successful write looks unchanged. */
    lrw r2, 0xe000f004
    movi r3, 1
    st.w r3, (r2, 0)
    .endif
    lrw r0, SECTOR
    lrw r1, BUFFER
    lrw r2, BUFFER + 0x1000
compare:
    ld.w r3, (r0, 0)
    ld.w r12, (r1, 0)
    cmpne r3, r12
    bt again
    addi r0, 4
    addi r1, 4
    cmpne r1, r2
    bt compare
success:
    movi r5, 2
    br unlock
again:
    subi r6, 1
    cmpnei r6, 0
    bt retry
    movi r5, 4
    br unlock
guard_failed:
    movi r5, 3
unlock:
    lrw r0, SECTOR
    bsr hash_sector
    lrw r2, STATUS
    st.w r0, (r2, 28)
    call_abs 0x00010260
    mov r0, r4
    call_abs 0x0001019c
    lrw r2, STATUS
    st.w r5, (r2, 0)
    /* A visible diagnostic remains available even without the CPS cable. */
    lrw r12, DRAW_TEXT
    lrw r3, 0x20203046
    st.w r3, (r12, 0)
    mov r1, r5
    addi r1, 48
    st.b r1, (r12, 1)
    ld.w r0, (r2, 4)
    addi r12, 3
    movi r13, 8
hex_digit:
    lsri r1, r0, 28
    movi r3, 9
    cmphs r3, r1
    bt decimal_digit
    addi r1, 7
decimal_digit:
    addi r1, 48
    st.b r1, (r12, 0)
    addi r12, 1
    lsli r0, 4
    subi r13, 1
    cmpnei r13, 0
    bt hex_digit
    movi r1, 0
    st.b r1, (r12, 0)
    lrw r2, DEFCB
    ld.w r3, (r2, 0)
    cmpnei r3, 0
    bt done
    lrw r3, draw_pwnt
    st.w r3, (r2, 0)
    movi r0, 4
    call_abs 0x03054c4c
done:
    pop r4-r11, r15

hash_sector:
    mov r12, r0
    addi r12, r12, 0x1000
    lrw r2, 0x811c9dc5
    lrw r3, 0x01000193
hash_byte:
    ld.b r1, (r0, 0)
    xor r2, r1
    mult r2, r3
    addi r0, 1
    cmpne r0, r12
    bt hash_byte
    mov r0, r2
    rts

draw_pwnt:
    push r15
    subi r14, r14, 8
    movi r0, 0
    st.w r0, (r14, 0)
    lrw r0, 290
    movi r1, 6
    lrw r2, DRAW_TEXT
    lrw r3, 0xffff
    call_abs 0x03018578
    addi r14, r14, 8
    pop r15

/* Expand only the stock PSEARCH identification reply to our 52-byte report. */
cps_wrapper:
    cmpnei r1, 8
    bt forward
    mov r2, r0
    lrw r3, stock_reply
    movi r13, 8
check_reply:
    ld.b r12, (r2, 0)
    ld.b r1, (r3, 0)
    cmpne r12, r1
    bt mismatch
    addi r2, 1
    addi r3, 1
    subi r13, 1
    cmpnei r13, 0
    bt check_reply
    lrw r0, REPORT
    movi r1, 52
    br forward
mismatch:
    movi r1, 8
forward:
    lrw r3, 0x0302b2e8
    jmp r3
stock_reply:
    .byte 6
    .ascii "DP570UV"
