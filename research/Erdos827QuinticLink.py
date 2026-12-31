"""Two moving pentads sharing a pair, with one of type 3 or 6.
Requires the shape, triangle, section and rigid-link certificates.
All local expansions are over characteristic zero, before specialization.
"""

from collections import Counter
from functools import lru_cache
from itertools import permutations
from math import lcm

from flint import fmpq_mpoly_ctx, fmpz_mat
from flint import fmpq_poly as Q

import Erdos827QuinticField as m
from Erdos827QuinticField import Mod, P, comb, mod, norm, q, r

R = fmpq_mpoly_ctx.get(("s", "e"))
s, e = R.gens()


def unit(a, p):
    f = Q([a[i, 0] for i in range(p.degree())])
    g, x, _ = f.xgcd(p)
    assert g == 1
    return sum(v * s**i for i, v in enumerate(x))


def F(n, T, U, rev, inf):
    d = int(m.F0.degrees()[1])
    return sum(
        int(c) * T ** (5 - i if rev else i) * U ** (d - j if inf else j)
        for (i, j), c in m.F0.to_dict().items()
    )


# Work over Q[s]/p in the uniformizer e. Lift a simple root
# of the transformed equation and verify the truncated series.
def jet(n, b, rev, base, powr, p, branch=False, N=58):
    inf = b == "inf"
    p = Q(p)
    assert len(p.factor()[1]) == 1 and p.factor()[1][0][1] == 1
    phi = sum(v * s**i for i, v in enumerate(p))
    if isinstance(b, tuple) or b == "i":
        U = s + e
    elif inf:
        U = e
    else:
        U = b + e
    if branch:
        # U=i+v, t=v(1+e) or its reciprocal. Solve for v.

        # auxiliary equations in (v,e) over Q[i] constructed in 3 variables
        R3 = fmpq_mpoly_ctx.get(("s", "e", "v"))
        h, z, v = R3.gens()
        if n == 6:
            ff = F(n, z, v * z**2, rev, inf)
            assert not ff % z**4
            ff = ff // z**4
        else:
            ff = F(n, v * (1 + z), h + v, rev, inf) % (h * h + 1)
            assert not ff % v**2
            ff = ff // v**2
        C = [
            R.from_dict({(i, j): c for (i, j, l), c in ff.to_dict().items() if l == k})
            for k in range(1 + int(ff.degrees()[2]))
        ]
    else:
        if isinstance(base, int):
            base = R.constant(base)
        # Unknown v in t=base+e^powr*v
        R3 = fmpq_mpoly_ctx.get(("s", "e", "v"))
        h, z, v = R3.gens()
        lift = lambda f: R3.from_dict(
            {(i, j, 0): c for (i, j), c in f.to_dict().items()}
        )
        ff = F(n, lift(base) + z**powr * v, lift(U), rev, inf) % lift(phi)
        ff = ff // z ** min(k[1] for k in ff.to_dict())
        C = [
            R.from_dict({(i, j): c for (i, j, l), c in ff.to_dict().items() if l == k})
            for k in range(1 + int(ff.degrees()[2]))
        ]

    def apply(C, y, k):
        out = R.constant(0)
        for z in C[::-1]:
            out = ((out * y + z) % e**k) % phi
        return out

    y = R.constant(0) if branch and n == 3 else s
    assert not apply(C, y, 1), (b, rev, p, apply(C, y, 1))
    D = [i * c for i, c in enumerate(C)][1:]
    v = unit(apply(D, y, 1), p)
    k = 1
    while k < N:
        k = min(2 * k, N)
        y = ((y - apply(C, y, k) * v) % e**k) % phi
        v = ((v * (2 - apply(D, y, k) * v)) % e**k) % phi
    assert not apply(C, y, N)
    if branch and n == 6:
        U = y * e**2
        T = e
    elif branch:
        U = s + y
        T = y * (1 + e)
        assert y[0, 2] or y[1, 2]
    else:
        T = base + e**powr * y
    return T, U, rev, phi, int(p.degree()), N


