"""Packing bound on 12 vertices. Standard library and a C++17 compiler.
Default: validate the 11-point cache and rerun both conflict checks and extension.
--fresh: regenerate that cache from Erdos827Ten55.txt.gz (see Erdos827Ten55.py).
"""
from collections import Counter, defaultdict
from itertools import combinations, permutations
from pathlib import Path
import gzip
import subprocess
import sys
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
FACETS = {n: [(w, [w ^ (1 << j) for j in range(n) if w >> j & 1])
              for w in range(1 << n) if w.bit_count() == 5] for n in [11, 12]}


def orbit_line(base):
    """A subgroup suffices. Break symmetry only on its invariant set O."""
    group = []
    for r in permutations(range(5)):
        for w in range(32):
            p = [2*r[i//2] + ((i & 1) ^ (w >> (i//2) & 1)) for i in range(10)]
            def send(x):
                return sum(1 << j for i, j in enumerate(p) if x >> i & 1)
            if {send(x) for x in base} == base:
                group.append([send(x) for x in range(1024)])
    orbit = sorted({p[21] for p in group})
    assert len(group) == 240 and len(orbit) == 20
    perms = [tuple(orbit.index(p[v]) for v in orbit) for p in group]
    seen = bytearray(1 << 20)
    reps = []
    for x in range(1 << 20):
        if not seen[x]:
            reps.append(x)
            bits = [i for i in range(20) if x >> i & 1]
            for p in perms:
                seen[sum(1 << p[i] for i in bits)] = 1
    assert len(reps) == 5466 and all(seen)
    return ' '.join(map(str, orbit + reps))


def compile_tool(name, tmp):
    exe = Path(tmp) / name
    subprocess.run(['c++', '-std=c++17', '-O3', str(HERE / (name+'.cpp')),
                    '-o', str(exe)], check=True)
    return str(exe)


def regenerate(tmp):
    with gzip.open(HERE/'Erdos827Ten55.txt.gz', 'rt') as f:
        rows = [line.strip() for line in f]
    assert len(rows) == 24165
    base, = [s for s in rows if len(s.split()) == 50]
    rows.remove(base)
    data = [base, orbit_line(set(map(int, base.split())))] + rows
    exe = compile_tool('Erdos827CoverHierarchy', tmp)
    return subprocess.check_output([exe, '11', '87'], input='\n'.join(data)+'\n', text=True)


def prefixes(blocks, n, spare):
    """Return partial multisets sufficient to break all forced conflicts.
    An extra copy may relieve two private rows of its own block, or one
    private row of each other block in a common pentad. Overcount allowed.
    """
    mult = Counter(blocks)
    assert all(0 < u < 1 << n and u.bit_count() == 4 for u in mult)
    private = defaultdict(list)
    full = []
    for w, g in FACETS[n]:
        hits = [x for x in g if x in mult]
        assert hits
        if len(hits) == 1:
            private[hits[0]].append(g)
        elif len(hits) == 5:
            full.append((w, g))
    if n == 11:
        assert len(mult) == len(blocks) == len(private)
    conflicts = [set(a+b) for (i, a), (j, b) in combinations(full, 2)
                 if (i & j).bit_count() >= 3]
    need = {x: len(private[x])-2*mult[x] for v in conflicts for x in v}
    if any(min(need[x] for x in v) > 2*spare for v in conflicts):
        return None
    helpers = {}
    for x in need:
        helpers[x] = {x: 2}
        for g in private[x]:
            for y in g:
                if x != y:
                    assert y not in helpers[x]
                    helpers[x][y] = 1

    def search(active, d, r, chosen):
        bad = [v for v in active if all(d[x] > 0 for x in v)]
        if not bad:
            yield tuple(sorted(chosen))
            return
        if not r:
            return
        v = bad[0] if n == 11 else max(bad, key=lambda s: min(d[x] for x in s))
        # Some remaining purchase must assist a facet of this conflict.
        choices = {y for x in v for y, h in helpers[x].items() if d[x] <= h+2*(r-1)}
        for y in choices:
            new = {x: k-helpers[x].get(y, 0) for x, k in d.items()}
            yield from search(bad, new, r-1, chosen+[y])
    return sorted(set(search(conflicts, need, spare, [])))


def main():
    if not __debug__ or sys.argv[1:] not in ([], ['--fresh']):
        raise SystemExit('run without -O, optionally with --fresh')
    with TemporaryDirectory() as tmp:
        with gzip.open(HERE/'Erdos827ElevenMinimal87.txt.gz', 'rt') as f:
            data = f.read()
        if '--fresh' in sys.argv:
            assert regenerate(tmp).split() == data.split()
        rows = [tuple(map(int, line.split())) for line in data.splitlines()]
        assert len(rows) == len(set(rows)) == 4947
        counts, screen, ok, pre = Counter(), Counter(), Counter(), Counter()
        lines = []
        for core in rows:
            k = len(core)
            counts[k] += 1
            ext = prefixes(core, 11, 87-k)
            if ext is not None:
                screen[k] += 1
                if ext:
                    ok[k] += 1
                    pre[k] += len(ext)
                for more in ext:
                    lines.append(' '.join(map(str, core+(-1,)+more)))
        for table in [counts, screen, ok, pre]:
            print(sorted(table.items()), flush=True)
        assert counts == {84: 3, 86: 229, 87: 4715}
        assert pre == {84: 18, 86: 55, 87: 21}
        exe = compile_tool('Erdos827Packing132', tmp)
        out = subprocess.check_output([exe], input='\n'.join(lines)+'\n', text=True)
        rem = Counter()
        for line in out.splitlines():
            r, *blocks = map(int, line.split())
            assert r >= 0 and len(blocks)+r == 132
            assert not prefixes(blocks, 12, r)
            rem[r] += 1
        print('Remaining budgets tested', sorted(rem.items()))
        assert rem == {1: 1009, 2: 616, 3: 18}
        print('No completion. At cost 132, every vertex has degree 44.')


if __name__ == '__main__':
    main()
