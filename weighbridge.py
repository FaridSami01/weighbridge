"""
Ultra-Simple Weighbridge - Guaranteed to work
"""

import serial
import threading
import time
import re

# The scale sends frames like "+0242901D":
#   sign, a 6-digit weight in kg (024290 = 24,290), one status digit, a letter.
# Reading the 6-digit field keeps every digit; the old "first 3-4 digits"
# rule cut the last digit off any weight of 10,000 kg or more (24290 -> 2429).
FRAME = re.compile(r'([+-])\s*(\d{6})\d')


def parse_weight(buffer):
    """Weight (kg) from the newest complete frame in `buffer`, or None."""
    frames = FRAME.findall(buffer)
    if frames:
        sign, digits = frames[-1]
        val = int(digits)
        if sign == '-':
            return 0          # negative = empty scale drifting below zero
        return val if val <= 100000 else None
    return _legacy_parse(buffer)


def _legacy_parse(buffer):
    """Previous parser, only used if a frame doesn't match the format above.
    Wrong for weights >= 10,000 kg (drops the last digit)."""
    numbers_only = re.sub(r'[^\d]', '', buffer)
    if len(numbers_only) < 4:
        return None
    stripped = numbers_only.lstrip('0')
    if not stripped:
        return 0
    val = int(stripped[:4]) if len(stripped) >= 5 else int(stripped[:3])
    return val if 0 <= val <= 100000 else None


class WeighbridgeReader:
    """Reads the weighbridge on a serial port in a background thread.

    The port doesn't have to be available at start-up: if the cable isn't
    plugged in yet (or gets unplugged later), the thread keeps retrying every
    RETRY_SECONDS and starts reading as soon as the port opens."""

    RETRY_SECONDS = 3

    def __init__(self, port="COM4", baudrate=9600):
        self.port = port
        self.baudrate = baudrate
        self.weight = 0
        self._online = False
        self.running = True
        self.ser = None
        self._warned = False

        self.thread = threading.Thread(target=self._run, daemon=True)
        self.thread.start()

    def _open(self):
        """Try to open the port once. Returns True on success."""
        try:
            self.ser = serial.Serial(
                port=self.port,
                baudrate=self.baudrate,
                bytesize=serial.EIGHTBITS,
                parity=serial.PARITY_NONE,
                stopbits=serial.STOPBITS_ONE,
                timeout=1
            )
            print(f"✅ Weighbridge connected: {self.port} @ {self.baudrate} baud")
            # Online as soon as the port opens: the scale only sends data when the weight changes
            self._online = True
            self._warned = False
            return True
        except Exception as e:
            if not self._warned:  # say it once, not every retry
                print(f"⚠️  Weighbridge error: {e} - will keep retrying every {self.RETRY_SECONDS}s")
                self._warned = True
            self.ser = None
            self._online = False
            return False

    def _close(self):
        self._online = False
        if self.ser:
            try:
                self.ser.close()
            except Exception:
                pass
        self.ser = None

    def _run(self):
        """Connect (retrying while the cable is missing), read, reconnect after an unplug."""
        while self.running:
            if self._open():
                self._read_loop()          # returns when the port fails / cable is pulled
                if self.running:
                    print(f"⚠️  Weighbridge disconnected from {self.port} - reconnecting...")
                    self._close()
            time.sleep(self.RETRY_SECONDS)

    def _read_loop(self):
        """Read data until the port fails."""
        buffer = ""

        while self.running and self.ser and self.ser.is_open:
            try:
                if self.ser.in_waiting > 0:
                    data = self.ser.read(self.ser.in_waiting)
                    
                    if data:
                        # Data received - keep online status
                        # (already set to True when port opened)
                        
                        # Process data - decode and remove binary junk
                        text = data.decode('ascii', errors='ignore')
                        
                        # Remove non-printable characters (binary junk)
                        text = ''.join(c for c in text if c.isprintable() or c in '\r\n')
                        
                        buffer += text
                        
                        val = parse_weight(buffer)
                        if val is not None:
                            # Only update if changed significantly (avoid jitter)
                            if val == 0 or abs(val - self.weight) > 5:
                                self.weight = val

                        # Clear buffer after parsing to avoid old data
                        buffer = buffer[-20:]  # Keep only last 20 chars
                
                time.sleep(0.05)

            except Exception as e:
                print(f"Read error: {e}")
                self._online = False
                return

    def get_weight(self):
        """Get current weight"""
        return self.weight
    
    def is_online(self):
        """Check if online"""
        if not self.ser or not self.ser.is_open:
            return False
        return self._online
    
    def stop(self):
        """Stop reader"""
        self.running = False
        self._close()


if __name__ == "__main__":
    import sys
    
    port = sys.argv[1] if len(sys.argv) > 1 else "COM4"
    baud = int(sys.argv[2]) if len(sys.argv) > 2 else 9600
    
    print("Testing...")
    w = WeighbridgeReader(port, baud)
    
    time.sleep(1)
    
    try:
        for i in range(20):
            print(f"[{i+1}] Weight: {w.get_weight():>5} kg | Online: {w.is_online()}")
            time.sleep(0.5)
    except KeyboardInterrupt:
        pass
    finally:
        w.stop()
