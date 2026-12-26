"""Interleave brainfuck in the unused positions of the weighted Unshackled image."""
from pathlib import Path
import sys

source, dest = map(Path, sys.argv[1:])
image = bytearray(source.read_bytes())
ops = b'+-<>[],.'
valid = (4, 5, 23, 39, 40, 62, 68, 81)
# Halt at 15. The jump at 2 sets D to 39 for the input instruction.
# Only positions 40 through 49 supply operands after that jump.
if (len(image) != 50 or image[:16] != b'DC&r:98\\65Y381UB'
        or image[40:] != b'z9x76Y4V2~' or set(image).intersection(ops)):
    raise SystemExit('Unexpected image. Rebuild with brainfuck.cost.')

i = 16
for op in b'->-[+<-->++++]<--.-.-.':
    while 40 <= i < 50 or (op + i) % 94 not in valid:
        i += 1
    while len(image) <= i:
        codes = ((k - len(image) - 33) % 94 + 33 for k in valid)
        image.append(next(c for c in codes if c not in ops))
    image[i] = op
    i += 1
dest.write_bytes(image)
