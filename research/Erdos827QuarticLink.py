"""Two moving pentads with two shared points, one of type 7.
Requires the previous shape, triangle projection and section certificates.
Uses exact characteristic-zero fixed divisors, then specialization at 10009.
"""

from collections import Counter, defaultdict
from functools import reduce
from itertools import permutations

import flint

import Erdos827QuadraticLink as q
from Erdos827QuadraticLink import Mod, P, T, Z, comb, lru_cache, mod, r

F0 = r.parse(r.forms["7012"])
f = [Z([int(F0[i, j]) for j in range(6)]) for i in range(5)]
zero = Z([])
one = Z([1])


def mul(x, y):
    a = [zero] * 7
    for i, b in enumerate(x):
        if b:
            for j, c in enumerate(y):
                if c:
                    a[i + j] += b * c
    d = one
    for k in (6, 5, 4):
        if a[k]:
            d *= f[4]
            for j in range(k):
                a[j] = a[j] * f[4] - (a[k] * f[j - k + 4] if j >= k - 4 else zero)
    return a[:4], d


def det(rows):
    if len(rows) == 1:
        return rows[0][0]
    return sum(
        x * det([y[:i] + y[i + 1 :] for y in rows[1:]]) * (-1) ** i
        for i, x in enumerate(rows[0])
        if x
    )


