"""Generic five-anchor obstruction for Erdos 827.
Python 3.10+, python-flint 0.9.0. Run with --second for a second check.
See Erdos827-五锚相容图与四维上界.md for the characteristic-zero argument.
"""

import math
import sys
from functools import cache
from itertools import combinations as sub

from flint import fmpz_mod_poly_ctx, fq_default_ctx, fq_default_poly_ctx, nmod_mpoly_ctx
from flint import nmod_poly as PP

if not __debug__:
    raise SystemExit("Enable assertions")
second = "--second" in sys.argv
p = 1000039 if second else 1000003
R = nmod_mpoly_ctx.get(("s", "t"), p)
s, t = R.gens()
c = 22217 if second else 1729
X = (s + c * t, t)


def add(a, b):
    return tuple(x + y for x, y in zip(a, b))


def diff(a, b):
    return tuple(x - y for x, y in zip(a, b))


def det(a, b):
    return a[0] * b[1] - a[1] * b[0]


def dot(a, b):
    return a[0] * b[0] + a[1] * b[1]


def norm(a):
    return dot(a, a)


def mul(a, b):
    return (a[0] * b[0] - a[1] * b[1], a[1] * b[0] + a[0] * b[1])


def turn(v):
    r = pow(1 + v * v, -1, p)
    return (r * (1 - v * v) % p, r * 2 * v % p)


def make(k):
    a, b, e, f, g, h = map(
        turn, [2, 29, 53, 83, 103, 191] if second else [2, 7, 13, 18, 31, 37]
    )
    if k == 0:
        return [(0, 0), add(a, b), add(a, e), add(f, g), add(f, h)]
    if k == 1:
        return [(0, 0), add(a, f), add(a, e), add(f, g), (61791, 21111)]


def angle(a, b, u):
    return mul(diff(u, a), diff(u, b))


def prod(A):
    r = 1
    for a in A:
        r = r * a
    return r


def cross(a, b, u):
    return det(diff(b, a), diff(u, a))


def rr(a, b, d):
    return (
        norm(diff(a, b))
        * norm(diff(a, d))
        * norm(diff(b, d))
        * pow(cross(a, b, d) ** 2, -1, p)
        % p
    )


def cc(a, b, d):
    u, v = diff(b, a), diff(d, a)
    z = diff(X, a)
    return norm(z) * det(u, v) - norm(u) * det(z, v) - norm(v) * det(u, z)


def exact(f, g):
    q = f // g
    assert q * g == f
    return q


def window(B, M=False):
    r = []
    for a, b in sub(B, 2):
        other = [x for x in B if x not in (a, b)]
        for u in other:
            r.append(det(angle(a, b, X), angle(a, b, u)))
            T = (
                norm(diff(a, b)) * norm(diff(a, X)) * norm(diff(b, X))
                - rr(a, b, u) * cross(a, b, X) ** 2
            )
            r.append(exact(T, cc(a, b, u)))
        if not M:
            for y in (a, b):
                r.append(
                    norm(diff(a, b)) * norm(diff(a, X)) * norm(diff(b, X))
                    - rr(y, *other) * cross(a, b, X) ** 2
                )
            if a == B[0]:
                d, e = other
                r.append(
                    norm(diff(a, b))
                    * norm(diff(a, X))
                    * norm(diff(b, X))
                    * cross(d, e, X) ** 2
                    - norm(diff(d, e))
                    * norm(diff(d, X))
                    * norm(diff(e, X))
                    * cross(a, b, X) ** 2
                )
    assert len(r) == (24 if M else 39)
    return r


def res(f, g):
    h = f.resultant(g, 1)
    if not h:
        return PP([], p)
    assert h.degrees()[1] == 0
    values = h.to_dict()
    return PP([int(values.get((j, 0), 0)) for j in range(h.degrees()[0] + 1)], p)


def projection(rows):
    # For each seed factor, project against every other window.
    @cache
    def pair(i, j, k, l):
        return res(rows[i][j], rows[k][l]) if i < k else pair(k, l, i, j)

    G = PP([], p)
    for i, row in enumerate(rows):
        H = PP([1], p)
        for j in range(len(row)):
            A = PP([], p)
            for k, W in enumerate(rows):
                if i == k:
                    continue
                A = A.gcd(prod(pair(i, j, k, l) for l in range(len(W))))
                if A.degree() == 0:
                    break
            H *= A
        G = G.gcd(H)
    pair.cache_clear()
    assert G
    return G


def initial(f, order):
    d = f.to_dict()
    return PP([int(d.get((i, order - i), 0)) for i in range(order + 1)], p)


def tangents(rows, moving, orders):
    # At a forbidden point, no common homogeneous tangent, including t=0.
    x, y = moving
    G = PP([], p)
    for row, want in zip(rows, orders, strict=True):
        H = PP([1], p)
        for f in row:
            g = f.compose(s + (x - c * y) % p, t + y % p)
            H *= initial(g, min(sum(m) for m in g.monoms()))
        assert H.degree() == want
        G = G.gcd(H)
    assert G.degree() == 0


