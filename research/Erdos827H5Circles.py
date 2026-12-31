"""Rank-four H5. Pairwise compatibilities of the 12 labelled supporting circles.
Run with Python 3.10+, python-flint 0.9.0, assertions enabled. Optional --second.
"""

import math
from collections import Counter, defaultdict
from itertools import permutations

from flint import fq_default_poly_ctx

from Erdos827DoubleFive import centers
from Erdos827FourSigns import H
from Erdos827GenericFive import (
    PP,
    c,
    cc,
    cross,
    det,
    diff,
    exact,
    mul,
    norm,
    p,
    prod,
    projection,
    rr,
    s,
    second,
    sub,
    t,
)
from Erdos827MixedFive import field

if not __debug__:
    raise SystemExit("Enable assertions")


def fiber(rows, G):
    out = defaultdict(list)
    rs = [[[(*u, int(l)) for u, l in f.to_dict().items()] for f in r] for r in rows]
    idx = 0
    for f, m in G.factor()[1]:
        d = f.degree()
        F, P = field(d)
        # One representative per irreducible, including merges in the weight.
        a = P([int(z) for z in f]).roots()[0][0]
        pw = [a**j for j in range(14)]
        H = P([])
        for row in rs:
            A = []
            for g in row:
                v = [F(0)] * 14
                for i, j, k in g:
                    v[j] += pw[i] * k
                A.append(P(v))
            while len(A) > 1:
                A = [
                    A[i] * A[i + 1] if i + 1 < len(A) else A[i]
                    for i in range(0, len(A), 2)
                ]
            H = H.gcd(A[0])
        if H.degree() <= 0:
            # No common vertical solution over the algebraic closure.
            continue
        roots = H.roots()
        assert sum(mul for _, mul in roots) == H.degree(), (
            d,
            m,
            H.degree(),
            len(roots),
        )
        for y, _ in roots:
            # Charge the entire projected multiplicity to each point of this fiber.
            out[d].append((idx, (a + c * y, y), m))
            idx += d
    return out


F = field(2)[0]
Q = fq_default_poly_ctx(F)
ii = F.gen()
assert (ii * ii + 1).is_zero()


def translate(f, u, v):
    ans = defaultdict(lambda: F(0))
    up = [u**i for i in range(10)]
    vp = [v**i for i in range(10)]
    for (a, b), z in f.to_dict().items():
        for l in range(a + 1):
            for m in range(b + 1):
                ans[l, m] += (
                    int(z) * math.comb(a, l) * math.comb(b, m) * up[a - l] * vp[b - m]
                )
    return {k: v for k, v in ans.items() if not v.is_zero()}


def blow(f, a):
    d = min(sum(k) for k in f)
    ret = defaultdict(lambda: F(0))
    for (n, m), z in f.items():
        for j in range(m + 1):
            ret[n + m - d, j] += z * math.comb(m, j) * a ** (m - j)
    return {k: v for k, v in ret.items() if not v.is_zero()}


def evaluate(rows, expected):
    common = Q([])
    inf = True
    orders = []
    for row in rows:
        v = Q([1])
        o = 0
        for f in row:
            m = min(sum(k) for k in f)
            o += m
            v *= Q([f.get((m - j, j), 0) for j in range(m + 1)])
        common = common.gcd(v)
        inf &= v.degree() < o
        orders.append(o)
    assert not inf and all(order == expected for order in orders)
    return common


def line(o, b, m):
    d = m * m + 1
    n = 2 * (int(o[0] - b[0]) % p + (int(o[1] - b[1]) % p) * m)
    return b[0] * d + n, b[1] * d + n * m, d


def polys(B, o, O, equal):
    q = s * 0 + 1
    A = [(x * q, y * q, q) for x, y in B] + [line(o, B[3], s), line(O, B[3], t)]

    def dif(a, b):
        x, y, z = A[a]
        u, v, w = A[b]
        return x * w - z * u, y * w - z * v

    def vec(a, b, c):
        return mul(dif(c, a), dif(c, b))

    def quad(P, Q):
        a, b = sorted(set(P) ^ set(Q))
        i, j = sorted(set(P) & set(Q))
        return det(vec(a, b, i), vec(a, b, j))

    def rad(P):
        i, j, k = P
        return norm(dif(i, j)) * norm(dif(i, k)) * norm(dif(j, k)), (
            A[j][2] * A[k][2] * det(dif(i, j), dif(i, k))
        ) ** 2

    def clean(f):
        if not f:
            return f
        for g in (s * s + 1, t * t + 1):
            while not f % g:
                f = f // g
        return f

    rows = {}
    for T in sub(range(5), 3):
        V = list(sub(T + (5, 6), 3))
        d = {v: rad(v) for v in V}
        row = []
        for P, Q in sub(V, 2):
            union = set(P) | set(Q)
            if not {5, 6} <= union:
                continue
            if len(union) == 4:
                r = quad(P, Q)
            else:
                a, b = d[P]
                g, h = d[Q]
                r = a * h - b * g
            z = clean(r)
            if not z:
                assert equal and T == (2, 3, 4)
                break
            row.append((P, Q, z))
        else:
            rows[T] = row
    assert len(rows) == 10 - int(equal) and all(len(V) == 33 for V in rows.values())
    return rows, A