class L:
    def __init__(self, row, d=one):
        if not isinstance(row, (list, tuple)):
            row = [Z(row), zero, zero, zero]
        assert d
        g = reduce(Z.gcd, row, d)
        self.a = tuple(x // g for x in row)
        self.d = d // g

    def __add__(self, y):
        if not isinstance(y, L):
            y = L(y)
        return L([x * y.d + z * self.d for x, z in zip(self.a, y.a)], self.d * y.d)

    __radd__ = __add__

    def __neg__(self):
        return L([-x for x in self.a], self.d)

    def __sub__(self, y):
        return self + -y

    def __rsub__(self, y):
        return -self + y

    def __mul__(self, y):
        if not isinstance(y, L):
            y = L(y)
        a, d = mul(self.a, y.a)
        return L(a, d * self.d * y.d)

    __rmul__ = __mul__

    def inverse(self):
        rows = [
            mul(self.a, [one if j == i else zero for j in range(4)]) for i in range(4)
        ]
        M = [x for x, d in rows]
        res = L(
            [
                (-1) ** i * d * self.d * Z(det([x[1:] for x in M[:i] + M[i + 1 :]]))
                for i, (z, d) in enumerate(rows)
            ],
            det(M),
        )
        assert not self * res - 1
        return res

    def __truediv__(self, y):
        if not isinstance(y, L):
            y = L(y)
        return self * y.inverse()

    def __rtruediv__(self, y):
        return self.inverse() * y

    def __pow__(self, n):
        if n < 0:
            return self.inverse() ** (-n)
        if n == 0:
            return L(1)
        if n == 1:
            return self
        h = self ** (n // 2)
        return h * h * (self if n % 2 else 1)

    def __bool__(self):
        return any(self.a)


def points(base):
    lines = r.inverse_rows(7, base, r.D[7][2])
    assert list(map(int, F0.degrees())) == [4, 5]
    t = L([zero, one, zero, zero])
    u = L(T)
    X = [L(0)] * 4

    def ev(s):
        return eval(
            s.replace("^", "**"),
            dict(t=t, u=u, __builtins__={}, **{f"x{i}": k for i, k in enumerate(X)}),
        )

    for i in range(3, -1, -1):
        row = next(s for s in lines if f"x{i}" in s)
        c0 = ev(row)
        X[i] = L(1)
        X[i] = -c0 / (ev(row) - c0)
    assert all(not ev(s) for s in lines[:-1])
    z = {}
    for (i, j), (b, e) in r.D[7][2].items():
        v = L((-1) ** b)
        for a, k in zip(X, e):
            v = v * a**k
        z[i, j] = z[j, i] = v
    pts = [(L(0), L(0)), (L(1), L(1))]
    for i in range(2, 5):
        v = (1 - z[1, i]) / (z[0, i] - z[1, i])
        pts.append((v * z[0, i], v))
    for i, j in comb(range(5), 2):
        assert not ((pts[i][0] - pts[j][0]) / (pts[i][1] - pts[j][1]) - z[i, j])
    return pts


# Use the universal degree-three resultant even if the cubic term
# vanishes on substitution. This keeps the same scale everywhere.
def norm_coeffs():
    R = flint.fmpz_mpoly_ctx.get(("t", "u", "a", "b", "c", "d"))
    t, _u, *a = R.gens()
    F = R.from_dict({e + (0, 0, 0, 0): v for e, v in F0.to_dict().items()})
    res = F.resultant(sum(x * t**i for i, x in enumerate(a)), 0)
    co = defaultdict(lambda: Z([]))
    for (k, l, *e), v in res.to_dict().items():
        assert k == 0 and sum(e) == 4
        co[tuple(i for i, k in enumerate(e) for _ in range(k))][l] = v
    return dict(co)


nc = norm_coeffs()
mc = {e: mod(x) for e, x in nc.items()}


def norm(row, nc=nc):
    L = [row[i] * row[j] for i in range(4) for j in range(4)]
    return sum(v * L[i * 4 + j] * L[k * 4 + l] for (i, j, k, l), v in nc.items())


def power(pt):
    a = [[x**i for i in range(5)] for x in pt]

    @lru_cache(None)
    def val(e):
        res = L(1)
        for k, i in enumerate(e):
            if i:
                res = res * a[k][i]
        return res

    return val


def coeffs(pt):
    val = power(pt)
    for A, B, E in q.basis():
        c = defaultdict(lambda: L(0))
        for e, k in E:
            c[e[:4]] += val(e[4:]) * k
        d = one
        for x in c.values():
            d = d * (x.d // d.gcd(x.d))
        yield {e: tuple(i * (d // x.d) for i in x.a) for e, x in c.items() if x}


def rem(c, m):
    out = defaultdict(lambda: [zero] * 4)
    for e, row in c.items():
        for t, z in q.canon(m, e):
            for j, h in enumerate(row):
                out[t][j] += z * h
    return {t: u for t, u in out.items() if any(u)}


def dedup(c):
    seen = set()
    U = []
    for row in c.values():
        k = tuple(tuple(x.coeffs()) for x in row)
        if k not in seen:
            U.append(row)
            seen.add(k)
            seen.add(tuple(tuple(-y for y in r) for r in k))
    return U


# Select a spanning set over Q. Pivots mod P prove independence,
# the rank over Q checks that no direction has been lost.
def basis(c):
    rows = dedup(c)
    d = 1 + max(v.degree() for row in rows for v in row)
    M = flint.fmpz_mat([[int(x[j]) for x in row for j in range(d)] for row in rows])
    if len(rows) < 12:
        return rows
    m = flint.nmod_mat(M, 10009).transpose()
    u, rank = m.rref()
    if rank == len(rows):
        return rows
    idx = [next(j for j in range(len(rows)) if u[i, j]) for i in range(rank)]
    if M.rank() != rank:
        return rows
    return [rows[i] for i in idx]


# Lift Vandermonde rows entrywise to small integers. Any m of them
# are independent, so four residue hyperplanes cannot cover the set.
def bound2(c):
    rows = basis(c)
    d = 1 + max(v.degree() for row in rows for v in row)
    M = flint.fmpz_mat([[int(x[j]) for x in row for j in range(d)] for row in rows])
    m = len(rows)
    N = 4 * m - 3
    assert N < P
    C = flint.fmpz_mat([[pow(i, j, P) for j in range(m)] for i in range(N)]) * M
    g = zero
    deg = -1
    for row in C.tolist():
        a = [Z(row[j * d : j * d + d]) for j in range(4)]
        v = norm(a)
        g = g.gcd(v)
        deg = max(deg, v.degree())
    return g, deg


@lru_cache(None)
def co(p, r, i, j):
    return list(coeffs(q.r.sub(pts, (p, r, i, j))))


@lru_cache(None)
def init(p, r, i, j, m):
    out = []
    for c in co(p, r, i, j):
        b = rem(c, m)
        g, d = bound2(b)
        assert g.degree() == mod(g).degree()
        out.append(
            (
                [(e, [mod(x) for x in row]) for e, row in b.items()],
                mod(g),
                d - g.degree(),
            )
        )
    return out


def at(L, pt):
    h = [[pow(v, i, P) for i in range(16)] for v in pt]
    for c, g, d in L:
        a = [Mod([], P)] * 4
        for (i, j, k, l), row in c:
            v = h[0][i] * h[1][j] * h[2][k] * h[3][l] % P
            for ix in range(4):
                a[ix] = a[ix] + v * row[ix]
        val = norm(a, mc)
        assert not val % g
        y = val // g
        assert y.degree() <= d
        yield y, d


def test(n, a, h, l, s, t, pairs):
    g = None
    inf = True
    for i, j in pairs:
        for x, y, pt in q.mix(a, h, l):
            I = (h, l, x, y)
            edge = r.D[n][0][next(iter(set(range(5)) - set(I)))]
            mark = tuple(sorted([0, 5, 3, 4][I.index(i)] for i in edge))
            if 4 in mark and 3 not in mark:
                mark = tuple(sorted(3 if k == 4 else k for k in mark))
                pt = pt[2:] + pt[:2]
                I = (h, l, y, x)
            pol = init(s, t, i, j, mark)
            f = Mod([1], P)
            drop = False
            for v, d in at(pol, pt):
                if v.degree() < d:
                    drop = True
                if g is None:
                    f *= v
                else:
                    f = f * v % g
            if not drop:
                inf = False
            if f and g is None:
                g = f
            elif g is not None:
                g = g.gcd(f)
            if g is not None and g.degree() == 0 and not inf:
                return None
    return g, inf


# Here T_B reduces to T_A. Check the other three sheets separately.
# On the coincident sheet, certify the order of each raw comparison
# via an exact identity (order 1) or a collapsing triangle (order 2).
def check_diagonal(a, h, l):
    x, y = a[2]
    t = x * pow(y, -1, P) % P
    u = (x - 1) * pow(y - 1, -1, P) % P
    F = Mod([int(mod(p)(u)) for p in f], P)
    roots = [int(k) for k, m in F.roots()]
    assert F.degree() == 4 and len(roots) == 4 and t in roots
    for pt, w in zip(pts, a):
        for c, v in zip(pt, w):
            assert mod(c.d)(u)
            assert sum(mod(b)(u) * t**k for k, b in enumerate(c.a)) == mod(c.d)(u) * v
    for i, j, k in permutations(sorted(set(range(5)) - {h, l})):
        # A contains j,k and B contains i,j. On the diagonal, positions 1 and 4 coincide.
        aa = r.sub(pts, (h, l, j, k))
        pp = q.norm(a, h, l, j) + q.norm(a, h, l, k)
        bb = r.sub(pts, (h, l, i, j))
        if not all(mod(v.d)(u) for v in aa + bb):
            continue
        H = power(aa + bb)
        degrees = []
        for c, (a1, a2, E) in zip(co(h, l, i, j), q.basis(), strict=True):
            h0 = [Mod([], P)] * 4
            for e, b in c.items():
                w = 1
                for z0, v0 in zip(pp, e):
                    w = w * pow(z0, v0, P) % P
                for ix in range(4):
                    h0[ix] = h0[ix] + w * mod(b[ix])
            if any(
                not sum(p(u) * rt**k for k, p in enumerate(h0))
                for rt in roots
                if rt != t
            ):
                break
            v = norm(h0, mc)
            if not v:
                break
            m = 0
            while not v(u):
                v = v // Mod([-u, 1], P)
                m += 1
            if m == 1:
                if sum(H(e) * k for e, k in E):
                    break
            elif m == 2:
                if not (
                    len(set(a1) & set(a2)) == 1
                    and ({1, 4} <= set(a1) or {1, 4} <= set(a2))
                ):
                    break
            elif m != 0:
                break
            degrees.append(m)
        else:
            return i, j, k, tuple(degrees.count(m) for m in range(3))


def opposite_window(a):
    # Use the other endpoint of 24. No fixed divisors are removed here.
    # Positions in the window are 4, A0, A1, B0, B3.
    pt = q.norm(a, 4, 2, 0) + q.norm(a, 4, 2, 1)
    u = 448
    assert mod(f[4])(u)
    comparisons = co(4, 2, 0, 3)
    assert len(comparisons) == 45
    for c in comparisons:
        row = [Mod([], P)] * 4
        for e, b in c.items():
            w = 1
            for z, v in zip(pt, e):
                w = w * pow(z, v, P) % P
            for k in range(4):
                row[k] = row[k] + w * mod(b[k])
        assert norm(row, mc)(u)
    print("B 2 4: opposite endpoint excludes 448", flush=True)


def main():
    global pts
    if not __debug__:
        raise RuntimeError("Run without -O")
    A = list(q.samples())[1:8]
    assert [n for n, a in A] == [3, 4, 5, 6, 7, 9, 10]
    for n, a in A:
        g, d = r.el.base(n, *r.D[n][1:])
        roots = r.sections(n, g, d)
        assert tuple((r.el.F(i), r.el.F(j)) for i, j in a) in roots
        if n == 7:
            pts = points(g)
        print("section", n, "checked", flush=True)
    cases = Counter()
    for s, t in comb(range(5), 2):
        pa = list(comb(sorted(set(range(5)) - {s, t}), 2))
        for n, a in A:
            for h, l in permutations(range(5), 2):
                result = test(n, a, h, l, s, t, pa)
                if result is None:
                    cases[n, "empty"] += 1
                    continue
                g, inf = result
                assert (
                    n == 7 and (h, l) == (s, t) and not inf and g and g.degree() > 0
                ), (n, h, l, s, t, g, inf)
                u = (a[2][0] - 1) * pow(a[2][1] - 1, -1, P) % P
                assert u == 9093
                if (s, t) == (2, 4):
                    other = Mod([-448, 1], P)
                    assert not g % other
                    opposite_window(a)
                    g = g // other
                assert g == Mod([-u, 1], P) ** g.degree()
                check = check_diagonal(a, h, l)
                assert check
                print("B", s, t, "diagonal", g.degree(), check, flush=True)
                cases[n, "diagonal"] += 1
        init.cache_clear()
        co.cache_clear()
    assert cases == Counter(
        {**{(n, "empty"): 200 if n != 7 else 190 for n, _ in A}, (7, "diagonal"): 10}
    )
    print("all", sum(cases.values()), cases, flush=True)


if __name__ == "__main__":
    main()
