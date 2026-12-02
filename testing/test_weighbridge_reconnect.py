"""Linux/macOS only (uses a pseudo-terminal). Run: python testing/test_weighbridge_reconnect.py

Simulate COM4 with a pseudo-terminal: cable missing at start, plugged in later,
unplugged, plugged back in. The reader must recover each time without a restart."""
import os
import pty
import sys
import time

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import weighbridge as wb

wb.WeighbridgeReader.RETRY_SECONDS = 0.5   # speed the test up
PORT = '/tmp/vcom4'
if os.path.lexists(PORT):
    os.unlink(PORT)

results = []


def check(name, ok, detail=''):
    results.append(ok)
    print(('PASS ' if ok else 'FAIL ') + name + (f'  [{detail}]' if detail != '' else ''))


def plug_in():
    master, slave = pty.openpty()
    os.symlink(os.ttyname(slave), PORT)
    return master, slave


def unplug(master, slave):
    os.unlink(PORT)
    os.close(master)
    os.close(slave)


def wait_for(cond, secs=6):
    end = time.time() + secs
    while time.time() < end:
        if cond():
            return True
        time.sleep(0.1)
    return False


r = wb.WeighbridgeReader(port=PORT, baudrate=2400)          # app starts, cable NOT connected
time.sleep(1.2)
check('offline while cable is missing', not r.is_online())

m, s = plug_in()                                            # operator plugs the cable in
check('connects by itself after plugging in', wait_for(r.is_online))
os.write(m, b'+0041001D\r\n')                               # scale sends 410 kg
check('reads a weight once connected', wait_for(lambda: r.get_weight() > 0), r.get_weight())

unplug(m, s)                                                # cable pulled
check('goes offline when unplugged', wait_for(lambda: not r.is_online()))

m, s = plug_in()                                            # plugged back in
check('reconnects after re-plugging', wait_for(r.is_online))
os.write(m, b'+0150200D\r\n')                               # 1502 kg
check('reads again after reconnect', wait_for(lambda: r.get_weight() == 1502), r.get_weight())

r.stop()
unplug(m, s)
print(f'\n{sum(results)}/{len(results)} passed')
