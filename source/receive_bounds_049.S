/* DM32.01.01.049: guarded stock receive copies. */
.text
.global reassembly_copy, aprs_record_entry, aprs_decode_copy, aprs_field_copy
reassembly_copy:
    lrw r3,0x0003c2b6
    subu r3,r0,r3
    movi r12,800
    cmphs r12,r3
    bf reject_message
    subu r12,r12,r3
    cmphs r12,r2
    bf reject_message
    lrw r3,0x0002b338
    jmp r3
reject_message:
    lrw r3,0x0003c25c
    movi r2,0
    st.w r2,(r3,0x384)
    st.b r2,(r3,0x3b)
    st.b r2,(r3,0x3c)
    lrw r3,0x0003be8c
    ld.b r1,(r3,0)
    lrw r3,0x0003c604
    addu r3,r3,r1
    st.b r2,(r3,2)
    lrw r3,0x03025ad0
    jmp r3
aprs_record_entry:
    zexth r1,r1
    movi r2,70
    cmphs r2,r1
    bf reject_record
    st.w r0,(r14,8)
    rts
reject_record:
    lrw r3,0x03062df6
    jmp r3
aprs_decode_copy:
    movi r3,67
    cmphs r3,r2
    bt copy_string
    movi r2,0
    br copy_string
aprs_field_copy:
    movi r3,19
    cmphs r3,r2
    bt copy_string
    movi r2,0
copy_string:
    push r4-r5,r15
    mov r4,r0
    mov r5,r2
    lrw r3,0x0002b338
    jsr r3
    addu r4,r4,r5
    movi r3,0
    st.b r3,(r4,0)
    pop r4-r5,r15
