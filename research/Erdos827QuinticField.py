"""Function fields for moving pentads 3 and 6. See Erdos827QuinticLink."""

from collections import defaultdict
from functools import reduce

import flint

import Erdos827QuadraticLink as q
from Erdos827QuadraticLink import Mod, P, T, Z, comb, lru_cache, mod, r


def inv(n, G, k, j):
    a, b = ["1" + "".join(f"*x{i}" for i, x in enumerate(k) if x == h) for h in (1, -1)]
    code = f"""option(redSB);LIB "elim.lib";
 ring r=0,(w,x0,x1,x2,x3,t,u),dp;
 ideal G={G};ideal h=std(G+ideal({a}-u*{b},t-x{j}));
 int i;poly q;
 for(i=2;i<=5;i++){{
 q=var(i);if(dim(std(h+ideal(q)))>=1){{h=std(sat(h,ideal(q)));}}
 }}
 ring s=0,(w,x0,x1,x2,x3,t,u),(dp(5),dp(2));
 ideal H=std(imap(r,h));int j;intvec wt=1,1,1,1,1,0,0;
 for(j=1;j<=size(H);j++){{if(deg(H[j],wt)<=1){{string(H[j]);}}}}
 """
    return r.link.run(code).splitlines()


# The first block Gröbner equation is in t,U alone. The next
# triangular rows recover all torus variables over the quintic.
def setup(n, G):
    co.cache_clear()
    global F0, f, nc, mc, pts
    k, j = {6: ((0, 1, -1, 0), 1), 3: ((1, -1, 0, 0), 0)}[n]
    lines = inv(n, G, k, j)
    F0 = r.parse(lines[0])
    assert F0.degrees()[0] == 5 and lines[-1] == "w-1"
    assert len(F0.factor()[1]) == 1 and F0.factor()[1][0][1] == 1
    f = [Z([int(F0[i, j]) for j in range(1 + int(F0.degrees()[1]))]) for i in range(6)]
    nc = norm_coeffs()
    mc = {e: mod(x) for e, x in nc.items()}
    pts = points(n, lines)


zero = Z([])
one = Z([1])


def mul(x, y):
    a = [zero] * 9
    for i, b in enumerate(x):
        if b:
            for j, c in enumerate(y):
                if c:
                    a[i + j] += b * c
    d = one
    for k in (8, 7, 6, 5):
        if a[k]:
            d *= f[5]
            for j in range(k):
                a[j] = a[j] * f[5] - (a[k] * f[j - k + 5] if j >= k - 5 else zero)
    return a[:5], d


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
            row = [Z(row), zero, zero, zero, zero]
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
            mul(self.a, [one if j == i else zero for j in range(5)]) for i in range(5)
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


def points(n, lines):
    t = L([zero, one, zero, zero, zero])
    u = L(T)
    X = [L(0)] * 4

    def ev(s):
        return eval(
            s.replace("^", "**"),
            dict(t=t, u=u, __builtins__={}, **{f"x{i}": k for i, k in enumerate(X)}),
        )

    for i in range(3, -1, -1):
        row = min(
            (
                s
                for s in lines
                if f"x{i}" in s
                and "w" not in s
                and not any(f"x{j}" in s for j in range(i))
            ),
            key=len,
        )
        c0 = ev(row)
        X[i] = L(1)
        X[i] = -c0 / (ev(row) - c0)
    assert all(not ev(s) for s in lines[:-1])
    z = {}
    for (i, j), (b, e) in r.D[n][2].items():
        v = L((-1) ** b)
        for a, k in zip(X, e):
            v = v * a**k
        z[i, j] = z[j, i] = v
    assert not (X[{3: 0, 6: 1}[n]] - t)
    assert not (u * X[{3: 1, 6: 2}[n]] - t)
    pts = [(L(0), L(0)), (L(1), L(1))]
    for i in range(2, 5):
        v = (1 - z[1, i]) / (z[0, i] - z[1, i])
        pts.append((v * z[0, i], v))
    for i, j in comb(range(5), 2):
        assert not ((pts[i][0] - pts[j][0]) / (pts[i][1] - pts[j][1]) - z[i, j])
    return pts


# Use the universal degree-four resultant even if the quartic term
# vanishes on substitution. This keeps the same scale everywhere.
def norm_coeffs():
    R = flint.fmpz_mpoly_ctx.get(("t", "u", "a", "b", "c", "d", "e"))
    t, _u, *a = R.gens()
    F = R.from_dict({e + (0, 0, 0, 0, 0): v for e, v in F0.to_dict().items()})
    res = F.resultant(sum(x * t**i for i, x in enumerate(a)), 0)
    co = defaultdict(lambda: Z([]))
    for (k, l, *e), v in res.to_dict().items():
        assert k == 0 and sum(e) == 5
        co[tuple(i for i, k in enumerate(e) for _ in range(k))][l] = v
    return dict(co)


def norm(row, coef=None):
    if coef is None:
        coef = nc
    v = {(i, j): row[i] * row[j] for i in range(5) for j in range(i, 5)}
    w = {(i, j, k): v[i, j] * row[k] for i, j in v for k in range(j, 5)}
    return sum(c * v[i, j] * w[k, l, m] for (i, j, k, l, m), c in coef.items())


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


@lru_cache(None)
def co(p, r, i, j):
    return list(coeffs(q.r.sub(pts, (p, r, i, j))))


def at(L, pt):
    h = [[pow(v, i, P) for i in range(16)] for v in pt]
    for c, g, d in L:
        a = [Mod([], P)] * 5
        for (i, j, k, l), row in c:
            v = h[0][i] * h[1][j] * h[2][k] * h[3][l] % P
            for ix in range(5):
                a[ix] = a[ix] + v * row[ix]
        val = norm(a, mc)
        assert not val % g
        y = val // g
        assert y.degree() <= d
        yield y, d


def test(n, a, h, l, s, t, pairs, init):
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
