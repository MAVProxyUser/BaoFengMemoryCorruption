#!/usr/bin/env python3
"""Standalone DM-32UV CPS flag observer for macOS/Linux. Python stdlib only."""
import argparse
import datetime
import fcntl
import glob
import json
import os
from pathlib import Path
import select
import struct
import sys
import termios
import time

FLAG = b'\x06RCEFLAG'
STOCK = b'\x06DP570UV'

def utc():
    return datetime.datetime.now(datetime.timezone.utc).isoformat()

def printable(data):
    return ''.join(chr(c) if 32 <= c < 127 else f'\\x{c:02x}' for c in data)

class Port:
    def __init__(self, path):
        self.fd = os.open(path, os.O_RDWR | os.O_NOCTTY | os.O_NONBLOCK)
        try:
            self.low_lines()
            if hasattr(termios, 'TIOCEXCL'):
                fcntl.ioctl(self.fd, termios.TIOCEXCL)
            attrs = termios.tcgetattr(self.fd)
            attrs[0] = attrs[1] = attrs[3] = 0
            attrs[2] = termios.CS8 | termios.CREAD | termios.CLOCAL
            attrs[4] = attrs[5] = termios.B115200
            attrs[6][termios.VMIN] = 0
            attrs[6][termios.VTIME] = 0
            termios.tcsetattr(self.fd, termios.TCSANOW, attrs)
            self.low_lines()
            termios.tcflush(self.fd, termios.TCIFLUSH)
        except BaseException:
            os.close(self.fd)
            raise
    def low_lines(self):
        fcntl.ioctl(self.fd, termios.TIOCMBIC,
                    struct.pack('I', termios.TIOCM_DTR | termios.TIOCM_RTS))
    def close(self):
        try: self.low_lines()
        finally: os.close(self.fd)
    def write(self, data, timeout=3):
        deadline = time.monotonic() + timeout
        pending = memoryview(data)
        while pending:
            remain = deadline-time.monotonic()
            if remain <= 0 or not select.select([], [self.fd], [], remain)[1]:
                raise TimeoutError('serial write timed out')
            try: n = os.write(self.fd, pending)
            except BlockingIOError: continue
            pending = pending[n:]
        termios.tcdrain(self.fd)
    def read(self, length, timeout, stop_byte=None):
        result = bytearray()
        deadline = time.monotonic()+timeout
        while len(result) < length:
            remain = deadline-time.monotonic()
            if remain <= 0 or not select.select([self.fd], [], [], remain)[0]: break
            try: part = os.read(self.fd, length-len(result))
            except BlockingIOError: continue
            if not part: continue
            result.extend(part)
            if stop_byte is not None and stop_byte in result: break
        return bytes(result)
    def exchange(self, request, length, timeout, stop_byte=None):
        termios.tcflush(self.fd, termios.TCIFLUSH)
        self.write(request)
        return self.read(length, timeout, stop_byte)

def query_reply(port, timeout=3):
    if '://' not in port:
        link=Port(port)
        try: link.write(b'PSEARCH'); return link.read(8,timeout)
        finally: link.close()
    import serial
    link=serial.serial_for_url(port,115200,timeout=.05,do_not_open=True)
    link.rts=False;link.dtr=False;link.open()
    try:
        link.reset_input_buffer();link.write(b'PSEARCH');link.flush()
        data=bytearray();deadline=time.monotonic()+timeout
        while len(data)<8 and time.monotonic()<deadline:data.extend(link.read(8-len(data)))
        return bytes(data)
    finally:link.close()

def result(data):
    return 'executed' if data == FLAG else 'stock' if data == STOCK else 'silence' if not data else 'unexpected'

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('command', choices=['ports','query','watch','reset','listen'])
    p.add_argument('--port', help='serial device, e.g. /dev/cu.usbserial-2120')
    p.add_argument('--timeout', type=float, default=3)
    p.add_argument('--expect', choices=['flag','stock','any'], default='any')
    p.add_argument('--interval', type=float, default=2, help='watch interval in seconds')
    p.add_argument('--count', type=int, default=10, help='maximum watch queries; 0 means unlimited')
    p.add_argument('--seconds', type=float, default=30, help='passive-listen duration')
    p.add_argument('--reset-wait', type=float, default=4, help='wait for stock reboot after PROGRAM ACK')
    p.add_argument('--log', type=Path, help='append JSONL wire/result evidence')
    a = p.parse_args()
    if a.command == 'ports':
        for name in sorted(set(sum((glob.glob(g) for g in ('/dev/cu.usbserial*','/dev/cu.usbmodem*','/dev/ttyUSB*','/dev/ttyACM*')),[]))): print(name)
        return 0
    if not a.port: p.error('--port is required')
    if a.timeout <= 0 or a.interval < 0 or a.count < 0 or a.seconds < 0 or a.reset_wait < 0:
        p.error('invalid timeout/count/duration')
    def emit(event, request=b'', response=b'', **extra):
        record = dict(time=utc(), port=a.port, event=event,
                      request_hex=request.hex(), reply_hex=response.hex(), **extra)
        if request: print(f'TX {request.hex(" ")}  {printable(request)}', flush=True)
        if response or event in ('query','reset'):
            print(f'RX {response.hex(" ") or "<none>"}  {printable(response)}', flush=True)
        if 'result' in extra: print(f'RESULT: {extra["result"]}', flush=True)
        if a.log:
            a.log.parent.mkdir(parents=True, exist_ok=True)
            with a.log.open('a') as out: out.write(json.dumps(record)+'\n')
    port = Port(a.port)
    try:
        if a.command == 'reset':
            response = port.exchange(b'PROGRAM', 64, a.timeout, stop_byte=6)
            acknowledged = b'\x06' in response
            emit('reset', b'PROGRAM', response,
                 result='acknowledged' if acknowledged else 'not acknowledged')
            if not acknowledged: return 1
            time.sleep(a.reset_wait)
            print(f'Waited {a.reset_wait:g}s for stock reboot.', flush=True)
            return 0
        if a.command == 'listen':
            print('Listening passively; PSEARCH is required to request the flag.', flush=True)
            end = time.monotonic()+a.seconds
            while time.monotonic() < end:
                data = port.read(256, min(.25,max(0,end-time.monotonic())))
                if data: emit('listen', response=data)
            return 0
        attempts = 0
        print('PSEARCH enters a CPS session; its timeout can reboot the radio. Inspect the screen before querying.', file=sys.stderr, flush=True)
        while True:
            data = port.exchange(b'PSEARCH', 8, a.timeout)
            kind = result(data)
            emit('query', b'PSEARCH', data, result=kind)
            attempts += 1
            expected = kind == ('executed' if a.expect == 'flag' else a.expect)
            if a.command == 'query':
                return 0 if expected or a.expect == 'any' and kind in ('executed','stock') else 1
            if kind == 'executed': return 0
            if a.count and attempts >= a.count: return 1
            time.sleep(a.interval)
    finally:
        port.close()

if __name__ == '__main__':
    try: sys.exit(main())
    except KeyboardInterrupt: sys.exit(130)
    except (OSError,TimeoutError) as e:
        print(f'CPS error: {e}', file=sys.stderr)
        sys.exit(2)
