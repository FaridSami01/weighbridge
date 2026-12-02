"""Checks the weighbridge frame parser. Run: python testing/test_weight_parsing.py"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from weighbridge import parse_weight, _legacy_parse  # noqa: E402

cases = [
    ('+0242901D', 24290),           # the reported case: scale 24,290 kg (app showed 2,429)
    ('+0041001D', 4100),
    ('+0001501D', 150),
    ('+0000001D', 0),               # empty scale
    ('+0999991D', 99999),
    ('+0600001D', 60000),           # loaded trailer
    ('-0000201D', 0),               # drift below zero shows as 0
    ('+0123451D+0124001D', 12400),  # several frames: newest wins
    ('01D+0242901D+03', 24290),     # partial frames around a complete one
]
failed = 0
for frame, want in cases:
    got = parse_weight(frame)
    ok = got == want
    failed += not ok
    print(f"{'PASS' if ok else 'FAIL'} {frame!r:24} -> {got} (want {want})")

# a frame split across two serial reads is completed by the buffer
buf = '+02429'          # first read: incomplete frame
buf += '01D'            # second read completes it
ok = parse_weight(buf) == 24290
failed += not ok
print(f"{'PASS' if ok else 'FAIL'} frame split across two reads -> {parse_weight(buf)}")

# document the old behaviour this replaces
print(f"(old parser on '+0242901D' gave {_legacy_parse('+0242901D')})")
print('all passed' if not failed else f'{failed} FAILED')
sys.exit(1 if failed else 0)
