"""Erdos #827. Two marked four-subsets, all five-subsets covered by marks.
Run normally and with --second. Requires python-flint 0.9.0.
"""

from collections import Counter

from Erdos827GenericFive import (
    X,
    add,
    angle,
    bad,
    c,
    cc,
    cross,
    det,
    diff,
    exact,
    infinity,
    norm,
    p,
    points,
    projection,
    rr,
    second,
    sub,
    t,
    turn,
    window,
)
from Erdos827GenericFive import (
    tangents as check_tangents,
)

if not __debug__:
    raise SystemExit("Enable assertions")


def tangents(rows, anchor, orders):
    x, y = anchor
    from Erdos827GenericFive import s

    for row, target in zip(rows, orders, strict=True):
        assert (
            sum(
                min(sum(m) for m in f.compose(s + (x - c * y) % p, t + y % p).monoms())
                for f in row
            )
            == target
        )
    check_tangents(rows, anchor, orders)


def base(k):
    a, b, x, y = (29, 53, 83, 103) if second else (7, 13, 18, 31)
    B = [(0, 0), (1, 0), (a, b)]

    def get(ty, i, l):
        e = B[i]
        u, v = [d for d in B if d != e]
        f = (
            det(angle(u, v, X), angle(u, v, e))
            if ty == "H"
            else exact(
                norm(diff(u, v)) * norm(diff(u, X)) * norm(diff(v, X))
                - rr(u, v, e) * cross(u, v, X) ** 2,
                cc(u, v, e),
            )
        )
        z = f.compose(t + u[0] - c * (t * l + u[1]), t * l + u[1]).to_dict()
        assert z.keys() == {(0, 1), (0, 2)}
        w = -int(z[0, 1]) * pow(int(z[0, 2]), -1, p) % p
        return ((u[0] + w) % p, (u[1] + l * w) % p)

    return B + [get(k[0], 0, x), get(k[1], int(k[2]), y)]


def verify_rows(rows):
    for row in rows:
        assert all(f.total_degree() == f.degrees()[1] == 2 for f in row)
        assert sum(
            (int(f[2, 0]) * (c * c + 1) - int(f[0, 2])) % p == 0
            and (2 * c * int(f[2, 0]) - int(f[1, 1])) % p == 0
            for f in row
        ) * 2 == len(row)
    infinity(rows)


def mark(V):
    r = []
    for u, v in sub(V, 2):
        e = next(w for w in V if w not in (u, v))
        r.extend(
            [
                det(angle(u, v, X), angle(u, v, e)),
                exact(
                    norm(diff(u, v)) * norm(diff(v, X)) * norm(diff(u, X))
                    - rr(u, v, e) * cross(u, v, X) ** 2,
                    cc(u, v, e),
                ),
            ]
        )
    return r


def four_marks():
    a, b, e, f = map(turn, [2, 29, 53, 83] if second else [2, 7, 13, 18])
    A = [add(a, e), add(b, f), (0, 0), add(a, b)]
    assert all(norm(diff(u, v)) % p for u, v in sub(A, 2))
    assert all(cross(*u) % p for u in sub(A, 3))
    assert cc(*A[:3])((A[3][0] - c * A[3][1]) % p, A[3][1] % p)
    assert len({rr(*u) for u in sub(A, 3)}) == 3
    rows = [mark(A[:j] + A[j + 1 :]) for j in range(3)]
    verify_rows(rows)
    for i, u in enumerate(A):
        tangents(rows, u, [5 if i != j else 1 for j in range(3)])
    G = projection(rows)
    F, S = points(rows, G)
    P = [tuple(map(F, x)) for x in A]
    opposite = [diff(add(*P[:2]), x) for x in P[2:]]
    assert len(set(P + opposite)) == 6
    assert len(S) == 6 and G.degree() == 42
    assert {x for x, m in S if m == 1} == set(opposite)
    assert {x for x, m in S if m > 1} == set(P)
    assert len({x - c * y for (x, y), m in S}) == 6
    print("four marks: degree 42, two residual simple roots, both antipodes")


