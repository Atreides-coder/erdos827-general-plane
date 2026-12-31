"""Rank four, three marks, non-hyperbolic case.
See Erdos827-三标记非双曲线.md. Run with and without --second.
"""

from itertools import permutations

from flint import fq_default_poly_ctx

from Erdos827GenericFive import (
    X,
    add,
    c,
    cross,
    det,
    diff,
    dot,
    norm,
    p,
    points,
    prod,
    projection,
    second,
    sub,
    turn,
)
from Erdos827TripleRank import labels, mark, verify

if not __debug__:
    raise SystemExit("Enable assertions")


def rv(B, U):
    a, b, c = [B[i] for i in U]
    return norm(diff(a, b)) * norm(diff(b, c)) * norm(diff(c, a)) / cross(a, b, c) ** 2


def check_pair(B, field):
    a = B[0]
    assert all(g.is_zero() for g in B[2])
    lam = rv(B, (0, 1, 4)) / norm(a) - 1
    assert not lam.is_zero() and lam.is_square()
    for sgn in [1, -1]:
        v = lam.sqrt() * sgn
        o = ((a[0] - a[1] * v) / 2, (a[1] + a[0] * v) / 2)
        O = diff(a, o)
        assert norm(o) == norm(O) == rv(B, (0, 1, 4)) / 4
        k = 7
        r = (o[0] + o[1] * k) * 2 / (1 + k * k)
        A = B + [(r, r * k)]
        assert all(not cross(*u).is_zero() for u in sub(A, 3))
        assert rv(A, (0, 2, 5)) == rv(B, (0, 1, 4))
        poly = fq_default_poly_ctx(field)
        m = poly([0, 1])
        n = poly([O[0] * 2, O[1] * 2])
        D = m * m + 1
        Y = (n, n * m)

        def num(u, D=D, Y=Y, O=O):
            return D * norm(u) + dot(Y, tuple((r - t) * 2 for r, t in zip(O, u)))

        def val(i, j, A=A, Y=Y, D=D, num=num):
            u, v = A[i], A[j]
            return num(u) * num(v) * norm(diff(u, v)), (
                det(diff(v, u), Y) + D * det(u, v)
            ) ** 2

        # Y/D is the moving point on the second circle.
        h0 = m * a[0] - a[1]
        h2 = n
        assert h0.degree() == h2.degree() == 1 and h0.gcd(h2).degree() == 0
        G = h0 * h2 * num(A[5]) ** 3
        assert G.degree() == 8
        H = poly([])
        count = 0
        for J in sub(range(5), 3):
            if 0 in J and 2 in J:
                continue
            ids = list(J) + [5]
            vals = [(poly([rv(A, u)]), poly([1])) for u in sub(ids, 3)] + [
                val(*u) for u in sub(ids, 2)
            ]
            assert len(vals) == 10
            h = prod(a * d - b * c for (a, b), (c, d) in sub(vals, 2))
            assert h.degree() == 216 and not h % G
            H = H.gcd(h // G)
            count += 1
        assert count == 7 and H.degree() == 0


def inspect(B, L, P, i, j, field):
    E = list(sub([i, j, 4], 2))
    U = [e + (P[0],) for e in E]
    V = [e + (P[1],) for e in E]
    h = [
        e
        for e in range(3)
        if any(set(l[:2]) == set(P) and set(l[2:]) == set(E[e]) for l in L)
    ]
    w = sum(set(l[2:]) == set(P) for l in L)
    if len(h) > 1 or w > 1:
        return 0
    D = []
    for a, b in permutations(range(3), 2):
        if a not in h and b not in h and rv(B, U[a]) == rv(B, V[b]):
            D.append((a, b))
    if 2 + 4 * len(h) + w + 2 * len(D) < 8:
        return 0
    assert (i, j) == (0, 2) and h == [1] and w == 0 and D == [(2, 0)]
    assert L == [(0, 1, 2, 3), (1, 3, 0, 4), (3, 4, 1, 2)]
    check_pair(B, field)
    return 1


def go(i, j):
    verify(i, j)
    P = [x for x in range(4) if x not in (i, j)]
    a, b, e, d = map(turn, [2, 29, 53, 83] if second else [2, 7, 13, 18])
    A = [add(a, e), add(b, d), (0, 0), add(a, b)]
    labs = [list(labels([*P, u, 4])) for u in (i, j)]
    rows = [[mark(A + [X], l) for l in r] for r in labs]
    G = projection(rows)
    K, S = points(rows, G)
    C = [tuple(map(K, z)) for z in A]
    assert G.degree() == 126 and len(S) == len({x - c * y for (x, y), m in S})
    ns = 0
    survive = 0
    for z, m in S:
        if z in C:
            continue
        B = C + [z]
        assert all(not cross(*u).is_zero() for u in sub(B, 3))
        for f in labs[0]:
            if not mark(B, f).is_zero():
                continue
            for g in labs[1]:
                if not mark(B, g).is_zero():
                    continue
                ns += 1
                survive += inspect(B, [(0, 1, 2, 3), f, g], P, i, j, K)
    assert ns == 66 and survive == (3 if j == 2 else 0)
    print(
        p,
        (i, j),
        "label choices",
        ns,
        "capacity >=8",
        survive,
        "mirror assignments",
        2 * survive,
        "legal common roots",
        0,
    )


if __name__ == "__main__":
    go(0, 1)
    go(0, 2)
