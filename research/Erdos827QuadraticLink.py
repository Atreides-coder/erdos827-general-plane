"""Two moving pentads sharing two points, with at least one type 2.
Requires Erdos827TriangleLink and Erdos827RigidLink checks first.
Work in Q(T)[w]/(w^2-D), then project the second curve to its T-line.
The modular test is only used after char-zero fixed divisors are removed.
"""

import Erdos827CrossMarks as cm
from flint import fmpz_poly as Z, nmod_poly as Mod
import Erdos827RigidLink as r
from itertools import combinations as comb
from functools import lru_cache
from collections import defaultdict, Counter
from math import comb as choose

P = 10009
T = Z([0, 1])
D = Z([1, -10, 79, -76, 79, -10, 1])


class Q:
    def __init__(self, a, b=0, d=1):
        a, b, d = map(Z, (a, b, d))
        assert d
        g = a.gcd(b).gcd(d)
        self.a, self.b, self.d = a // g, b // g, d // g

    def __add__(self, x):
        if not isinstance(x, Q):
            x = Q(x)
        return Q(self.a * x.d + x.a * self.d, self.b * x.d + x.b * self.d, self.d * x.d)

    __radd__ = __add__

    def __neg__(self):
        return Q(-self.a, -self.b, self.d)

    def __sub__(self, x):
        return self + -x

    def __rsub__(self, x):
        return -self + x

    def __mul__(self, x):
        if not isinstance(x, Q):
            x = Q(x)
        return Q(
            self.a * x.a + D * self.b * x.b, self.a * x.b + self.b * x.a, self.d * x.d
        )

    __rmul__ = __mul__

    def __truediv__(self, x):
        if not isinstance(x, Q):
            x = Q(x)
        return self * Q(x.a * x.d, -x.b * x.d, x.a * x.a - D * x.b * x.b)

    def __pow__(self, n):
        if n < 0:
            return (Q(1) / self) ** (-n)
        if n == 0:
            return Q(1)
        if n == 1:
            return self
        v = self ** (n // 2)
        return v * v * (self if n % 2 else 1)

    def __bool__(self):
        return bool(self.a or self.b)

    def __repr__(self):
        return str((self.a, self.b, self.d))


def points():
    lines = r.inverse_rows(2, base2, r.D[2][2])
    f = r.parse(lines[0])
    a, b, c = [Z([int(f[i, j]) for i in range(5)]) for j in [2, 1, 0]]
    assert (
        list(map(int, f.degrees())) == [4, 2]
        and b * b - 4 * a * c == D * (T - 1) ** 2
        and D.gcd(D.derivative()).degree() == 0
    )
    u = Q(-b, T - 1, 2 * a)
    t = Q(T)
    X = [Q(0)] * 4

    def ev(s):
        return eval(
            s.replace("^", "**"),
            dict(t=t, u=u, __builtins__={}, **{"x%d" % i: k for i, k in enumerate(X)}),
        )

    for i in range(3, -1, -1):
        row = next(s for s in lines if "x%d" % i in s)
        c0 = ev(row)
        X[i] = Q(1)
        X[i] = -c0 / (ev(row) - c0)
    assert all(not ev(s) for s in lines[:-1])
    z = {}
    for (i, j), (b, e) in r.D[2][2].items():
        v = Q((-1) ** b)
        for a, k in zip(X, e):
            v = v * a**k
        z[i, j] = z[j, i] = v
    pts = [(Q(0), Q(0)), (Q(1), Q(1))]
    for i in range(2, 5):
        q = (1 - z[1, i]) / (z[0, i] - z[1, i])
        pts.append((q * z[0, i], q))
    for i, j in comb(range(5), 2):
        assert not ((pts[i][0] - pts[j][0]) / (pts[i][1] - pts[j][1]) - z[i, j])
    return pts


def basis():
    for A, B in comb(comb(range(5), 3), 2):
        f = r.coll(A, B)
        yield A, B, [(e, int(v)) for e, v in f.to_dict().items()]


def coeffs(pt):
    # window 0,1,2 = anchor and two fixed A, 3,4 varying B
    power = [[a**i for i in range(5)] for a in pt]
    for A, B, terms in basis():
        s = defaultdict(lambda: Q(0))
        for e, c in terms:
            h = Q(c)
            for x, i in zip(power, e[4:]):
                if i:
                    h = h * x[i]
            s[e[:4]] += h
        d = Z([1])
        for v in s.values():
            d = d * (v.d // d.gcd(v.d))
        assert d
        yield A, B, {m: (v.a * (d // v.d), v.b * (d // v.d)) for m, v in s.items() if v}


def mod(g):
    return Mod([int(c) % P for c in g], P)


def at(L, pt):
    powr = [[pow(x, j, P) for j in range(16)] for x in pt]
    ds = mod(D)
    for A, B, c, g, d in L:
        x = Mod([], P)
        y = Mod([], P)
        for (i, j, k, l), a, b in c:
            h = (powr[0][i] * powr[1][j] * powr[2][k] * powr[3][l]) % P
            x += a * h
            y += b * h
        v = x * x - ds * y * y
        assert not v % g
        yield A, B, v // g, d


def samples():
    for s in cm.SAMPLES:
        n, *arr = map(int, s.split())
        yield n, list(zip(arr[::2], arr[1::2]))


def norm(a, p, q, i):
    return [(a[i][k] - a[p][k]) * pow(a[q][k] - a[p][k], -1, P) % P for k in range(2)]


def mix(a, p, q):
    for i, j in comb(sorted(set(range(5)) - {p, q}), 2):
        yield i, j, norm(a, p, q, i) + norm(a, p, q, j)


@lru_cache(None)
def canon(m, e):
    f = r.mark(*m)
    return [
        (v[4:], int(z))
        for v, z in (r.R.from_dict({(0, 0, 0, 0) + e: 1}) % f).to_dict().items()
    ]


@lru_cache(None)
def co(p, q, i, j):
    return list(coeffs(r.sub(pts, (p, q, i, j))))


def reducec(c, m):
    s = defaultdict(lambda: [Z([]), Z([])])
    for e, (x, y) in c.items():
        for v, k in canon(m, e):
            s[v][0] += x * k
            s[v][1] += y * k
    return {e: l for e, l in s.items() if any(l)}


@lru_cache(None)
def init(p, q, i, j, m):
    out = []
    for A, B, c in co(p, q, i, j):
        c = reducec(c, m)
        assert c
        a, b = list(c.values())[0]
        g = a * a - D * b * b
        degree = 0
        for h, k in c.values():
            g = g.gcd(h * h - D * k * k)
            degree = max(degree, (h * h - D * k * k).degree())
        for (h, k), (p, q) in comb(c.values(), 2):
            t = h * p - D * k * q
            g = g.gcd(t)
            degree = max(degree, t.degree())
        assert g.degree() == mod(g).degree()
        out.append(
            (
                A,
                B,
                [(e, mod(x), mod(y)) for e, (x, y) in c.items()],
                mod(g),
                degree - g.degree(),
            )
        )
    return out


def run(n, a, h, l, s, t):
    g = None
    inf = True
    for H, L, U, V in [(h, l, s, t), (l, h, t, s)]:
        for i, j in comb(sorted(set(range(5)) - {s, t}), 2):
            for x, y, pt in mix(a, H, L):
                I = (H, L, x, y)
                edge = r.D[n][0][next(iter(set(range(5)) - set(I)))]
                mark = tuple(sorted([0, 5, 3, 4][I.index(i)] for i in edge))
                pol = init(U, V, i, j, mark)
                f = Mod([1], P)
                drop = []
                for m, (A, B, v, d) in enumerate(at(pol, pt)):
                    assert v.degree() <= d
                    if v.degree() < d:
                        drop.append(m)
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
                    return 0, False, None
    assert g is not None
    return g.degree(), inf, g


def sub(pt, I):
    h, l, i, j = I
    return [
        (pt[k][e] - pt[h][e]) / (pt[l][e] - pt[h][e]) for k in (i, j) for e in [0, 1]
    ]


@lru_cache(None)
def powers(I):
    return [[x**i for i in range(16)] for x in sub(pts, I)]


@lru_cache(None)
def mn(I, e):
    p = Q(1)
    for v, k in zip(powers(I), e):
        if k:
            p = p * v[k]
    return p


def expand(z, inv, m, degree):
    row = z.coeffs()
    return [
        Z(
            [
                int(row[j]) * choose(j, i) if i <= j < len(row) else 0
                for j in (range(degree, -1, -1) if inv else range(i, degree + 1))
            ]
        )
        for i in range(m)
    ]


def verify(c, I, inv, m):
    # evaluate norm of numerator at t=T or 1/T to order m in t-t0.
    # For inverse, coefficient i is scaled by T^(deg-i).
    d = max(max(h.degree(), k.degree()) for h, k in c.values())
    x = [Q(0) for i in range(m)]
    y = x[:]
    for e, (h, k) in c.items():
        for w, z in [(x, h), (y, k)]:
            for i, v in enumerate(expand(z, inv, m, d)):
                if v:
                    w[i] += mn(I, e) * v
    dd = expand(D, inv, m, 6)
    for i in range(m):
        z = Q(0)
        for j in range(i + 1):
            z += x[j] * x[i - j] * (T**6 if inv else 1)
            for k in range(i - j + 1):
                z -= y[j] * y[k] * dd[i - j - k]
        if z:
            return False
    return True


def extract(a, h, l, s, t, inv):
    z = a[2][0] * pow(a[2][1], -1, P) % P
    if inv:
        z = pow(z, -1, P)
    v = Mod([-z, 1], P)
    for H, L, U, V in [(h, l, s, t), (l, h, t, s)]:
        for i, j in comb(sorted(set(range(5)) - {s, t}), 2):
            for x, y, pt in mix(a, H, L):
                I = (H, L, x, y)
                edge = r.D[2][0][next(iter(set(range(5)) - set(I)))]
                mark = tuple(sorted([0, 5, 3, 4][I.index(i)] for i in edge))
                pol = init(U, V, i, j, mark)
                orders = []
                for m, (A, B, f, d) in enumerate(at(pol, pt)):
                    if not f:
                        break
                    if f(z) != 0:
                        continue
                    k = 0
                    while not f % v:
                        f = f // v
                        k += 1
                    if not pol[m][3](z):
                        break
                    if not verify(co(U, V, i, j)[m][2], I, inv, k):
                        break
                    orders.append(k)
                else:
                    return I, (i, j), sum(orders)


def flip(q, inv, sg):
    if not inv:
        return Q(q.a, sg * q.b, q.d)
    d = max(q.a.degree(), q.b.degree() + 3, q.d.degree())

    def rev(g, d):
        return Z([int(g[i]) for i in range(d, -1, -1)])

    return Q(rev(q.a, d), rev(q.b, d - 3) * sg, rev(q.d, d))


def chk(h, l, s, t, inv, sg):
    I = [h, l] + sorted(set(range(5)) - {h, l})
    J = [s, t] + sorted(set(range(5)) - {s, t})
    u = [(Q(0), Q(0)), (Q(1), Q(1))]
    for Z0, L in [(pts, I), ([tuple(flip(v, inv, sg) for v in y) for y in pts], J)]:
        for i in L[2:]:
            x, y = Z0[i]
            a, b = Z0[L[0]]
            c, d = Z0[L[1]]
            u.append(((x - a) / (c - a), (y - b) / (d - b)))

    def radius(w):
        (a, b), (c, d), (x, y) = [u[k] for k in w]
        l = (a - c) * (b - y) - (a - x) * (b - d)
        if not l:
            return None
        return (a - c) * (b - d) * (a - x) * (b - y) * (c - x) * (d - y) / (l * l)

    R = {e: radius(e) for e in comb(range(8), 3)}
    if any(z is None for z in R.values()):
        return "deg"
    for w in comb(range(8), 5):
        if all(x - y for x, y in comb([R[e] for e in comb(w, 3)], 2)):
            return w

    # Check cyclicity directly in the two isotropic coordinates.
    def direction(i, j):
        return (u[i][0] - u[j][0]) / (u[i][1] - u[j][1])

    for i, j, k, l in comb(range(8), 4):
        if not (direction(i, j) * direction(k, l) - direction(i, k) * direction(j, l)):
            return "cyclic"
    raise AssertionError((h, l, s, t, inv, sg))


def main():
    global pts, base2
    if not __debug__:
        raise RuntimeError("Keep assertions enabled")
    count = Counter()
    A = list(samples())[:8]
    assert [n for n, a in A] == list(r.ORDERS)
    cases = {}
    for n, a in A:
        g, d = r.el.base(n, *r.D[n][1:])
        if n == 2:
            base2 = g
            pts = points()
        roots = r.sections(n, g, d)
        assert tuple((r.el.F(i), r.el.F(j)) for i, j in a) in roots
        print("Section checked", n, flush=True)
    for n, a in A:
        for h, l in comb(range(5), 2):
            for s, t in r.permutations(range(5), 2):
                row = n, h, l, s, t
                if n == 2 and {h, l} == {s, t} == {3, 4}:
                    assert r.parse(r.forms["2034"]) == r.link.t + 1
                    cases[row] = "diameter"
                    continue
                d, inf, g = run(n, a, h, l, s, t)
                assert not inf
                if not d:
                    cases[row] = "empty"
                    continue
                assert n == 2
                if (h, l) == (3, 4):
                    # Exchange sides and restore increasing order on A.
                    swapped = (n, s, t, h, l) if s < t else (n, t, s, l, h)
                    assert cases[swapped] == "empty"
                    cases[row] = "exchange"
                    continue
                for inv in (0, 1):
                    z = a[2][0] * pow(a[2][1], -1, P) % P
                    if inv:
                        z = pow(z, -1, P)
                    if g(z):
                        continue
                    hit = extract(a, h, l, s, t, inv)
                    assert hit
                    for sg in [1, -1]:
                        why = chk(h, l, s, t, inv, sg)
                        count["good" if isinstance(why, tuple) else why] += 1
                    v = Mod([-z, 1], P)
                    while not g % v:
                        g = g // v
                assert g.degree() == 0
                cases[row] = "curve"
        print(
            "A",
            n,
            "B 2",
            Counter(k for row, k in cases.items() if row[0] == n),
            flush=True,
        )
    assert len(cases) == 1600
    print(Counter(cases.values()), count, flush=True)
    assert Counter(cases.values()) == {
        "empty": 1572,
        "curve": 22,
        "exchange": 4,
        "diameter": 2,
    }
    assert sum(count.values()) == 44


if __name__ == "__main__":
    main()