def two_sign_flips():
    def h(t0):
        return (t0 % p, pow(t0, -1, p))

    a, b, d = [29, 53, 83] if second else [7, 13, 18]
    A = [h(v) for v in (a, -a, b, -b, d)]
    V = [[h(i), h(j), h(d)] for i in (a, -a) for j in (b, -b)]
    rows = [mark(v) for v in V]
    verify_rows(rows)
    for u in A:
        tangents(rows, u, [5 if u in v else 1 for v in V])
    G = projection(rows)
    F, S = points(rows, G)
    P = [tuple(map(F, v)) for v in A]
    assert G.degree() == 30 and len(S) == 6
    assert {x for x, m in S if m == 1} == set(P[:4] + [tuple(map(F, h(-d)))])
    assert {x for x, m in S if m > 1} == {P[-1]}
    assert len({x - c * y for (x, y), m in S}) == 6
    print("two paired signs: degree 30, only one non-anchor root, on H")


def extra_point(orthogonal):
    def h(t0):
        return (t0 % p, pow(t0, -1, p))

    a, b, d, k = [29, 53, 83, 103] if second else [7, 13, 18, 31]
    if orthogonal:
        A = [h(v) for v in (a, b, d, -pow(a * b * d, -1, p))]
        V = list(sub(A, 3))
    else:
        A = [h(v) for v in (a, -a, b, d)]
        V = [[h(i), h(b), h(d)] for i in (a, -a)]
    rows = [mark(u) for u in V]
    verify_rows(rows)
    for u in A:
        tangents(rows, u, [5 if u in v else (6 if orthogonal else 1) for v in V])
    G = projection(rows)
    F, S = points(rows, G)
    P = [tuple(map(F, v)) for v in A]
    assert len(S) == len({x - c * y for (x, y), m in S})
    assert set(P) <= {x for x, m in S}
    assert all(m == 1 for x, m in S if x not in P)
    U = [x for x, m in S if x not in P]
    if orthogonal:
        assert G.degree() == 112 and len(U) == 12
    else:
        assert G.degree() == 126 and len(U) == 66
        H = {tuple(map(F, h(v))) for v in (-b, -d)}
        assert {x for x in U if x[0] * x[1] == F(1)} == H
        U = [x for x in U if x not in H]
        # If there is an extra magnitude, the two windows with k and f
        # must be passed by the very same point.
        L = P + [tuple(map(F, h(v))) for v in [k, -pow(k * b * d, -1, p)]]
        assert len(set(L)) == 6
        for x in U:
            assert x not in L
            assert not bad((L[0], L[4], L[5], x), True)
            assert not (
                bad((L[2], L[4], L[5], x), True) and bad((L[3], L[4], L[5], x), True)
            )
    edges = [
        (i, j)
        for i, j in sub(range(len(U)), 2)
        if all(bad((g, v, U[i], U[j]), True) for g, v in sub(P, 2))
    ]
    if orthogonal:
        assert len(edges) == 6 and len({i for pair in edges for i in pair}) == 12
    else:
        assert not edges
    print(
        "orthocentric" if orthogonal else "paired",
        "degree",
        G.degree(),
        "residual",
        len(U),
        "edges",
        len(edges),
    )


