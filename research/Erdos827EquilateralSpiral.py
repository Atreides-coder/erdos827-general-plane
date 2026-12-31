"""Every nine general-position points Ω ∪ qΩ ∪ q²Ω contain a rainbow five.

Here Ω = {1, ω, ω²} in the complex plane, ω² + ω + 1 = 0, and q is any
complex number. Equal ratios of successive rotations and dilations are the
only shape restriction. Translation, rotation, reflection, and uniform scale
preserve the assertion. The centre need not be one of the points.

This is an exact elimination proof over the integers. Requires python-flint
0.9.0. All projections and final line fibres are checked in characteristic 0.
"""
from functools import cache
from itertools import combinations

from flint import fmpz_mpoly_ctx, fmpz_poly

RING = fmpz_mpoly_ctx.get(("a", "b"))
A, B = RING.gens()
ONE, ZERO = RING.constant(1), RING.constant(0)

# One-based labels 1,2,3 are Ω, then qΩ, then q²Ω, in rotational order.
WINDOWS = (
    (1, 4, 5, 6, 7),
    (1, 2, 3, 4, 7),
    (1, 2, 4, 5, 7),
    (1, 2, 4, 6, 8),
    (1, 4, 5, 8, 9),
    (1, 4, 6, 8, 9),
)
PROJECTION_ROOTS = (-17, -16, -1, 0, 1, 16, 17)


def multiply(z, w):
    x, y = z
    u, v = w
    return x*u - y*v, x*v + y*u - y*v


def rotate(z):
    x, y = z
    return -y, x-y


def subtract(z, w):
    return z[0]-w[0], z[1]-w[1]


def norm(z):
    x, y = z
    return x*x - x*y + y*y


def det(z, w):
    return z[0]*w[1] - z[1]*w[0]


def make_points():
    points = {}
    z = (ONE, ZERO)
    for orbit in range(3):
        for position, w in enumerate((z, rotate(z), rotate(rotate(z)))):
            points[1+3*orbit+position] = w
        z = multiply(z, (A, B))
    return points


POINTS = make_points()


@cache
def distance(i, j):
    return norm(subtract(POINTS[i], POINTS[j]))


@cache
def area(i, j, k):
    return det(subtract(POINTS[i], POINTS[k]), subtract(POINTS[j], POINTS[k]))


def circle(i, j, k, l):
    return (distance(i,l)*area(j,k,l) - distance(j,l)*area(i,k,l)
            + distance(k,l)*area(i,j,l))


def irreducible_factors(p):
    assert p
    for factor, _ in p.factor()[1]:
        content = factor.content()
        if factor.leading_coefficient() < 0:
            content = -content
        factor = factor // content
        yield str(factor), factor


def excluded_factors():
    # Every one of these irreducible factors divides a polynomial that general
    # position requires to be nonzero. This uses only the nine displayed points.
    excluded = set()
    for n, condition in ((2,distance),(3,area),(4,circle)):
        for subset in combinations(POINTS,n):
            for name, _ in irreducible_factors(condition(*subset)):
                excluded.add(name)
    return excluded


@cache
def squared_radius(triple):
    # The physical doubled area is sqrt(3)/2 times our determinant. Hence
    # the returned quotient is three times the squared circumradius.
    i, j, k = triple
    numerator = distance(i,j)*distance(i,k)*distance(j,k)
    denominator = area(i,j,k)**2
    common = numerator.gcd(denominator)
    return numerator // common, denominator // common


def alternatives(window, excluded):
    result = {}
    for left, right in combinations(combinations(window,3),2):
        n, d = squared_radius(left)
        m, e = squared_radius(right)
        for name, factor in irreducible_factors(n*e - m*d):
            if name not in excluded:
                result[name] = factor
    return result


def univariate(p, variable):
    if not p:
        return fmpz_poly()
    terms = p.to_dict()
    assert all(index[1-variable] == 0 for index in terms)
    coeffs = [0] * (1 + max(index[variable] for index in terms))
    for index, value in terms.items():
        coeffs[index[variable]] = value
    return fmpz_poly(coeffs)


def project(groups, polys):
    # Write a = u + 17 b. A common zero of two distinct alternatives forces
    # their resultant in b to vanish at u; this implication needs no assumption
    # about roots at infinity. Distinct irreducible factors have nonzero
    # resultant because their coefficients of the top power of b are constants.
    moved = {name:p.compose(A+17*B,B) for name,p in polys.items()}
    assert all(p.degrees()[1] == p.total_degree() for p in moved.values())
    assert groups[0].keys().isdisjoint(groups[1])
    line = fmpz_poly([0,1])
    allowed = fmpz_poly([1])
    for h in PROJECTION_ROOTS:
        allowed *= line-h
    possible = set()
    for name in groups[0]:
        candidates = None
        for group in groups[1:]:
            if name in group:
                continue
            surviving = {}
            for other in group:
                res = univariate(moved[name].resultant(moved[other],1),0)
                assert res
                if candidates is None:
                    for h, _ in res.factor()[1]:
                        surviving[str(h)] = h
                else:
                    for key,h in candidates.items():
                        if key not in surviving and not res % h:
                            surviving[key] = h
            candidates = surviving
        assert candidates is not None
        for h in candidates.values():
            assert not allowed % h
            possible.add(str(h))
    assert possible == {str(line-h) for h in PROJECTION_ROOTS}
    print("Possible a - 17 b:", PROJECTION_ROOTS)


def check_fibres(groups, polys):
    # On a fixed rational line each window requires one alternative to vanish.
    # The gcd of the window products must vanish at b.
    actual = set()
    for h in PROJECTION_ROOTS:
        restricted = {name:univariate(p.compose(h+17*B,B),1) for name,p in polys.items()}
        common = fmpz_poly()
        for group in groups:
            necessary = fmpz_poly([1])
            for name in group:
                necessary *= restricted[name]
            common = common.gcd(necessary)
        assert common
        for p, _ in common.factor()[1]:
            assert p.degree() == 1 and p[1] == 1
            b = -int(p[0])
            actual.add((h+17*b,b))
    expected = {(0,0),(1,0),(-1,0),(0,1),(0,-1),(1,1),(-1,-1)}
    assert actual == expected
    print("Possible coefficients (a,b):", sorted(actual))
    # q = 0, or q is one of ±1, ±ω, ±ω². For every nonzero candidate
    # q² belongs to Ω, so Ω and q²Ω coincide. None yields nine distinct points.


def main():
    if not __debug__:
        raise RuntimeError("Use Python without -O to retain certificate assertions")
    excluded = excluded_factors()
    groups = [alternatives(w,excluded) for w in WINDOWS]
    polys = {name:p for group in groups for name,p in group.items()}
    print("General-position factors:", len(excluded))
    print("Alternative counts in the six windows:", [len(g) for g in groups])
    project(groups,polys)
    check_fibres(groups,polys)
    print("Every admissible nine-point spiral contains a rainbow five.")


if __name__ == "__main__":
    main()
