"""Connected equal-radius triple supports and a conditional integer count.
Run with Python >= 3.10, no external dependencies. This is not a GP realization test.
"""
from itertools import combinations, permutations
from collections import Counter

if not __debug__:
    raise RuntimeError("Keep assertions enabled")


def canonical(cols, k):
    # A vertex is a nonzero bit mask of the triples using it.
    # Sorting columns removes vertex labels, permuting rows removes triple labels.
    best = None
    for p in permutations(range(k)):
        remap = {i: sum((1 << p[j]) for j in range(k) if i >> j & 1)
                 for i in set(cols)}
        candidate = tuple(sorted(remap[i] for i in cols))
        if best is None or candidate < best:
            best = candidate
    return best


def translate(cols, k):
    return [frozenset(i for i, b in enumerate(cols) if b >> j & 1)
            for j in range(k)]


def valid(triples):
    new, *old = triples
    if not any(new & a for a in old):
        return False
    # Previously checked subfamilies can be omitted.
    for s in range(1, min(3, len(old)) + 1):
        for subset in combinations(old, s):
            left = list(subset)
            seen = new
            while left:
                j = next((j for j, x in enumerate(left) if x & seen), None)
                if j is None:
                    break
                seen = seen | left.pop(j)
            if not left and len(seen) != 2 * (s + 1) + 1:
                return False
    return True


def supports():
    current = {(1, 1, 1)}
    for k, number in enumerate([1, 1, 2, 4, 9, 22, 2, 0], 1):
        assert len(current) == number
        print("triples", k, "types", len(current))
        nxt = set()
        hist = Counter()
        for cols in sorted(current):
            n = len(cols)
            old = translate(cols, k)
            assert all(len(t) == 3 for t in old)
            d = max(x.bit_count() for x in cols)
            t = sum(bool(x & y) for x, y in combinations(old, 2))
            hist[n, d, t] += 1
            if k >= 4:
                if d != 6:
                    assert t <= 2 * k
                if d < 5:
                    assert 2 * t <= 3 * k
            for count in range(max(1, n + 3 - 13), 4):
                for cand in set(combinations(cols, count)):
                    rem = list(cols)
                    for c in cand:
                        rem.remove(c)
                    new = rem + [c + (1 << k) for c in cand] + [1 << k] * (3 - count)
                    edges = translate(new, k + 1)
                    if valid(edges[::-1]):
                        nxt.add(canonical(new, k + 1))
        if k >= 4 and current:
            assert max(t for n, d, t in hist) == {4: 6, 5: 10, 6: 15, 7: 9}[k]
            print("  (points,max_degree,pairs):frequency", sorted(hist.items()))
        current = nxt
    assert not current


def min_sq(n, d):
    if not n:
        assert d == 0
        return 0
    a, b = divmod(d, n)
    return (n - b) * a * a + b * (a + 1)**2


def count():
    # Uses 4J+q>=734 and no two fully marked pentads intersecting in four.
    survivors = []
    for J in range(191):
        for p in range(96):
            k = max(0, J - 2*p)
            rem = 286 - 3*p - 2*k
            for N in range(rem + 1):
                s = rem - N
                small = s + min(k, s)
                if 4*J + small + (5*N)//2 < 734:
                    continue
                for X in range(max(0, 4*J - 10*(286-N)), min(10*N, 4*J)+1):
                    q = small + (10*N-X)//4
                    if 4*J + q < 734:
                        continue
                    excess = 9*J - 1287 + q
                    if excess < 0:
                        continue
                    f = min(J//5, excess//4)
                    if min_sq(N, X) + min_sq(286-N, 4*J-X) > 4*J + 4*excess + 4*f:
                        continue
                    survivors.append((J, q, p))
    bounds = (min(a for a,b,c in survivors), max(b for a,b,c in survivors),
              min(c for a,b,c in survivors))
    print("(min J, max q, min p)", bounds)
    assert bounds == (142, 166, 71)


if __name__ == "__main__":
    supports()
    count()
