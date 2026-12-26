"""Reduce the number of legal subsequences through the skipped bank.

The jump skips cells 1 through 98. Their data effects die at the first
rotation. Only the encrypted code from 99 onward supplies output operands.
"""
from pathlib import Path
import sys

OPS = (4, 5, 23, 39, 40, 62, 68, 81)


def pad(program):
    b = bytearray(program)
    n = len(b)
    columns = {x: sorted(c for op in OPS for c in range((op-x-1) % 94+1, n, 94))
               for x in range(33, 127)}

    def suffix():
        # Count continuations after each possible prefix length. A later
        # occurrence of the same glyph only duplicates earlier choices.
        total = [int(c >= 100) for c in range(n+1)]
        seen, cost = {}, {}
        for i in range(n-1, 0, -1):
            if i <= 98:
                cost[i] = {}
                for op in OPS:
                    x = (op-33-i) % 94 + 33
                    if x not in b'u(D':
                        cost[i][x] = [(c, total[c+1] - seen.get((x, c), 0))
                                      for c in columns[x] if c <= i]
            x = b[i]
            for c in columns[x]:
                total[c] += total[c+1] - seen.get((x, c), 0)
                seen[x, c] = total[c+1]
        return total[1], cost

    old, cost = suffix()
    for _ in range(24):
        seen, dp = {}, [0]*(n+1)
        dp[1] = 1
        for i in range(1, 99):
            def score(x):
                return sum((dp[c] - seen.get((x, c), 0))*y for c, y in cost[i][x])

            v = min([b[i], *cost[i]], key=score)
            b[i] = v
            for c in reversed(columns[v]):
                dp[c+1] += dp[c] - seen.get((v, c), 0)
                seen[v, c] = dp[c]
        new, cost = suffix()
        if old == new:
            break
        old = new
    return b


if __name__ == '__main__':
    Path(sys.argv[2]).write_bytes(pad(Path(sys.argv[1]).read_bytes()))
