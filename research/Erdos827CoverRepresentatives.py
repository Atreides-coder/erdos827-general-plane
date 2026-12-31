"""Explicit optimal 4-graphs meeting every 5-set on 11,12,13 labels.
Classification counts come from Applegate, Rains & Sloane (2003), Table V.
This script checks the representatives, not the published lower bounds.
"""
from collections import Counter
from itertools import combinations

REPRESENTATIVES = ((0,1,2,7),(0,1,2,9),(0,1,3,4),(0,1,6,9),
                   (0,1,8,11),(0,2,4,6),(0,2,6,8),(0,2,6,10),
                   (0,2,7,9),(0,2,9,11),(0,3,6,7),(0,3,7,8),
                   (0,6,7,8),(0,7,9,11),(0,8,9,10),(6,7,9,10))


def binary(rows, n):
    m = len(rows)
    side1, side2 = range(m), range(m, n)
    blocks = set(combinations(side1, 4)) | set(combinations(side2, 4))
    for i, j in combinations(side1, 2):
        value = rows[i] ^ rows[j]
        for k, l in combinations(side2, 2):
            if ((value >> (k-m)) ^ (value >> (l-m))) & 1 == 0:
                blocks.add((i,j,k,l))
    return blocks


def examples(n):
    if n == 13:
        yield binary((0,46,50,70,104,116),13)
        return
    for rows in ((0,3,5,14,22,25),(0,3,12,21,22,25)):
        yield binary(rows[:n-6], n)
    orbit = {tuple(sorted(6*(x//6)+(sign*x+s) % 6 for x in t))
             for t in REPRESENTATIVES for s in range(6) for sign in (-1,1)}
    yield {t for t in orbit if max(t)<n}


def check(n, blocks):
    assert len(blocks) == {11:84,12:126,13:185}[n]
    private = Counter({b:0 for b in blocks})
    for t in combinations(range(n), 5):
        matching = [b for b in combinations(t, 4) if b in blocks]
        assert matching
        if len(matching)==1:
            private[matching[0]] += 1
    assert min(private.values()) >= n-8
    hits = Counter(sum(b in blocks for b in combinations(t, 4))
                   for t in combinations(range(n), 6))
    clique7 = sum(all(b in blocks for b in combinations(t, 4))
                  for t in combinations(range(n), 7))
    if n == 13:
        assert clique7 == 1
    if n == 11 and not hits[15]:
        assert min(private.values()) >= 4
    if hits[15] == 0:
        assert hits[12] == (n-10)*2
        for t in combinations(range(n), 6):
            bad = {b for b in combinations(t,4) if b in blocks}
            if len(bad)==12:
                assert any(all((b in bad) == (len(set(b)&set(a)) >= 2)
                               for b in combinations(t,4)) for a in combinations(t,3))
    print(n, 'private', sorted(Counter(private.values()).items()),
          'six', sorted(hits.items()), 'clique7', clique7)
    return tuple(sorted(hits.items()))


if __name__ == '__main__':
    for n in (11,12,13):
        signatures = [check(n,blocks) for blocks in examples(n)]
        assert len(set(signatures)) == (1 if n == 13 else 3)
