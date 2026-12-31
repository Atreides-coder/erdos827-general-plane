"""Check the ten-point construction using Euclidean distances and determinants."""

from fractions import Fraction
from itertools import combinations


def polynomial(*coefficients):
    return tuple(map(Fraction, coefficients)) + (Fraction(0),) * (4 - len(coefficients))


def add(a, b):
    return tuple(x + y for x, y in zip(a, b))


def sub(a, b):
    return tuple(x - y for x, y in zip(a, b))


def mul(a, b):
    coefficients = [Fraction(0)] * 7
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            coefficients[i + j] += x * y
    for i in range(6, 3, -1):
        # The chosen real root e satisfies 106560 e^4 - 4700137 e^2 + 2960 = 0.
        weight = coefficients[i] / 106560
        coefficients[i - 2] += 4700137 * weight
        coefficients[i - 4] -= 2960 * weight
    return tuple(coefficients[:4])


def equation(t):
    return 106560 * t**4 - 4700137 * t**2 + 2960


def isolate_root():
    lo, hi = Fraction(6), Fraction(7)
    assert equation(lo) < 0 < equation(hi)
    for _ in range(64):
        mid = (lo + hi) / 2
        if equation(mid) < 0:
            lo = mid
        else:
            hi = mid
    return lo, hi


def certified_nonzero(coefficients, root):
    """Enclose the polynomial by rational interval arithmetic on the root interval."""
    lo = hi = Fraction(0)
    for a in reversed(coefficients):
        products = [x * y for x in (lo, hi) for y in root]
        lo, hi = min(products) + a, max(products) + a
    return hi < 0 or 0 < lo


def cross(u, v):
    return sub(mul(u[0], v[1]), mul(u[1], v[0]))


def offset(p, q):
    return sub(p[0], q[0]), sub(p[1], q[1])


def norm_squared(u):
    return add(mul(u[0], u[0]), mul(u[1], u[1]))


def triangle(p, q, r, root):
    pq, pr = offset(q, p), offset(r, p)
    twice_area = cross(pq, pr)
    assert certified_nonzero(twice_area, root)
    # The quotient is 4 R^2. Keeping numerator and denominator avoids field division.
    numerator = mul(mul(norm_squared(pq), norm_squared(pr)), norm_squared(offset(q, r)))
    return numerator, mul(twice_area, twice_area)


def circle_determinant(p, q, r, s):
    u, v, w = offset(q, p), offset(r, p), offset(s, p)
    return add(sub(mul(norm_squared(u), cross(v, w)),
                   mul(norm_squared(v), cross(u, w))), mul(norm_squared(w), cross(u, v)))


def same_radius(first, second):
    a, b = first
    c, d = second
    return mul(a, d) == mul(c, b)


def main():
    root = isolate_root()
    e = polynomial(0, 1)
    e_inverse = polynomial(0, Fraction(4700137, 2960), 0, -Fraction(106560, 2960))
    assert mul(e, e_inverse) == polynomial(1)
    positive = [(polynomial(t), polynomial(Fraction(1, t))) for t in (2, 3, 4, 5)]
    positive.append((e, e_inverse))
    points = positive + [(sub(polynomial(0), x), sub(polynomial(0), y)) for x, y in positive]
    indices = range(len(points))
    radii = {ijk: triangle(*(points[i] for i in ijk), root) for ijk in combinations(indices, 3)}
    for quad in combinations(indices, 4):
        assert certified_nonzero(circle_determinant(*(points[i] for i in quad)), root)
    count = 0
    for five in combinations(indices, 5):
        triples = [radii[t] for t in combinations(five, 3)]
        assert any(same_radius(a, b) for a, b in combinations(triples, 2)), five
        count += 1
    print(f"{len(radii)} noncollinear triples, 210 nonconcyclic quadruples, "
          f"{count} five-point subsets with a certified repeated radius.")


if __name__ == "__main__":
    main()
