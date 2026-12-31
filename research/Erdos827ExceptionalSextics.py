"""Exact singular-locus obstruction for the three nonstandard sextic components.

Coordinates are six times the Cartesian coordinates of P(t)=(t,1/t).
Requires python-flint and enabled assertions. The fifth point is unrestricted.
"""
from fractions import Fraction
from itertools import combinations, product

import Erdos827ExceptionalFifth as geometry
import Erdos827ExceptionalLineProjection as projection

SIDES = (((0, 1), (2, 3)), ((0, 2), (1, 3)), ((0, 3), (1, 2)))
SMOOTH_POINTS = ((-2, 17), (5, 3), (13, 2))
SHEARS = (0, 1, 7)


def line_intersection(side, other):
    def line(edge):
        (x, y), (u, v) = [geometry.FIXED[i] for i in edge]
        return y - v, u - x, x * v - u * y

    a, b, c = line(side)
    d, e, f = line(other)
    return Fraction(b * f - c * e, a * e - b * d), Fraction(c * d - a * f, a * e - b * d)


def affine_singular_projection(f, slope):
    u, v = projection.U, projection.V
    g = sum(int(c) * (u - slope * v) ** i * v ** j for (i, j), c in f.terms())
    derivatives = (g, g.derivative(0), g.derivative(1))
    resultants = [h.resultant(k, 1) for h, k in combinations(derivatives, 2)]
    assert all(resultants)
    common = resultants[0].gcd(resultants[1]).gcd(resultants[2])
    values = set()
    for h, _ in common.factor()[1]:
        terms = dict(h.terms())
        assert terms.keys() <= {(0, 0), (1, 0)} and terms.get((1, 0))
        values.add(Fraction(-int(terms.get((0, 0), 0)), int(terms[1, 0])))
    return values


def main():
    if not __debug__:
        raise RuntimeError("启用断言才能复核本证书")
    for (side, other), smooth in zip(SIDES, SMOOTH_POINTS):
        n, d = geometry.radius((*side, geometry.MOVING))
        h, e = geometry.radius((*other, geometry.MOVING))
        factors = geometry.factors(n * e - h * d)
        assert len(factors) == 1
        f, = factors.values()
        assert f.total_degree() == 6
        assert f(*smooth) == 0 and (f.derivative(0)(*smooth) or f.derivative(1)(*smooth))
        px, pu, pv = [affine_singular_projection(f, slope) for slope in SHEARS]
        candidates = {(x, u-x) for x, u in product(px, pu) if x + 7*(u-x) in pv}
        expected = set(geometry.FIXED[:4]) | {line_intersection(side, other)}
        assert candidates == expected
        for x, y in expected:
            for poly in (f, f.derivative(0), f.derivative(1)):
                assert sum(int(c) * Fraction(x) ** int(i) * Fraction(y) ** int(j)
                           for (i, j), c in poly.terms()) == 0
        print("两底边", side, other, "的平面奇点恰为四锚及底线交点", line_intersection(side, other))
    # A fifth point making all four new quartets bad would in particular
    # satisfy the three necessary conditions calculated in this certificate.
    projection.main()
    good, _ = geometry.check_fixed()
    assert (0, 1, 2, 4) in good  # the sole admissible candidate still has a good quartet


if __name__ == "__main__":
    main()
