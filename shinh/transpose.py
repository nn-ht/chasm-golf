"""Pack the compiled greeting and its mirror into a symmetric square."""
from pathlib import Path
import sys

# A permutation found by minimizing the number of row breaks in both
# copies. Each entry is the index of a source byte in the mirrored copy.
mirror = (
    1,19,26,39,6,42,58,2,32,61,63,29,36,30,33,69,34,70,14,15,
    20,40,46,59,3,21,43,64,7,65,71,27,50,28,51,53,72,16,22,56,
    17,23,54,67,4,44,47,52,66,73,8,11,48,0,12,37,55,9,31,35,
    60,62,5,18,24,41,45,49,68,74,10,13,25,38,57,75
)


def transpose(data):
    n = len(mirror)
    assert sorted(mirror) == list(range(n)) and len(data) <= n
    valid = (4, 5, 23, 39, 40, 62, 68, 81)
    # This straight-line listing halts before its operand bank.
    d, used = 0, set()
    for c, x in enumerate(data):
        used.add(c)
        op = (x + c) % 94
        if op == 81:
            break
        if op in (39, 40, 62):
            used.add(d)
            if op == 40:
                d = data[d]
        elif op not in (5, 68):
            raise ValueError("unexpected instruction")
        d += 1
    else:
        raise ValueError("missing halt")
    assert max(used) < len(data)

    def runs(order, gap):
        r = [0]
        for x, y in zip(order, order[1:]):
            r.append(r[-1] + (x + gap >= y))
        return r

    inv = [mirror.index(i) for i in range(n)]
    row, col = runs(mirror, 1), runs(inv, 0)
    width = row[-1] + col[-1] + 2
    grid = [bytearray(b' ' * width) for _ in range(width)]
    for i, j in enumerate(mirror):
        # Only unused cells can change. Both positions must be legal.
        x = data[i] if i in used else next(
            v for v in range(33, 127)
            if (v + i) % 94 in valid and (v + n + j) % 94 in valid)
        assert (x + i) % 94 in valid and (x + n + j) % 94 in valid
        r, s = row[i], row[-1] + 1 + col[j]
        assert grid[r][s] == 32
        grid[r][s] = grid[s][r] = x
    raw = b'\n'.join(grid)
    built = b''.join(raw.split())
    assert all(built[i] == data[i] for i in used)
    assert built[n:] == bytes(built[i] for i in inv)
    return raw


if __name__ == '__main__':
    sys.stdout.buffer.write(transpose(Path(sys.argv[1]).read_bytes()))
