"""Exact scalar inequalities and the abstract dispersed coloring. No external packages."""

from itertools import combinations as choose, combinations_with_replacement
from collections import Counter
from math import comb

if not __debug__:
    raise SystemExit("Enable assertions")


def degree_bound(a):
    """A necessary degree test for a linear triple system, with a lower bound on stars."""
    m, rem = divmod(sum(a), 3)
    if rem:
        return
    n = sum(x > 0 for x in a)
    if n and 2 * a[0] > n - 1:
        return
    q = sum(comb(x, 2) for x in a)
    if q > comb(m, 2):
        return
    # Triangles not through x meet at most three through x.
    if any(q > comb(m, 2) - (d - 3) * (m - d) for d in a):
        return
    for j in range(1, n + 1):
        s, e = sum(a[:j]), comb(j, 2)
        if 2 * s > 2 * e + sum(min(2 * d, j) for d in a[j:]):
            return
        if s > m + e or 2 * s > 3 * m + e:
            return
    g = 2 * q - 9 * m
    residue = sum(min(d % 4, 4 - d % 4) for d in a)
    h = 0
    for i, d in enumerate(a[:n]):
        b = a[:i] + a[i + 1 : n]
        o = n - 1 - 2 * d
        assert o >= 0
        excess = [max(0, j - o - 1) for j in b[o:]]
        h += max([0, m - d - sum(b[:o]), (sum(excess) + 2) // 3] + excess)
    return g, residue, max(h, 2 * g + (24 - 2 * n) * m)


def check_degrees():
    tested = passed = 0
    for a in combinations_with_replacement(range(6, -1, -1), 13):
        tested += 1
        bound = degree_bound(a)
        if bound is None:
            continue
        passed += 1
        g, residue, h = bound
        assert 6 * (g + residue) <= 11 * h, (a, g, residue, h)
    assert tested == comb(19, 6)
    print(
        "degree lists, retained, minimum star count:",
        tested,
        passed,
        (6 * 26 + 10) // 11,
    )


def color(t):
    u = tuple(sorted(x // 2 for x in t))
    if len(set(u)) == 3:
        centers = [i for i in u if (sum(u) - 3 * i) % 7 == 0]
        assert len(centers) <= 1
        if centers:
            return centers[0]
    return u


def abstract_control():
    V = range(13)
    c = {t: color(t) for t in choose(V, 3)}
    marks = set()
    for e in choose(V, 2):
        row = Counter(c[tuple(sorted(e + (x,)))] for x in V if x not in e)
        assert max(row.values()) <= 2
    for w in choose(V, 4):
        row = Counter(c[t] for t in choose(w, 3))
        assert max(row.values()) <= 2
        assert (len(row) == 4) == (len({x // 2 for x in w}) == 4)
        if len(row) < 4:
            marks.add(w)
    hit = {}
    total = 0
    for w in choose(V, 5):
        row = Counter(c[t] for t in choose(w, 3))
        assert len(row) < 10
        total += 1
        if not any(t in marks for t in choose(w, 4)):
            assert len(row) == 9
            hit[w] = row.most_common(1)[0][0]
    hist = Counter()
    for U in choose(V, 7):
        counts = Counter(hit[w] for w in choose(U, 5) if w in hit)
        hist[max(counts.values(), default=0)] += 1
    assert hist == Counter({0: 140, 2: 672, 4: 840, 3: 64})
    assert (total, len(marks), len(hit)) == (1287, 315, 432)
    print(
        "abstract table: bad windows, marked four-sets, unmarked windows:",
        total,
        len(marks),
        len(hit),
    )
    print("maximum one-color coverage in seven-sets:", sorted(hist.items()))
    print("unmarked windows by color:", sorted(Counter(hit.values()).items()))


if __name__ == "__main__":
    check_degrees()
    abstract_control()
