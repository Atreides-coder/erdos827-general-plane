"""Three marked four-sets through p,q. See Erdos827-三标记共有三点秩.md.
Run with and without --second. Requires python-flint 0.9.0.
"""

from collections import Counter

from Erdos827GenericFive import (
    X,
    add,
    angle,
    c,
    cc,
    cross,
    det,
    diff,
    norm,
    p,
    points,
    projection,
    rr,
    second,
    sub,
    turn,
)
from Erdos827TwoMarks import tangents, verify_rows

if not __debug__:
    raise SystemExit("Enable assertions")


def labels(U):
    for a, b in sub(sorted(U), 2):
        u, v = sorted(set(U) - {a, b})
        yield a, b, u, v


def mark(A, L):
    a, b, u, v = (A[i] for i in L)
    return det(angle(a, b, u), angle(a, b, v))


def gradient(A, L, pair):
    # Each variable has degree <= 2. The central difference gives twice its derivative.
    row = []
    for r in pair:
        x, y = A[r]
        for a, b in [(1, 0), (0, 1)]:
            B = A[:]
            B[r] = x + a, y + b
            t = mark(B, L)
            B[r] = x - a, y - b
            row.append(t - mark(B, L))
    return row


def minor(rows, cols):
    (a, b, h), (d, e, f), (g, v, w) = ([r[z] for z in cols] for r in rows)
    return a * (e * w - f * v) + b * (f * g - d * w) + h * (d * v - e * g)


def verify(i, j):
    pair = [x for x in range(4) if x not in (i, j)]
    a, b, e, d = map(turn, [2, 29, 53, 83] if second else [2, 7, 13, 18])
    A = [add(a, e), add(b, d), (0, 0), add(a, b)]
    assert all(norm(diff(u, v)) % p for u, v in sub(A, 2))
    assert all(cross(*s) % p for s in sub(A, 3))
    assert cc(*A[:3])((A[3][0] - c * A[3][1]) % p, A[3][1] % p)
    assert len({rr(*s) for s in sub(A, 3)}) == 3
    seed = (0, 1, 2, 3)
    assert mark(A, seed) % p == 0
    labs = [list(labels(pair + [u, 4])) for u in (i, j)]
    rows = [[mark(A + [X], u) for u in line] for line in labs]
    assert len(labs[0]) == len(labs[1]) == 6
    verify_rows(rows)
    for r, z in enumerate(A):
        tangents(rows, z, [5 if r in pair + [u] else 1 for u in (i, j)])
    G = projection(rows)
    K, S = points(rows, G)
    C = [tuple(map(K, z)) for z in A]
    assert len(S) == len({x - c * y for (x, y), m in S})
    assert G.degree() == 126 and set(C) <= {z for z, m in S}
    counts = Counter()
    widths = Counter()
    for z, m in S:
        if z in C:
            continue
        B = C + [z]
        hits = [[u for u in line if mark(B, u).is_zero()] for line in labs]
        assert all(hits)
        counts[m] += 1
        for f in hits[0]:
            for g in hits[1]:
                rows3 = [gradient(B, u, pair) for u in (seed, f, g)]
                ok = [cols for cols in sub(range(4), 3) if not minor(rows3, cols).is_zero()]
                assert ok, (f, g)
                widths[len(ok)] += 1
    print(p, (i, j), pair, G.degree(), "points by multiplicity", counts)
    print("witness choices by number of nonzero minors", widths)


if __name__ == "__main__":
    verify(0, 1)
    verify(0, 2)