def alljets(n):
    if n == 6:
        for b in (0, "inf"):
            rev = b == "inf"
            yield b, jet(n, b, rev, 0, 0, [1, 1])
            for k in (1, -1):
                yield b, jet(n, b, rev, 0, 0, [k, 1], True, N=100)
        yield 1, jet(n, 1, False, 0, 0, [1, 1])
        yield 1, jet(n, 1, False, 1, 1, [-1, 1])
        yield 1, jet(n, 1, False, 1, 1, [1, -1, -2, 1])
        yield -1, jet(n, -1, False, 0, 0, [1, 1])
        yield -1, jet(n, -1, False, 0, 0, [3, -2, 3])
        yield -1, jet(n, -1, False, 1, 1, [-1, -2, 1])
        return
    assert n == 3
    for b in [0, "inf"]:
        rev = b == "inf"
        yield b, jet(n, b, rev, 0, 0, [1, 1, 2])
        for a in (0, -2):
            yield b, jet(n, b, rev, 0, 1, [-a, 1])
        yield b, jet(n, b, not rev, 0, 1, [-2, 1])
    yield 1, jet(n, 1, False, 1, 1, [-1, 0, 0, -1, 1])
    yield 1, jet(n, 1, False, 0, 0, [1, 1])
    yield -1, jet(n, -1, False, 1 - e, 3, [-1, 4, 16])
    yield -1, jet(n, -1, False, -1, 1, [0, 1])
    yield -1, jet(n, -1, False, -1, 1, [1, 0, 1])
    yield "i", jet(n, "i", False, 1, 0, [1, 0, 1], True, N=90)
    yield "i", jet(n, "i", True, 1, 0, [1, 0, 1], True, N=90)
    # solve simple t=1 over Q(i)
    yield "i", jet(n, "i", False, 1 - s, 0, [1, 0, 1])


# At a regular quadratic place split off the named linear factors.
# Use a monic remainder on the entire complementary factor.
def regular(n, b, roots, M, N=14):
    phi = sum(a * s**i for i, a in enumerate(b))
    U = s + e

    def rd(x):
        return x % phi % e**N

    def seriesinv(x):
        y = unit(x % e, Q(list(b)))
        for i in range(N.bit_length()):
            y = rd(y * (2 - rd(x * y)))
        assert rd(x * y) == 1
        return y

    def make(rows, k):
        # rows has one coordinate list per power of t from 0 through 4
        data = [[0] * (5 * M) for z in range(N * 2 * k)]
        for i, A in enumerate(rows):
            for l, z in enumerate(A):
                for j in range(M):
                    for (a, c), v in z.to_dict().items():
                        data[(c * k + l) * 2 + a][M * i + j] = v
                    z = rd(z * U)

        def clear(row):
            a = lcm(*(x.denominator for x in row if x))
            return [int(x * a) for x in row]

        return b, fmpz_mat([clear(row) for row in data]), 2 * k, N

    G = [rd(sum(int(v) * U**j for j, v in enumerate(x))) for x in m.f]
    for rev, base in roots:
        t, _u, _, _, _, _ = jet(n, b, rev, base - s, 0, list(b), N=N)
        g = G[::-1] if rev else G
        div = [g[-1]]
        for y in g[-2:0:-1]:
            div.append(rd(y + t * div[-1]))
        assert not rd(g[0] + div[-1] * t)
        G = div if rev else div[::-1]
        yield make([[rd(t ** (4 - i if rev else i))] for i in range(5)], 1)
    k = len(G) - 1
    a = seriesinv(G[-1])
    G = [rd(-x * a) for x in G[:-1]]
    rows = [[R.constant(int(i == 0)) for i in range(k)]]
    for i in range(4):
        v = rows[-1]
        rows.append([rd(x + v[-1] * y) for x, y in zip([R.constant(0)] + v[:-1], G)])
    yield make(rows, k)


def extras(n, M):
    if n == 3:
        yield from regular(n, (3, -2, 3), [(False, s)], M, N=20)
    if n == 6:
        for b, roots in [
            ((-1, -2, 1), [(True, 0)]),
            ((1, -4, 1), [(True, 0), (False, 0)]),
            ((-1, 2, 1), [(False, 0)]),
            ((1, -6, 1), [(False, -s)]),
        ]:
            yield from regular(n, b, roots, M, N=18)


def mat(b, jet, M):
    t, u, rev, phi, d, N = jet
    rows = [[0] * (5 * M) for _ in range(N * d)]
    for i in range(5):
        x = t ** (4 - i if rev else i) % phi % e**N
        for j in range(M):
            for (k, l), a in x.to_dict().items():
                rows[l * d + k][i * M + j] = a
            x = x * u % phi % e**N
            if not x:
                break

    def reduce(row):
        a = lcm(*(x.denominator for x in row if x))
        return [int(x * a) for x in row]

    return fmpz_mat([reduce(row) for row in rows]), d, N


def prepare(n, M):
    global mats
    mats = [(b, *mat(b, j, M)) for b, j in alljets(n)] + list(extras(n, M))


