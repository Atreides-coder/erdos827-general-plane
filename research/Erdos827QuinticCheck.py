"""Check type 3 and 6 contacts directly, without computing resultants.
Reuses the projections, rational coordinates and QuarticCheck area formulas.
"""

from collections import Counter
from itertools import combinations

import Erdos827QuarticCheck as local
import Erdos827QuinticField as m
import Erdos827QuinticLink as ql


def other_sheets(u, F):
    def ev(p):
        den = m.mod(p.d)(u)
        assert den
        return m.Mod([int(m.mod(z)(u) / den) for z in p.a], m.P) % F

    return [(ev(p), ev(q)) for p, q in m.pts]


def compare(Z, H):
    def data(tri):
        (a, b), (c, d), (x, y) = [Z[i] for i in tri]
        return (a - c) * (b - d) * (a - x) * (b - y) * (c - x) * (d - y) % H, (
            (a - c) * (b - y) - (a - x) * (b - d)
        ) ** 2 % H

    def delta(i, j):
        return Z[i][0] - Z[j][0], Z[i][1] - Z[j][1]

    for A, B in combinations(combinations(range(5), 3), 2):
        if len(set(A) & set(B)) == 1:
            a, b = data(A)
            c, d = data(B)
            yield (a * d - b * c) % H
        else:
            i, j = sorted(set(A) & set(B))
            k, l = sorted(set(A) ^ set(B))
            p, q = delta(i, k)
            a, b = delta(i, l)
            r, s = delta(j, k)
            c, d = delta(j, l)
            yield (p * a * s * d - q * b * r * c) % H


def central_lift(u, t):
    # Hensel lift to order two on the distinguished simple sheet.
    U = local.poly(u) + local.eps
    V = local.poly(t)
    f = [m.mod(p)(U) % local.cut for p in m.f]
    for _ in range(2):
        a = sum(c * V**i for i, c in enumerate(f)) % local.cut
        d = sum(i * c * V ** (i - 1) for i, c in enumerate(f) if i) % local.cut
        V = (V - a * local.inv(d)) % local.cut
    assert not sum(c * V**i for i, c in enumerate(f)) % local.cut

    def val(x):
        return (
            sum(m.mod(p)(U) * V**i for i, p in enumerate(x.a))
            * local.inv(m.mod(x.d)(U))
            % local.cut
        )

    return [(val(x), val(y)) for x, y in m.pts]


def audit(n):
    # Spot checks only. Test the fixed-factor bounds with a direct
    # characteristic-zero bivariate resultant, outside the norm code.
    ql.prepare(n, ql.MM)
    labels = (2, 4, 0, 1) if n == 3 else (3, 4, 0, 1)
    marks = [(0, 3), (0, 5), (3, 5), (3, 4)]
    checked = 0
    for c in m.co(*labels):
        bounds = ql.jetbound(c)
        for mark in marks:
            g, d = bounds[mark]
            row = [m.Z([]) for _ in range(5)]
            for key, vec in c.items():
                # Choose a deterministic integral linear functional on the remainder.
                scalar = sum(
                    z * (pow(19, a + 8 * b + 64 * c + 512 * d, 10009) - 5000)
                    for (a, b, c, d), z in m.q.canon(mark, key)
                )
                for j, p in enumerate(vec):
                    row[j] += p * scalar
            if not any(row):
                continue
            R = m.F0.context()
            f = R.from_dict(
                {(i, j): v for i, l in enumerate(row) for j, v in enumerate(l) if v}
            )
            res = m.F0.resultant(f, 0)
            assert all(i == 0 for i, j in res.to_dict())
            y = m.Z([int(res[0, k]) for k in range(int(res.degrees()[1]) + 1)])
            y *= m.f[5] ** (4 - int(f.degrees()[0]))
            assert y.degree() <= d + g.degree() and not m.mod(y) % g
            assert y == m.norm(row)
            checked += 1
    print(n, "direct rational resultant checks", checked, flush=True)


def verify(n, h, l, reverse=False):
    a = dict(list(m.q.samples())[:8])[n]
    t, u, F = ql.pr(n, a)
    H = F // m.Mod([-t, 1], m.P)
    i, j, k = sorted(set(range(5)) - {h, l})
    if (n, h, l) == (6, 1, 3):
        j, k = k, j
    x, y = j, k
    S, T = h, l
    if reverse:
        S, T = l, h
        x, y = i, j
    left = [tuple(map(local.poly, m.q.norm(a, h, l, v))) for v in (h, x, y)]
    # The distinguished branch via direct modular Newton iteration.
    B = central_lift(u, t)

    def right(B, inverse, modulus):
        return [
            tuple(
                (B[v][z] - B[S][z]) * inverse(B[T][z] - B[S][z]) % modulus
                for z in (0, 1)
            )
            for v in (i, j)
        ]

    Z = left + right(B, local.inv, local.cut)
    counts = Counter(next((k for k in range(3) if f[k]), 3) for f in local.compare(Z))
    if reverse:
        assert counts in ({0: 42, 1: 3}, {0: 43, 1: 2}), counts
    else:
        assert counts in ({0: 17, 1: 19, 2: 9}, {0: 19, 1: 17, 2: 9}), counts

    # Work in the product algebra of the remaining four roots.
    def inv(x):
        g, v, _ = x.xgcd(H)
        assert g == 1
        return v

    Z = left + right(other_sheets(u, H), inv, H)
    values = list(compare(Z, H))
    assert len(values) == 45 and all(v.gcd(H) == 1 for v in values)
    return tuple(counts[i] for i in range(3))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O")
    for n in (3, 6):
        g, _ = m.r.el.base(n, *m.r.D[n][1:])
        m.setup(n, g)
        audit(n)
        count = Counter(verify(n, h, l) for h, l in combinations(range(5), 2))
        for h, l in [(3, 1), (4, 2)] if n == 3 else [(4, 2)]:
            count[verify(n, h, l, True)] += 1
        print(n, count)
    print("23 windows on 115 sheets, 5175 direct comparisons passed")
