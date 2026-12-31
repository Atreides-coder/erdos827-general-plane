"""Check a necessary condition for extending the eight points P(±2), ..., P(±5).

Here P(t) = (t, 1/t). Suppose a ninth real point is in general position with
these eight. If every five-point subset containing it has a repeated triangle
circumradius, then the ninth point is on xy = 1. Only eight signed quadruples
of original points are needed: the ones with an even number of minus signs.

Coordinates X = 60x and Y = 60y keep all polynomial coefficients integral.
The proof computes necessary conditions on U = XY by exact resultants over
the integers. It checks the coordinate axes separately.

Dependency: python-flint 0.9.0. Run with Python 3 (without the -O flag).
"""

from collections import Counter
from itertools import combinations, product
from math import prod

from flint import fmpz_mpoly_ctx, fmpz_poly


RING = fmpz_mpoly_ctx.get(("X", "Y"))
X, Y = RING.gens()
SCALE = 60
MAGNITUDES = (2, 3, 4, 5)


def difference(p, q):
    return p[0] - q[0], p[1] - q[1]


def det(a, b):
    return a[0] * b[1] - a[1] * b[0]


def norm_squared(a):
    return a[0] ** 2 + a[1] ** 2


def four_radius_squared(p, q, r):
    """Return numerator and denominator of 4R² for a noncollinear triangle."""
    a, b = difference(p, q), difference(p, r)
    return norm_squared(a) * norm_squared(b) * norm_squared(difference(q, r)), det(a, b) ** 2


def primitive(f):
    """Canonical primitive part so that equality up to rational scale is exact."""
    divisor = f.content() if f.leading_coefficient() > 0 else -f.content()
    return f // divisor


def admissible_factors(signs):
    """Every admissible repeated radius forces at least one returned factor to vanish."""
    old = [(RING.constant(SCALE * k * s), RING.constant(SCALE // k * s))
           for k, s in zip(MAGNITUDES, signs)]
    new = (X, Y)

    # These polynomials cannot vanish at a real point in general position.
    excluded = [norm_squared(difference(p, new)) for p in old]
    for p, q in combinations(old, 2):
        excluded.append(det(difference(p, new), difference(q, new)))
    for p, q, r in combinations(old, 3):
        a, b, c = (difference(p, new), difference(q, new), difference(r, new))
        excluded.append(norm_squared(a) * det(b, c) - norm_squared(b) * det(a, c)
                        + norm_squared(c) * det(a, b))
    excluded_keys = {str(primitive(f)) for f in excluded}

    triangles = [four_radius_squared(*triple) for triple in combinations([*old, new], 3)]
    factors = {}
    for (n1, d1), (n2, d2) in combinations(triangles, 2):
        equality = n1 * d2 - n2 * d1
        assert equality, "An identically equal pair would make this quadruple unusable"
        for factor, _ in equality.factor()[1]:
            factor = primitive(factor)
            name = str(factor)
            if name not in excluded_keys:
                factors[name] = factor
    return factors


def univariate(f, axis):
    """Reinterpret a polynomial depending only on one coordinate in Z[T]."""
    entries = f.to_dict()
    if not entries:
        return fmpz_poly()
    coefficients = [0] * (1 + max(int(k[axis]) for k in entries))
    for k, value in entries.items():
        assert k[1 - axis] == 0
        coefficients[int(k[axis])] = value
    return fmpz_poly(coefficients)


def check_axis(groups, axis):
    """A product encodes the alternatives within a quadruple; the gcd treats all quadruples."""
    common = fmpz_poly()
    coordinate = ("X", "Y")[axis]
    for group in groups:
        necessary = fmpz_poly([1])
        for f in group.values():
            necessary *= univariate(f.subs({coordinate: 0}), 1 - axis)
        common = common.gcd(necessary)
    assert common.degree() == 0
    print(f"On {coordinate} = 0 the univariate gcd has degree 0.")


def substitute_product_coordinate(f):
    """Put Y = U/X and strip a power of invertible X. The second formal variable is now U."""
    terms = f.to_dict()
    lowest = min(int(i - j) for i, j in terms)
    return RING.from_dict({(int(i - j) - lowest, int(j)): a for (i, j), a in terms.items()})


def check_projection(first, remaining, transformed):
    """Intersect necessary projected roots for one factor of the positive quadruple."""
    f = transformed[first]
    assert f.degrees()[0] > 0
    candidates = None
    for alternatives in remaining:
        if first in alternatives:
            # Choosing this very same factor meets the quadruple's condition.
            continue
        surviving = {}
        for other in alternatives:
            resultant = univariate(f.resultant(transformed[other], "X"), 1)
            assert resultant, "A common component would require a separate branch"
            if candidates is None:
                for h, _ in resultant.factor()[1]:
                    surviving[str(h)] = h
            else:
                for name, h in candidates.items():
                    if name not in surviving and not (resultant % h):
                        surviving[name] = h
        candidates = surviving
    assert candidates is not None
    # The minimal polynomial of any surviving U must divide U(U - 3600).
    allowed = fmpz_poly([0, -(SCALE ** 2), 1])
    assert all(not (allowed % h) for h in candidates.values())
    return set(candidates)


def main():
    assert __debug__
    positive, negative = (1,) * 4, (-1,) * 4
    signs = [positive, negative] + [s for s in product((1, -1), repeat=4)
                                   if prod(s) == 1 and s not in (positive, negative)]
    groups = [admissible_factors(s) for s in signs]
    counts = Counter({2: 24, 4: 12, 6: 3})
    assert len(groups) == 8
    for group in groups:
        assert Counter(int(f.total_degree()) for f in group.values()) == counts
    print("Each of 8 sign quadruples yields 24 quadratic, 12 quartic, and 3 sextic factors.")

    for axis in (0, 1):
        check_axis(groups, axis)
    all_factors = {key: f for group in groups for key, f in group.items()}
    transformed = {key: substitute_product_coordinate(f) for key, f in all_factors.items()}
    projected = set()
    for first in groups[0]:
        projected.update(check_projection(first, groups[1:], transformed))

    u = fmpz_poly([0, 1])
    assert projected == {str(u), str(u - SCALE ** 2)}
    print("All 39 branches project to roots of U(U - 3600), where U = XY.")
    print("The axis checks exclude U = 0. In original coordinates every extension satisfies xy = 1.")


if __name__ == "__main__":
    main()