# Exact lower bounds for vanishing orders after reduction by A's mark.
# Each output row was independently cleared of rational denominators.
# For U=infinity, first reverse all rows to the same maximum degree.
def jetbound(c):
    M = MM
    maxd = max(x.degree() for row in c.values() for x in row)
    assert maxd < M
    keys = list(c)

    def rows(rev):
        out = []
        for row in c.values():
            r = []
            for x in row:
                t = x.coeffs()
                if rev:
                    t = [0] * (maxd + 1 - len(t)) + t[::-1]
                r += t + [0] * (M - len(t))
            out.append(r)
        return fmpz_mat(out).transpose()

    a, ar = rows(False), rows(True)
    hit = []
    for b, H, d, N in mats:
        val = (H * (ar if b == "inf" else a)).tolist()
        hit.append((b, d, N, val))

    def bound(mark):
        g = Mod([1], P)
        D = 4 * int(m.F0.degrees()[1]) + maxd * 5
        if mark:
            code = [m.q.canon(mark, k) for k in keys]

        def good(row):
            if not any(row):
                return False
            if not mark:
                return True
            result = {}
            for x, cs in zip(row, code):
                if x:
                    for e, y in cs:
                        result[e] = result.get(e, 0) + x * y
            return any(result.values())

        for b, d, N, val in hit:
            v = next((i // d for i, row in enumerate(val) if good(row)), N)
            if isinstance(b, tuple):
                g *= Mod(list(b), P) ** (v * (d // 2))
            elif b == "i":
                g *= Mod([1, 0, 1], P) ** v
            elif b == "inf":
                D -= v * d
            else:
                g *= Mod([-b, 1], P) ** (v * d)
        return g, D - g.degree()

    return {key: bound(key) for key in [(0, 3), (0, 5), (3, 5), (3, 4)]}


MM = 90


@lru_cache(None)
def jco(s, t, i, j):
    C = m.co(s, t, i, j)
    return [
        ([(e, [mod(y) for y in row]) for e, row in c.items()], jetbound(c)) for c in C
    ]


@lru_cache(None)
def init(s, t, i, j, mark):
    return [(c, *bound[mark]) for c, bound in jco(s, t, i, j)]


def pr(n, a):
    def z(i, j):
        x, y = a[i]
        v, w = a[j]
        return (x - v) * pow(y - w, -1, P) % P

    if n == 3:
        t = z(1, 4)
        u = t * pow(z(2, 3), -1, P) % P
    if n == 6:
        t = z(2, 3) * pow(z(0, 4), -1, P) % P
        u = t * z(0, 4) * pow(z(1, 2), -1, P) % P
    F = Mod([int(mod(p)(u)) for p in m.f], P)
    assert not F(t) and F.degree() == 5 and F.gcd(F.derivative()).degree() == 0
    for pt, w in zip(m.pts, a):
        for c, v in zip(pt, w):
            assert mod(c.d)(u)
            assert sum(mod(b)(u) * t**k for k, b in enumerate(c.a)) == mod(c.d)(u) * v
    return t, u, F


# Raw homogeneous-degree-four resultants test contact before any
# fixed-factor division. On the other four sheets, coprimality suffices.
def diag(n, a, h, l, reverse=False):
    t, u, F = pr(n, a)
    other = F // Mod([-t, 1], P)
    candidates = [
        (i, j, j, k) for i, j, k in permutations(sorted(set(range(5)) - {h, l}))
    ]
    S, T = h, l
    if reverse:
        S, T = l, h
        candidates = [(0, 2, 0, 2)] if h == 3 else [(0, 1, 0, 1)]
    for i, j, x, y in candidates:
        aa = r.sub(m.pts, (h, l, x, y))
        pp = q.norm(a, h, l, x) + q.norm(a, h, l, y)
        bb = r.sub(m.pts, (S, T, i, j))
        if not all(mod(v.d)(u) for v in aa + bb):
            continue
        H = m.power(aa + bb)
        degrees = []
        for c, (a1, a2, E) in zip(m.co(S, T, i, j), q.basis(), strict=True):
            h0 = [Mod([], P)] * 5
            for e, b in c.items():
                w = 1
                for z0, v0 in zip(pp, e):
                    w = w * pow(z0, v0, P) % P
                for ix in range(5):
                    h0[ix] = h0[ix] + w * mod(b[ix])
            if Mod([int(p(u)) for p in h0], P).gcd(other).degree() > 0:
                break
            v = norm(h0, m.mc)
            if not v:
                break
            b = 0
            while not v(u):
                v = v // Mod([-u, 1], P)
                b += 1
            if b == 1:
                if sum(H(e) * z for e, z in E):
                    break
            elif b == 2 and not reverse:
                if not (
                    len(set(a1) & set(a2)) == 1
                    and ({1, 4} <= set(a1) or {1, 4} <= set(a2))
                ):
                    break
            elif b != 0:
                break
            degrees.append(b)
        else:
            return i, j, x, y, tuple(degrees.count(m) for m in range(3))


def raw_check(a, H, L, S, T, p):
    for h, l, s, t in ((L, H, T, S), (H, L, S, T)):
        for i, j in comb(sorted(set(range(5)) - {s, t}), 2):
            for x, y, pt in q.mix(a, h, l):
                for c in m.co(s, t, i, j):
                    row = [Mod([], P)] * 5
                    for e, b in c.items():
                        w = 1
                        for z, v in zip(pt, e):
                            w = w * pow(z, v, P) % P
                        for k in range(5):
                            row[k] = row[k] + w * mod(b[k])
                    if norm(row, m.mc).gcd(p).degree() > 0:
                        break
                else:
                    return h, l, s, t, i, j, x, y


def cyclic(n, h, l):
    labels = [h, l] + sorted(set(range(5)) - {h, l})
    X = [tuple(r.sub(m.pts, (h, l, i, i))[:2]) for i in labels]
    X += [(1 - x, 1 - y) for x, y in X[2:]]

    def z(i, j):
        return (X[i][0] - X[j][0]) / (X[i][1] - X[j][1])

    i, j, k, b = (0, 2, 3, 7) if (n, h, l) == (3, 4, 2) else (0, 1, 2, 6)
    assert not (z(i, j) * z(k, b) - z(i, k) * z(j, b))


def main():
    if not __debug__:
        raise RuntimeError("Run without -O")
    samples = list(q.samples())
    bases = {}
    A = [(k, a) for k, a in samples[:8] if k not in (2, 7)]
    assert [k for k, a in A] == [3, 4, 5, 6, 9, 10]
    for k, a in A:
        G, d = r.el.base(k, *r.D[k][1:])
        bases[k] = G
        roots = r.sections(k, G, d)
        for p in [a] if k not in (3, 6) else [a, dict(samples[8:])[k]]:
            assert tuple((r.el.F(i), r.el.F(j)) for i, j in p) in roots
        print("section", k, "checked", flush=True)
    total = Counter()
    for n in (3, 6):
        m.setup(n, bases[n])
        a0 = dict(A)[n]
        t, u, _ = pr(n, a0)
        assert u != pr(n, dict(samples[8:])[n])[1]
        print("projection", n, t, u, flush=True)
        prepare(n, MM)
        for s, t in comb(range(5), 2):
            pa = list(comb(sorted(set(range(5)) - {s, t}), 2))
            for k, a in A:
                if n == 6 and k == 3:
                    continue
                for h, l in permutations(range(5), 2):
                    v = m.test(k, a, h, l, s, t, pa, init)
                    if v is None:
                        total[n, "empty"] += 1
                        continue
                    g, inf = v
                    assert g and not inf and k == n, (n, s, t, k, h, l, inf, g)
                    if (n, s, t, h, l) == (3, 0, 3, 0, 3):
                        p = Mod([2484, 1], P)
                        assert not g % p and raw_check(a, h, l, s, t, p)
                        g = g // p
                    rev = (n, s, t, h, l) in {
                        (3, 1, 3, 3, 1),
                        (3, 2, 4, 4, 2),
                        (6, 2, 4, 4, 2),
                    }
                    assert (s, t) == (h, l) or rev
                    assert g == Mod([-u, 1], P) ** (
                        1 if rev else (36 if (n, s, t) == (6, 3, 4) else 35)
                    ), (
                        n,
                        s,
                        t,
                        h,
                        l,
                        g.factor(),
                    )
                    w = diag(n, a, h, l, rev)
                    assert w
                    if rev:
                        cyclic(n, h, l)
                    total[n, "swap" if rev else "diag"] += 1
                    print(n, s, t, h, l, g.degree(), w, flush=True)
            m.co.cache_clear()
            jco.cache_clear()
            init.cache_clear()
    print("all", sum(total.values()), total, flush=True)
    assert total == {
        (3, "empty"): 1188,
        (3, "diag"): 10,
        (3, "swap"): 2,
        (6, "swap"): 1,
        (6, "empty"): 989,
        (6, "diag"): 10,
    }


if __name__ == "__main__":
    main()
