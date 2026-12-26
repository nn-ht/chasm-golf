"""Rebuild standalone submissions from a sibling chasm checkout."""
from argparse import ArgumentParser
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from itertools import combinations
from pathlib import Path
from subprocess import run
from tempfile import TemporaryDirectory
import os
import sys

ROOT = Path(__file__).resolve().parent
ASM = ROOT.parent / 'chasm/chasm'


def targets(p):
    d = p.parent.name
    if d == 'shinh':
        return ['mal']
    if d in ('code.golf', '82938', '205809', '62732'):
        return ['dis', 'mb', 'mu']
    if d == '108133':
        return ['dis' if p.stem in ('short', '108133-dis') else 'mu']
    if d in ('273996', '287823', '307'):
        return ['dis']
    if d in ('55422', '59347') and p.stem != 'silent':
        return ['dis', 'mb']
    if d in ('103822', '138286', '63391', '90042') or str(p) == '90517/050.chasm':
        return ['mb', 'mu']
    if d in ('116477', '12368', '126223', '12902', '13152', '133486', '138547',
             '150563', '17005', '189358', '190971', '191101', '196192', '3815',
             '70365', '8696', '99913') or p.stem == '88653-mu':
        return ['mu']
    return ['mb']


def jobs():
    for src in sorted(Path('.').glob('*/*.chasm')):
        for ext in targets(src):
            yield src, src.with_suffix('.' + ext)
        if src == Path('shinh/long-hello.chasm'):
            yield src, src.with_name('long-hello-record.mal')
        if src.parent.name == '196824':
            yield src, src.with_name('record.mb')
        if src.parent.name in ('194535', '53549'):
            yield src, src.with_name('short.mb')
        if src.parent.name == '138286':
            yield src, src.with_name('brainfuck.mu')


def complete(data, quota, inverse=False):
    """Assign legal glyphs to the unused cells of a straight-line program."""
    used, d = set(), 0
    for c, byte in enumerate(data):
        used.add(c)
        op = (byte + c) % 94
        if op == 81:
            break
        if op in (39, 40, 62):
            used.add(d)
            if op == 40:
                d = data[d]
        elif op not in (5, 23, 68):
            raise ValueError('unexpected instruction')
        d += 1
    else:
        raise ValueError('missing halt')
    count = Counter(data[i] for i in used)
    chars = range(33, 127)
    alphabet = list(chars) if inverse else sorted(count) if quota == 3 else [
        x for x in chars if x not in b"#*)G'MPJ"]
    assert inverse or (max(count.values()) <= quota and set(count) <= set(alphabet))
    need = [x for x in alphabet for _ in range(quota - count[x])]
    for k in range(5 if quota == 3 else 1):
        size = len(data) if inverse else (len(alphabet) + k) * quota
        if size < len(data):
            continue
        slots = set(range(size)) - used
        ok = {x: sorted(i for i in slots if (x + i) % 94 in (4, 5, 23, 39, 40, 62, 68, 81))
              for x in chars}
        extra = [x for x in chars if x not in alphabet and len(ok[x]) >= quota]
        uncovered = slots.difference(*(ok[x] for x in alphabet))
        for group in combinations(extra, k):
            if not inverse and uncovered.difference(*(ok[x] for x in group)):
                continue
            match = {}

            def place(x):
                for i in ok[x]:
                    if i in seen:
                        continue
                    seen.add(i)
                    if i not in match or place(match[i]):
                        match[i] = x
                        return True
                return False

            for x in need + list(group) * quota:
                seen = set()
                if not place(x):
                    break
            else:
                body = bytes(data[i] if i in used else match.get(i, 33 + (35 - i) % 94)
                             for i in range(size))
                space = b'\t\n\v\f\r ' if inverse else b'' if quota == 3 else b' '
                return body[:c+1] + space + body[c+1:]
    raise ValueError('character quotas cannot be met')


def assemble(src, dst, tmp):
    target = 'mb' if dst.suffix == '.mal' else dst.suffix[1:]
    cost = dst.with_suffix('.cost')
    if dst.with_suffix(dst.suffix + '.cost').exists():
        cost = dst.with_suffix(dst.suffix + '.cost')
    if dst.stem == 'hello-keyboard':
        cost = dst.with_name('keyboard.cost')
    if str(dst) == '138286/138286.mb':
        cost = dst.with_name('whitespace.cost')
    if dst.parent.name == '90517':
        cost = tmp / 'weights'
        cost.write_text('sum\n' + ' '.join('65535' if i == int(src.stem) else '1'
                                          for i in range(33, 127)) + '\n')
    flags = ['-golf=' + str(cost) if cost.exists() else '-golf']
    if dst.parent.name == '10532':
        flags = []
    cmd = [ASM, *flags, '-t', target, '-o', tmp / 'out', src]
    r = run(cmd, capture_output=True)
    if r.returncode:
        raise RuntimeError(f'{dst}\n{r.stderr.decode()}')
    body = tmp / ('out.' + target)
    formatter = {'196824/record.mb': 'padding', '10532/10532.mb': 'art', '55960/23.mb': '23',
                 '55960/55960.mb': 'polyglot', '138286/brainfuck.mu': 'brainfuck'}.get(str(dst))
    if formatter:
        formatted = tmp / 'formatted'
        run([sys.executable, '-B', dst.with_name(formatter + '.py'), body, formatted],
            check=True)
        return formatted.read_bytes()
    if str(dst) == 'shinh/transpose.mal':
        return run([sys.executable, '-B', dst.with_suffix('.py'), body],
                   check=True, stdout=-1).stdout
    data = body.read_bytes()
    if str(dst) == '188005/lf.mb':
        return b'\n' + data[:4] + b'\n' + data[4:] + b'\n'
    if str(dst).startswith('138286/'):
        bits = ''.join('SSS' + format(c, 'b') + 'LTLSS' for c in b'cba') + 'LLL'
        return data + bits.translate(str.maketrans('01STL', ' \t \t\n')).encode()
    if str(dst) == 'shinh/inverse.mal':
        return complete(data, 1, inverse=True)
    if str(dst) == '12368/12368.mu':
        return complete(data, 1)
    if dst.parent.name == '108133' and target == 'mu':
        return complete(data, 3)
    return data


def build(job):
    src, dst = job
    with TemporaryDirectory() as tmp:
        data = assemble(src, dst, Path(tmp))
    if args.check:
        if not dst.exists() or dst.read_bytes() != data:
            print(f'differs: {dst}', file=sys.stderr)
            return None
    else:
        dst.write_bytes(data)
    return len(data)


if __name__ == '__main__':
    os.chdir(ROOT)
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true', help='compare without writing')
    parser.add_argument('-j', type=int, default=1, help='concurrent compilers')
    parser.add_argument('paths', nargs='*', type=Path, help='directories, listings or images')
    args = parser.parse_args()
    if args.j > 1:
        os.environ.setdefault('OMP_NUM_THREADS', '1')
    work = [(s, d) for s, d in jobs() if not args.paths or
            any(p in (s, d, s.parent) for p in args.paths)]
    if not work:
        parser.error('no matching listings')
    with ThreadPoolExecutor(args.j) as pool:
        sizes = list(pool.map(build, work))
    if None in sizes:
        sys.exit(f'{sizes.count(None)} of {len(work)} images differ')
    print(f'{len(work)} images, {sum(sizes)} bytes')
