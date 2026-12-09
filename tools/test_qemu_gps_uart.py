#!/usr/bin/env python3
"""Regression for the GPS UART IRQ after stock-style LSR/RBR draining."""
import os,socket,sys,time,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,os.environ.get('DM32_QTEST_ROOT',str(ROOT/'dependencies/dm32uv-qemu/tests/qtest')))
from dm32qtest import DM32TestCase
class GPSUARTTest(DM32TestCase):
 def test_last_rx_byte_deasserts_irq(self):
  path=os.path.join(self.make_tempdir(),'gps.sock');m=self.start(args=['-serial','unix:'+path+',server=on,wait=off']);m.irq_intercept_in(m.pic_path());m.writel(0x14040008,0xe7);m.writel(0x14040004,1)
  with socket.socket(socket.AF_UNIX,socket.SOCK_STREAM)as s:
   s.connect(path)
   for b in b'$GPRMC\r\n':
    s.sendall(bytes([b]))
    for _ in range(100):
     if m.readl(0x14040014)&1:break
     time.sleep(.001)
    self.assertTrue(m.irq_level.get(10,False));self.assertEqual(m.readl(0x14040000),b);self.assertEqual(m.readl(0x14040014)&1,0);self.assertFalse(m.irq_level.get(10,False))
if __name__=='__main__':unittest.main()
