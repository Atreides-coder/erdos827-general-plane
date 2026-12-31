"""Strengthened conflict test: two full pentads conflict only if they share FOUR.
Tests a nonconstant 132-block degree sequence or at most 131 blocks.
This uses the same cache as Erdos827SharedEdgeCover.py --fresh.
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


def compile_tool(name, tmp):
    exe = Path(tmp) / name
    subprocess.run(['c++', '-std=c++17', '-O3', str(HERE / (name+'.cpp')),
                    '-o', str(exe)], check=True)
    return str(exe)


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
                 if (i & j).bit_count() == 4]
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
    if not __debug__ or sys.argv[1:]:
        raise SystemExit('run without -O and without arguments')
    with TemporaryDirectory() as tmp:
        with gzip.open(HERE/'Erdos827ElevenMinimal87.txt.gz', 'rt') as f:
            data = f.read()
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
        assert pre == {84: 18, 86: 20, 87: 49}
        exe = compile_tool('Erdos827SharedPacking', tmp)
        out = subprocess.check_output([exe], input='\n'.join(lines)+'\n', text=True)
        rem, survivors = Counter(), []
        for line in out.splitlines():
            r, *blocks = map(int, line.split())
            assert r >= 0 and len(blocks)+r == 132
            if prefixes(blocks, 12, r):
                assert r == 0 and len(set(blocks)) == 132
                private=Counter({b:0 for b in blocks})
                H=set(blocks)
                for w,facets in FACETS[12]:
                    hits=H.intersection(facets)
                    assert hits
                    if len(hits)==1: private[next(iter(hits))]+=1
                degrees=sorted(sum(b>>i&1 for b in H) for i in range(12))
                assert degrees==[42]*2+[44]*8+[46]*2
                assert Counter(private.values())=={3:2,4:39,5:50,6:31,7:10}
                survivors.append(blocks)
            rem[r] += 1
        print('Remaining budgets tested', sorted(rem.items()))
        assert rem == {0: 1, 1: 1009, 2: 616, 3: 18}
        assert len(survivors)==1
        print('One 132-block table, every block has at least 3 private pentads.')
        print(' '.join(map(str,sorted(survivors[0]))))


if __name__ == '__main__':
    main()
