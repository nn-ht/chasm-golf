"""Combine chasm's graphic bytes with a Whitespace printer."""
from pathlib import Path
import sys


def push(n):
    return 'SSS' + format(n, 'b').translate(str.maketrans('01', 'ST')) + 'L'


def printer(text):
    # Skip the unused ASCII range 45..76. A base-56 digit then
    # represents either punctuation (0..12) or a letter (13..55).
    assert all(32 <= c <= 44 or 77 <= c <= 119 for c in text) and text[-1] != 32
    n = sum((c - (32 if c <= 44 else 64)) * 56**i for i, c in enumerate(text))
    code = (push(n) + 'LSSTL'                  # loop
            + 'SLS' + push(56) + 'TSTT'       # duplicate, modulo 56
            + 'SLS' + push(13) + 'TSST'       # compare with 13
            + 'LTTSTL' + push(32) + 'TSSS'    # skip the gap for punctuation
            + 'LSSSTL' + push(32) + 'TSSS' + 'TLSS'
            + push(56) + 'TSTS' + 'SLS'       # divide by 56, duplicate
            + 'LTSSL' + 'LSLTL'               # finish on zero, otherwise repeat
            + 'LSSSL' + 'LLL')
    return code.translate(str.maketrans('STL', ' \t\n')).encode()


if __name__ == '__main__':
    mb = Path(sys.argv[1]).read_bytes()
    assert all(33 <= c <= 126 for c in mb)
    ws = printer(b"This program wasn't written in Whitespace, it was built for Malbolge!")
    Path(sys.argv[2]).write_bytes(mb + ws)