lab = list(permutations([2, 3, 4]))


def data():
    a, b, g, h = (29, 53, 83, 103) if second else (7, 13, 18, 31)
    while True:
        B = [H(v) for v in (a, -a, b, g, h)]
        if all(len(set(centers(B, i, j, [0, i, k]))) == 2 for i, j, k in lab):
            return B
        h += 1


def build(B, x, y):
    i, j, k = lab[x // 2]
    l, m, n = lab[y // 2]
    a = next(v for v in [i, j] if v in (l, m))
    b = i + j - a
    z = l + m - a
    o = centers(B, i, j, [0, i, k])[x % 2]
    O = centers(B, l, m, [0, l, n])[y % 2]
    q = list(range(5))
    q[3], q[a] = q[a], q[3]
    rows, A = polys([B[r] for r in q], o, O, y // 2 == 5)

    def root(o, m, u):
        v = diff(u, B[a])
        return (v[0] * m - v[1]) if any(v) else diff(o, B[a])[0] + diff(o, B[a])[1] * m

    roots = [root(o, s, B[j]) for j in (a, b)] + [root(O, t, B[j]) for j in (a, z)]

    # A full comparison can acquire an extra endpoint factor via the other circle.
    def proof(P, Q, w, e):
        def normalized(V):
            V = {e if u == w else q[u] if u < 5 else u for u in V}
            assert len(V) == 3 and not {0, 1} <= V
            if V == {i, j, 5}:
                V = {0, i, k}
            if V == {l, m, 6}:
                V = {0, l, n}
            return {0 if r == 1 else r for r in V}

        assert normalized(P) == normalized(Q)

    def div(P, Q, g):
        P, Q = set(P), set(Q)
        E = len(P | Q) == 4
        for w, v in [(5, [a, b]), (6, [a, z])]:
            init = 2 if E and w not in P & Q else 4 if E else 4 * ((w in P) + (w in Q))
            assert g.degrees()[w - 5] == init
            for u, rt in zip(v, roots[(w - 5) * 2 :]):
                end = q.index(u)
                mult = (
                    int(end in P | Q and (w in P & Q or end in P & Q))
                    if E
                    else 2 * sum({w, end} <= r for r in [P, Q])
                )
                for _ in range(mult):
                    g = exact(g, rt)
                if not g % rt:
                    assert not E and not mult
                    proof(P, Q, w, u)
                    g = exact(g, rt)
                    assert g % rt
        return g

    V = {T: [div(P, Q, f) for P, Q, f in row] for T, row in rows.items()}
    # In the two base parameters, leading terms must not meet at infinity.
    for idx in (0, 1):
        H = PP([], p)
        for row in V.values():
            U = PP([1], p)
            for f in row:
                d, e = f.degrees()
                assert f[d, e]
                U *= PP(
                    [int(f[r, e]) for r in range(d + 1)]
                    if idx
                    else [int(f[d, r]) for r in range(e + 1)],
                    p,
                )
            H = H.gcd(U)
        assert H.degree() == 0
    # Parameter values for X and Y colliding with their old chord endpoints.
    vals = [
        -int(f[0, 0]) * pow(int(f[1, 0] if r < 2 else f[0, 1]), -1, p) % p
        for r, f in enumerate(roots)
    ]
    si = dict(zip([a, b], vals[:2]))
    ti = dict(zip([a, z], vals[2:]))
    assert len(set(si.values())) == len(set(ti.values())) == 2
    return V, rows, q, si, ti, A, o, O


def order_lower(P, Q, C):
    # C is the triple of labels approaching one old point.
    P, Q = set(P), set(Q)
    if len(P | Q) == 4:
        b = len(P & Q & C)
        a = len((P ^ Q) & C)
        return b * a + (b == 2 and a == 0)
    i, j = len(P & C), len(Q & C)
    return min(i * (i - 1) + 2 * max(0, j - 1), j * (j - 1) + 2 * max(0, i - 1))


def verify(B, x, y):
    V, rows, q, si, ti, A, o, O = build(B, x, y)
    a = B[q[3]]
    assert o != O

    # Poles of both parametrizations, first and second directions.
    def lead(Z):
        return Z[0] - a[0] + ii * (Z[1] - a[1])

    r = lead(O) / lead(o)
    R = [[translate(g, ii, ii) for g in W] for W in V.values()]
    D = evaluate(R, 27)
    assert D.degree() == 21 and D.roots() == [(r, 21)]
    assert evaluate([[blow(g, r) for g in W] for W in R], 21).degree() == 0
    # Identify the only possible noncollision roots in an oblique projection.
    sheared = [[f.compose(s + c * t, t) for f in row] for row in V.values()]
    assert all(f.total_degree() == f.degrees()[1] for row in sheared for f in row)
    G = projection(sheared)
    L = fiber(sheared, G)
    cnt = Counter()
    out = PP([1], p)

    def point(j, u, v):
        r, b, d = [int(f(u, v)) for f in A[j]]
        return r * pow(d, -1, p) % p, b * pow(d, -1, p) % p

    for d, choices in L.items():
        for _, (u, v), mult in choices:
            if d == 2 and u == v and (u * u + 1).is_zero():
                cnt["pole"] += d
                continue
            if d == 1:
                u, v = int(u), int(v)
                X, Y = point(5, u, v), point(6, u, v)
                if X == Y:
                    if X in B:
                        h = B.index(X)
                        assert si[h] == u and ti[h] == v
                        for T, row in rows.items():
                            if q.index(h) not in T:
                                continue
                            w = 0
                            for P, Q, g in row:
                                w += order_lower(P, Q, {q.index(h), 5, 6})
                                for rt in (s - u, t - v):
                                    while not g % rt:
                                        g = g // rt
                                        w -= 1
                            assert w == 21
                        R = [
                            [translate(g, F(u), F(v)) for g in W]
                            for T, W in V.items()
                            if q.index(h) in T
                        ]
                        assert len(R) >= 5 and evaluate(R, 21).degree() == 0
                        cnt["same_old"] += 1
                    else:
                        assert u == v and u not in si.values() and v not in ti.values()
                        assert (o[1] - O[1]) % p
                        assert all(cross(X, b, h) % p for b, h in sub(B, 2))
                        R = [[translate(g, F(u), F(v)) for g in W] for W in V.values()]
                        assert evaluate(R, 33).degree() == 0
                        cnt["same_new"] += 1
                    continue
                i = 2
                l = lab[y // 2][0]
                if i != l and u == si[i] and v == ti[l]:
                    assert X == B[i] and Y == B[l]

                    def matches(w, u=u, v=v, i=i, l=l):
                        T = tuple(sorted(q.index(z) for z in w))
                        J = []
                        for f, (P, Q, _) in zip(V[T], rows[T], strict=True):
                            if f(u, v):
                                continue

                            def after(S, i=i, l=l):
                                return {
                                    q[e] if e < 5 else i if e == 5 else l for e in S
                                }

                            if len(set(P) | set(Q)) == 5:
                                assert after(P) == after(Q) == {0, i, l}
                            else:
                                assert {frozenset(after(P)), frozenset(after(Q))} == {
                                    frozenset([r, i, l]) for r in [0, 1]
                                }
                            J.append([int(f.derivative(z)(u, v)) for z in range(2)])
                        return J

                    I = matches([0, 1, 9 - i - l])
                    J = matches([0, i, l])
                    assert I and J and all(det(b, h) % p for b in I for h in J)
                    cnt["opposite_old"] += 1
                    continue
                u = field(d)[0](u)
            assert y >= 10 and mult == 1
            P = field(d)[1]
            M = prod(P([-(u ** (p**h)), 1]) for h in range(d))
            out *= PP([int(w) for w in M], p)
            cnt["other"] += d
    assert cnt["pole"] == 2 and cnt["same_old"] + cnt["same_new"] == 2
    assert out.degree() == (11 if y >= 10 else 0)
    print(p, x, y, G.degree(), dict(cnt), flush=True)
    return out


if __name__ == "__main__":
    B = data()
    print("base", B, flush=True)
    assert len({rr(*v) for v in sub(B, 3)}) == 7
    assert all(norm(diff(a, b)) % p for a, b in sub(B, 2))
    assert all(cross(*v) % p for v in sub(B, 3))
    assert all(cc(a, b, u)((x - c * y) % p, y % p) for a, b, u, (x, y) in sub(B, 4))
    for x in (0, 1):
        D = [verify(B, x, y) for y in range(2, 12)]
        assert D[-1].gcd(D[-2]).degree() == 0
        print("two opposite circle projections have gcd 1", flush=True)