def test(k):
    B = base(k)
    windows = [V for V in sub(B, 4) if len({rr(*U) for U in sub(V, 3)}) == 4]
    assert all(norm(diff(u, v)) % p for u, v in sub(B, 2))
    assert all(cross(*u) % p for u in sub(B, 3))
    assert all(cc(a, b, g)((x - c * y) % p, y) for a, b, g, (x, y) in sub(B, 4))
    if k == "HH0":
        assert len(windows) == 2 and len({rr(*u) for u in sub(B, 3)}) == 7
        print(k, "book, exactly three marks")
        return
    assert len(windows) == 3 and len({rr(*u) for u in sub(B, 3)}) == 8
    assert all(B[3] in V and B[4] in V for V in windows)
    rows = [window(V, True) for V in windows]
    verify_rows(rows)
    for a in B:
        tangents(rows, a, [15 if a in V else 2 for V in windows])
    G = projection(rows)
    F, S = points(rows, G)
    A = [tuple(map(F, a)) for a in B]
    assert set(A) <= {x for x, m in S}
    assert len(S) == len({x - c * y for (x, y), m in S})
    pts = [(x, m) for x, m in S if x not in A]
    U = [x for x, m in pts]
    W = [m for x, m in pts]
    T = list(sub(A, 3))
    masks = [sum(1 << j for j, u in enumerate(T) if bad((*u, x), True)) for x in U]
    print(k, G.degree(), len(pts), sorted(Counter(W).items()), flush=True)

    # With z=y+delta, each determinant has degree at most two in delta.
    # Return the possible linear forms up to scale. A None set means unrestricted.
    def meet(x, u, v):
        def trydir(d):
            a = [x, add(x, d), u, v]
            return [
                det(angle(a[i], a[j], a[l]), angle(a[i], a[j], a[h]))
                for i, j in sub(range(4), 2)
                for l, h in [sorted({0, 1, 2, 3} - {i, j})]
            ]

        L = [[F(y) for y in d] for d in [(0, 0), (1, 0), (-1, 0), (0, 1), (0, -1)]]
        out = set()
        for index, (a, b, c0, d, e) in enumerate(zip(*map(trydir, L))):
            # Only the first determinant may have a non-identically zero constant.
            if index == 0 and a.is_zero():
                return None
            if not a.is_zero():
                continue
            if (b - c0).is_zero() and (d - e).is_zero():
                return None
            out.add(None if (d - e).is_zero() else (b - c0) / (d - e))
        return out

    for j, (x, m) in enumerate(pts):
        if m == 1:
            continue
        poss = None
        for v, u in enumerate(T):
            if masks[j] >> v & 1:
                continue
            sets = [meet(x, g, h) for g, h in sub(u, 2)]
            if None in sets:
                continue
            r = set.union(*sets)
            poss = r if poss is None else poss & r
        if poss == set():
            W[j] = 1
    print("weights after tangent check", sorted(Counter(W).items()), flush=True)

    def edge(i, j):
        r = 1023 ^ (masks[i] | masks[j])
        a, b = U[i], U[j]
        while r:
            v = (r & -r).bit_length() - 1
            for g, h in sub(T[v], 2):
                if bad((a, b, g, h), True):
                    r &= ~Z[g, h]
                    break
            else:
                return False
        return True

    Z = {
        (a, b): sum(1 << l for l, s in enumerate(T) if a in s and b in s)
        for a, b in sub(A, 2)
    }
    adj = [set() for _ in U]
    # Frobenius
    idx = {x: i for i, x in enumerate(U)}
    f = [idx[x[0] ** p, x[1] ** p] for x in U]
    assert all(W[i] == W[j] and masks[i] == masks[j] for i, j in enumerate(f))

    def orbit(i, j):
        out = [(i, j)]
        while True:
            i, j = sorted([f[i], f[j]])
            if (i, j) == out[0]:
                return out
            out.append((i, j))
            assert len(out) <= 12

    checked = 0
    for i, j in sub(range(len(U)), 2):
        if i > f[i]:
            continue
        L = orbit(i, j)
        if (i, j) != min(L):
            continue
        checked += len(L)
        if edge(i, j):
            for a, b in L:
                adj[a].add(b)
                adj[b].add(a)
    assert checked == len(U) * (len(U) - 1) // 2
    print(
        "edges", sum(map(len, adj)) // 2, "max degree", max(map(len, adj)), flush=True
    )

    def cl(C):
        return max(
            [0] + [W[i] + cl({j for j in adj[i] if j > i and j in C}) for i in C]
        )

    bound = cl(set(range(len(U))))
    print("weighted clique", bound, flush=True)
    assert bound < 8


if __name__ == "__main__":
    four_marks()
    two_sign_flips()
    extra_point(False)
    extra_point(True)
    for k in ("HH0", "CC1", "CH0", "CH1", "HH1"):
        test(k)
