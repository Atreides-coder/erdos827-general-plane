"""Independent local check of type 7 residual roots.
Use raw point coordinates and F(t,T)=0 mod epsilon^3, without resultants.
The shape equation and rational reconstruction are shared with QuarticLink.
"""

from collections import Counter
from itertools import combinations

import Erdos827QuarticLink as m

P = m.P


def poly(x):
    return m.Mod([int(x) % P], P)


eps = m.Mod([0, 1], P)
cut = eps**3


def inv(z):
    assert z[0]
    a = poly(pow(int(z[0]), -1, P))
    return a * (1 + (1 - a * z) + (1 - a * z) ** 2) % cut


def lift(u, t):
    U = poly(u) + eps
    V = poly(t)
    coeff = [m.mod(p)(U) % cut for p in m.f]
    for j in range(2):
        v = sum(c * V**i for i, c in enumerate(coeff)) % cut
        d = sum(i * c * V ** (i - 1) for i, c in enumerate(coeff) if i) % cut
        V = (V - v * inv(d)) % cut
    assert not sum(c * V**i for i, c in enumerate(coeff)) % cut

    def evaluate(x):
        return (
            sum(m.mod(p)(U) * V**i for i, p in enumerate(x.a))
            * inv(m.mod(x.d)(U))
            % cut
        )

    return [(evaluate(p), evaluate(q)) for p, q in coords]


def compare(Z):
    # Recompute the shared-edge direction relation or use the two areas.
    def delta(i, j):
        return Z[i][0] - Z[j][0], Z[i][1] - Z[j][1]

    def data(tri):
        i, j, k = tri
        p, q = delta(i, j)
        r, s = delta(i, k)
        a, b = delta(j, k)
        return p * q * r * s * a * b, (p * s - q * r) ** 2

    for A, B in combinations(combinations(range(5), 3), 2):
        if len(set(A) & set(B)) == 1:
            a, b = data(A)
            c, d = data(B)
            yield (a * d - b * c) % cut
        else:
            i, j = sorted(set(A) & set(B))
            k, l = sorted(set(A) ^ set(B))
            p, q = delta(i, k)
            a, b = delta(i, l)
            r, s = delta(j, k)
            c, d = delta(j, l)
            yield (p * a * s * d - q * b * r * c) % cut


def verify(u, h, l, x, y, i, j):
    A = list(m.q.samples())[5][1]
    F = m.Mod([int(m.mod(p)(u)) for p in m.f], P)
    roots = F.roots()
    assert len(roots) == 4
    for root, _ in roots:
        B = lift(u, int(root))

        def normalized(B, i):
            return tuple(
                (B[i][z] - B[h][z]) * inv(B[l][z] - B[h][z]) % cut for z in range(2)
            )

        Z = (
            [(poly(0), poly(0))]
            + [tuple(map(poly, m.q.norm(A, h, l, v))) for v in (x, y)]
            + [normalized(B, v) for v in (i, j)]
        )
        counts = Counter(next((k for k in range(3) if f[k]), 3) for f in compare(Z))
        if u == 9093 and int(root) == 8022:
            assert counts in ({0: 17, 1: 19, 2: 9}, {0: 19, 1: 17, 2: 9})
            print(h, l, sorted(counts.items()))
        else:
            assert counts == {0: 45}, (u, h, l, root, counts)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O")
    g, _ = m.r.el.base(7, *m.r.D[7][1:])
    coords = m.points(g)
    for h, l in combinations(range(5), 2):
        i, j, k = sorted(set(range(5)) - {h, l})
        if (h, l) == (0, 2):
            j, k = k, j
        verify(9093, h, l, j, k, i, j)
    verify(448, 4, 2, 0, 1, 0, 3)
    print("44 sheets, 1980 direct comparisons passed")