def infinity(rows):
    top = PP([], p)
    for row in rows:
        H = prod(initial(f, f.total_degree()) for f in row)
        assert H.degree() == sum(f.total_degree() for f in row)
        top = top.gcd(H)
    iso = PP([(c * c + 1) % p, 2 * c, 1], p)
    while not top % iso:
        top = top // iso
    assert top.degree() == 0
    # At each circular direction write z,w as independent variables.
    # Check the coefficient of the highest possible power of z (resp. w).
    F = fq_default_ctx(modulus=fmpz_mod_poly_ctx(p)([1, 0, 1]))
    P = fq_default_poly_ctx(F)
    for i in [F.gen(), -F.gen()]:
        D = P([])
        for row in rows:
            v = P([1])
            for f in row:
                M = f.total_degree()
                # With the full windows use the leading form to distinguish circles.
                # All H factors must have non-isotropic leading part.
                d = {2: 1, 4: 2, 6: 4}[M]
                if M == 2 and initial(f, 2) % iso:
                    d = 2
                u = (1 + c * i) / 2
                r = -i / 2
                U = (1 - c * i) / 2
                R = i / 2
                A = [F(0)] * (M - d + 1)
                for (a, h), k in f.to_dict().items():
                    for l in range(a + 1):
                        m = d - l
                        if 0 <= m <= h:
                            A[a + h - d] += (
                                int(k)
                                * math.comb(a, l)
                                * math.comb(h, m)
                                * u**l
                                * U ** (a - l)
                                * r**m
                                * R ** (h - m)
                            )
                assert P(A).degree() == M - d
                v *= P(A)
            D = D.gcd(v)
        assert D.degree() == 0


def points(rows, G):
    F = fq_default_ctx(p, 12)
    P = fq_default_poly_ctx(F)
    S = P([int(x) for x in G]).roots()
    assert sum(n for a, n in S) == G.degree()
    pts = []
    for a, e in S:
        ap = [a**j for j in range(7)]
        H = P([])
        for row in rows:
            m = P([1])
            for g in row:
                v = [F(0)] * 7
                for (i, j), r in g.to_dict().items():
                    v[j] += ap[i] * int(r)
                m *= P(v)
            H = H.gcd(m)
        assert H.degree() >= 1
        rr = H.roots()
        assert sum(n for x, n in rr) == H.degree()
        for y, n in rr:
            pts.append(((a + c * y, y), e))
    return F, pts


def bad(T, M):
    if M:
        for V in sub(T, 4):
            for a, b in sub(V, 2):
                g, h = [v for v in V if v != a and v != b]
                if det(angle(a, b, g), angle(a, b, h)).is_zero():
                    return True
    else:
        L = []
        for a, b, g in sub(T, 3):
            u = norm(diff(a, b)) * norm(diff(b, g)) * norm(diff(g, a))
            v = cross(a, b, g) ** 2
            if any(u * y == v * x for x, y in L):
                return True
            L.append((u, v))
    return False


def check(k):
    B = make(k)
    assert len({(x % p, y % p) for x, y in B}) == 5
    for a, b in sub(B, 2):
        assert norm(diff(a, b)) % p
    for a, b, d in sub(B, 3):
        assert cross(a, b, d) % p
        for e in B:
            if e not in (a, b, d):
                assert cc(a, b, d)((e[0] - c * e[1]) % p, e[1] % p)
    assert len({rr(*W) for W in sub(B, 3)}) == 9
    windows = [V for V in sub(B, 4) if len({rr(*U) for U in sub(V, 3)}) == 4]
    assert len(windows) == 5 - k
    rows = [window(V, k) for V in windows]
    for row in rows:
        assert sum(f.total_degree() for f in row) == (48 if k else 114)
        assert (
            sum(
                f.total_degree() == 2
                and bool(initial(f, 2) % PP([(c * c + 1) % p, 2 * c, 1], p))
                for f in row
            )
            == 12
        )
        assert all(f.degrees()[1] == f.total_degree() for f in row)
    infinity(rows)
    banned = list(B)
    for a in B:
        tangents(rows, a, [(15 if k else 33) if a in V else 1 for V in windows])
    if not k:
        gate = add(turn(2), turn(83 if second else 18))
        tangents(rows, gate, [4 if B[0] in V else 1 for V in windows])
        banned.append(gate)
    G = projection(rows)
    F, S = points(rows, G)
    const = lambda a: tuple(F(r) for r in a)
    excluded = set(map(const, banned))
    assert len(excluded) == len(banned)
    assert {x for x, m in S if m > 1} == excluded
    pts = [x for x, m in S if x not in excluded]
    assert len({x - c * y for x, y in pts}) == len(pts)
    assert G.degree() == (612 if k else 267)
    assert len(pts) == (327 if k else 98)
    print(
        "marks",
        k,
        "projection degree",
        G.degree(),
        "residual points",
        len(pts),
        flush=True,
    )
    T = list(sub(list(map(const, B)), 3))
    adj = [set() for x in pts]
    for i, j in sub(range(len(pts)), 2):
        if all(bad((*u, pts[i], pts[j]), k) for u in T):
            adj[i].add(j)
            adj[j].add(i)
    edges = sum(map(len, adj)) // 2
    assert edges == (1 if k else 13) and max(map(len, adj)) == 1
    assert all(not (adj[i] & adj[j]) for i in range(len(pts)) for j in adj[i])
    print("edges", edges, "max degree", max(map(len, adj)), "triangles 0", flush=True)


if __name__ == "__main__":
    for k in (0, 1):
        check(k)
