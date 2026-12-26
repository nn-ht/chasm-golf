"""Lay out a Malbolge program that halts without using the generated tail."""
from pathlib import Path
import sys

shape = """
###########...   ############..  ##############  ###########...   .....####.....
#############.   ############..  ##############  #############.   ....######....
####......####   ####..........  .....####.....  ####......####   ...###..###...
####......####   ####..........  .....####.....  ####......####   ..####..####..
####......####   ###########...  .....####.....  ############..   .####....####.
####......####   ###########...  .....####.....  #############.   .############.
####......####   ####..........  .....####.....  ####......####   ##############
####......####   ####..........  .....####.....  ####......####   ####......####
#############.   ####..........  .....####.....  #############.   ####......####
###########...   ####..........  .....####.....  ###########...   ####......####
""".strip().replace('.', ' ')
body = Path(sys.argv[1]).read_bytes()
cells = shape.count('#')
assert len(body) + 94 <= cells
# The residue of a no-op is 68. Any 94 consecutive ones cover the alphabet.
program = iter(body + bytes(33 + (35 - i) % 94 for i in range(len(body), cells)))
lines = [''.join(chr(next(program)) if x == '#' else x for x in line).rstrip()
         for line in shape.splitlines()]
Path(sys.argv[2]).write_bytes('\n'.join(lines).encode('ascii'))
