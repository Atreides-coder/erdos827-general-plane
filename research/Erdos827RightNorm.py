"""Characteristic-zero pseudo-remainders and iterated resultants for two forced right triangles."""

from collections import defaultdict
import Erdos827FinalField as m
import Erdos827TriangleLink as l
from flint import fmpz_mpoly_ctx, fmpz_poly as Z
from Erdos827RightSections import ev
import Erdos827RightSections as sections
from itertools import combinations as ch
from functools import reduce

P = dict(enumerate(l.data()))
U = m.T
R = fmpz_mpoly_ctx.get(("X", "Y", "u"))
X, Y, u = R.gens()


def raw(n):
    return (sections.base / f"ff{n}").read_text().splitlines()


def pts(n, sign):
    r = raw(n)
    f = ev(r[0], u=sign * u, x3=X)
    assert f.degrees()[2] <= 4 and f.degrees()[0] == 5
    m.D = 5
    m.f = [Z([int(f[i, 0, k]) for k in range(5)]) for i in range(6)]
    A = [m.L([m.zero, m.one, m.zero, m.zero, m.zero])]
    for j, s in enumerate(r[1:]):

        def val(a):
            return ev(s, u=sign * m.L(U), x3=A[0], **{"x%d" % (2 - j): m.L(a)})

        A.append(-val(0) / (val(1) - val(0)))
    A = A[::-1]
    for j, row in enumerate(r[1:]):
        import re

        assert re.findall("x[012]", row) == ["x" + str(2 - j)]
        assert re.match(r"^(?:\([0-9u+*^\-]+\)\*)?x" + str(2 - j) + r"[+-]", row)

        def lin(v):
            return ev(row, u=sign * U, x3=U, **{"x%d" % (2 - j): Z([v])})

        assert clear(lin(1) - lin(0)).degree() == 0
    assert clear(m.f[-1]).degree() == 0

    def z(i, j):
        a, e = P[n][2][l.pair(i, j)]
        return reduce(
            lambda a, b: a * b, (x**k for x, k in zip(A, e) if k), m.L((-1) ** a)
        )

    i, j, k = [0, 3, 4] if n == 2 else [0, 1, 4]
    if sign < 0:
        j, k = k, j
    zero = m.L(0)
    one = m.L(1)
    H = z(i, j)
    pts = [(zero, zero), (one, one)]
    for t in [k] + sorted(set(range(5)) - {i, j, k}):
        a = z(i, t) / H
        b = z(j, t) / H
        v = (1 - b) / (a - b)
        pts.append((v * a, v))
    assert not (pts[2][0] - m.L(1 - U) / m.L(1 + U))
    for point in pts:
        for v in point:
            assert clear(v.d).degree() == 0
    # All ten direction identities, cross-multiplied without inverting any variable.
    order = [i, j, k] + sorted(set(range(5)) - {i, j, k})
    for a, b in ch(range(5), 2):
        e, V = P[n][2][l.pair(order[a], order[b])]
        h, W = P[n][2][l.pair(i, j)]
        left, right = pts[a][0] - pts[b][0], (pts[a][1] - pts[b][1]) * (-1) ** (e + h)
        for v, r1, r2 in zip(A, V, W):
            if r1 > r2:
                right = right * v ** (r1 - r2)
            if r1 < r2:
                left = left * v ** (r2 - r1)
        assert not left - right
    return f, pts


def poly(f):
    return R.from_dict({(0, 0, j): int(c) for j, c in enumerate(f) if c})


def num(a, x):
    return sum(poly(z) * x**j for j, z in enumerate(a.a))


def combi(n, K):
    f, A = pts(n, 1)
    g, B = pts(7, K)
    g = g.compose(Y, Y, u)
    den = poly(
        reduce(lambda a, b: a * (b // a.gcd(b)), (v.d for P in A + B for v in P))
    )

    def V(B, x):
        return [tuple(num(v, x) * (den // poly(v.d)) for v in pt) for pt in B]

    a, b = V(A, X), V(B, Y)
    assert a[:3] == b[:3]
    return f, g, a + b[3:]


def compare(Z):
    orig = m.r.X
    try:
        m.r.X = Z
        for i in range(3):
            yield [m.r.coll(a, b) for a, b in ch(ch([i, 3, 4, 5, 6], 3), 2)]
    finally:
        m.r.X = orig


def rem(c, f, g):
    for j, q in enumerate([f, g]):
        lead = sum(
            [int(v) * u**k for (a, b, k), v in q.to_dict().items() if (a, b)[j] == 5],
            R.constant(0),
        )
        while c and c.degrees()[j] >= 5:
            d = int(c.degrees()[j])
            h = R.from_dict(
                {
                    (a - (5 if j == 0 else 0), b - (5 if j == 1 else 0), k): v
                    for (a, b, k), v in c.to_dict().items()
                    if (a, b)[j] == d
                }
            )
            c = c * lead - h * q
    return c


def un(q):
    assert max(q.degrees()[:2]) == 0
    return Z([int(q[0, 0, i]) for i in range(1 + int(q.degrees()[2]))])


def clear(g):
    assert g
    for a in (
        U,
        U - 1,
        U + 1,
        U - 3,
        U + 3,
        3 * U + 1,
        3 * U - 1,
        U**2 + 1,
        2 * U**2 - 1,
        U**2 - 2,
    ):
        while not g % a:
            g = g // a
    return g // g.content()


def primitive(h):
    t = defaultdict(dict)
    for (a, b, k), v in h.to_dict().items():
        t[a, b][k] = v
    poly = {
        key: Z([int(d.get(j, 0)) for j in range(max(d) + 1)]) for key, d in t.items()
    }
    p = reduce(Z.gcd, poly.values())
    return R.from_dict(
        {(a, b, k): v for (a, b), q in poly.items() for k, v in enumerate(q // p) if v}
    ), p


def norm(c, f, g):
    # Retain both scalar contents. Multiplicities are irrelevant for zero sets.
    c, p = primitive(rem(c, f, g))
    b, q = primitive(c.resultant(g, 1))
    h = b.resultant(f, 0)
    return un(h) * p * q


def same():
    f, g, A = combi(7, 1)
    E = H(A, (3, 4, 5, 6))
    # Check the identity over Q(u) by two pseudo-remainders.
    assert not rem(E, f, g)


def compute(n):
    from math import prod

    f, g, A = combi(n, 1 if n == 2 else -1)
    rows = []
    for row in compare(A):
        hs = [norm(c, f, g) for c in row]
        assert len(hs) == 45 and all(hs)
        rows.append([clear(h) for h in hs])
        print("norm row", n, len(rows), flush=True)
    S = set()
    for d in rows[0]:
        for row in rows[1:]:
            d = d.gcd(prod(d.gcd(b) for b in row))
        for f, e in d.factor()[1]:
            k = tuple(map(int, f))
            if k == k[::-1]:
                S.add(k)
    assert len(S) == (8 if n == 2 else 12)
    return sorted(S, key=lambda k: (len(k), k))


def H(Z, I):
    if len(I) == 2:
        return Z[I[0]][0] - Z[I[1]][0]
    i, j, k, l = I

    def dif(a, b):
        return Z[a][0] - Z[b][0], Z[a][1] - Z[b][1]

    a, b = dif(i, j)
    c, d = dif(k, l)
    e, f = dif(i, k)
    g, h = dif(j, l)
    return a * c * f * h - b * d * e * g
