"""Set line lengths for Winterberg's 23 interpreter, preserving chasm's glyphs."""
from pathlib import Path
import sys

# Jump over seven letters. Reuse them by address and subtract small
# differences to make new letters. Opcode 22 prints the number 23.
memory = bytes([
    27, 9, 104, 115, 32, 112, 114, 119, 116, 16, 84, 18, 2, 16, 105, 18, 3, 18, 4,
    8, 5, 20, 18, 6, 10, 1, 5, 20, 10, 1, 2, 18, 2, 18, 6, 10, 6, 2, 18, 2, 10, 2,
    5, 20, 18, 4, 18, 7, 19, 2, 2, 10, 5, 3, 18, 3, 16, 39, 8, 3, 20, 18, 4, 18, 7,
    18, 6, 10, 4, 5, 18, 5, 20, 20, 10, 13, 6, 18, 6, 19, 3, 3, 19, 3, 2, 22, 23,
    16, 44, 19, 4, 2, 20, 18, 4, 18, 7, 18, 2, 10, 1, 8, 20, 18, 4, 10, 3, 6, 18, 6,
    10, 2, 7, 18, 7, 18, 5, 10, 2, 3, 18, 3, 10, 1, 7, 18, 7, 18, 4, 10, 3, 5, 18,
    5, 10, 5, 7, 18, 7, 10, 1, 8, 20, 18, 4, 10, 25, 5, 18, 5, 19, 2, 2, 19, 6, 2,
    18, 3, 10, 5, 3, 18, 3, 10, 2, 3, 18, 3, 16, 33
])

code = Path(sys.argv[1]).read_bytes()
assert all(33 <= c <= 126 for c in code)
assert len(memory) <= len(code) <= sum(memory) + len(memory)
with Path(sys.argv[2]).open('wb') as out:
    # Each line encodes its length minus one. Leave a glyph on every line
    # so that no editor needs to preserve trailing spaces.
    for left, cell in reversed(list(enumerate(memory))):
        take = min(cell + 1, len(code) - left)
        out.write(code[:take].rjust(cell + 1) + b'\n')
        code = code[take:]
    assert not code
