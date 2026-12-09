#!/usr/bin/env python3
"""Build the .032 stock-compatible bitmap payload using the proven RAM resident area."""
import build_bitmap_screen_049 as B
B.FIRMWARE='DM32.01.01.032'
B.IMAGE_SHA='5ee2cb549792d5596fa50bb826613cde212e38f58b10b0084fdfd7b6032ec44d'
B.BASE=0x3bfd4;B.BUFFER=B.BASE+0x5a;B.COUNTER=B.BASE+0x384;B.STAGE=B.BUFFER+18
B.IDLE=0x423fc;B.TICK=0x42408;B.RESIDENT=0x43000;B.STATE=0x43200
B.CPS_TRANSMIT=0x0302b2e8
B.DEFCB=0x3e16c;B.RECT=0x3017830;B.POST=0x3054c4c
for old,new in [('0x03017b68','0x03017830'),('0x030555a0','0x03054c4c'),('0x56f08','0x43208'),('0x56f04','0x43204'),('0x56f00','0x43200'),('0x426d0','0x42408'),('0x3e3f8','0x3e16c')]:B.C=B.C.replace(old,new)
if __name__=='__main__':B.main()
