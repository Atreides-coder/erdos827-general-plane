"""Certify a 12-point obstruction to five distinct-radius selections.

On P(t)=(t,1/t) take both signs for each of six distinct magnitudes.
The three parameters are defined by a contraction on a rational box.
All arithmetic in this certificate is over fractions, using only Python's
standard library. Run without -O so that the assertions are evaluated.
"""

from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations
from math import prod


# The actual squared magnitudes are sqrt(Z) times these Laurent monomials.
# Each monomial is a coefficient followed by the exponents of B and C.
BASE = ((F(1), 0, -1), (F(1), -1, 0), (F(1, 2), 0, 0),
        (F(2), 0, 0), (F(1), 1, 0), (F(1), 0, 1))
TRIANGLES = ((0, 2, 4), (0, 3, 5), (1, 2, 3), (1, 4, 5))
CENTER = tuple(map(F, ("12.960158582737", "24.293386269530", "0.544548562518")))
RADIUS = F(1, 10**7)
BOX = tuple((x - RADIUS, x + RADIUS) for x in CENTER)


def score(indices):
    """Return (sqrt(Z))^3 times 4R² as a polynomial in B,C,Z and inverses."""
    terms = defaultdict(F)
    values = [BASE[i] for i in indices]
    coefficient = prod(v[0] for v in values)
    i, j = (sum(v[column] for v in values) for column in (1, 2))
    terms[i, j, 3] += coefficient
    terms[-i, -j, 0] += 1 / coefficient
    for c, i, j in values:
        terms[i, j, 2] += c
        terms[-i, -j, 1] += 1 / c
    return terms


def derivative(polynomial, coordinate):
    result = {}
    for exponents, value in polynomial.items():
        power = exponents[coordinate]
        if power:
            reduced = list(exponents)
            reduced[coordinate] -= 1
            result[tuple(reduced)] = value * power
    return result


def scaled(coefficient, interval):
    a, b = (coefficient * x for x in interval)
    return min(a, b), max(a, b)


def summed(intervals):
    lo = hi = F(0)
    for a, b in intervals:
        lo += a
        hi += b
    return lo, hi


def evaluate(polynomial, box):
    """Enclose each monomial by endpoint powers of its positive variables."""
    terms = []
    for exponents, coefficient in polynomial.items():
        lo = hi = F(1)
        for (a, b), n in zip(box, exponents):
            assert 0 < a <= b
            u, v = a**n, b**n
            lo *= min(u, v)
            hi *= max(u, v)
        terms.append(scaled(coefficient, (lo, hi)))
    return summed(terms)


def inverse(matrix):
    n = len(matrix)
    rows = [list(row) + [F(i == j) for j in range(n)] for i, row in enumerate(matrix)]
    for k in range(n):
        pivot = next(i for i in range(k, n) if rows[i][k])
        rows[k], rows[pivot] = rows[pivot], rows[k]
        rows[k] = [v / rows[k][k] for v in rows[k]]
        for i in range(n):
            if i != k:
                multiple = rows[i][k]
                rows[i] = [a - multiple*b for a, b in zip(rows[i], rows[k])]
    return [row[n:] for row in rows]


def certify_zero():
    reference = score(TRIANGLES[0])
    equations = []
    for triple in TRIANGLES[1:]:
        alternative = score(triple)
        equations.append({p: reference[p] - alternative[p]
                          for p in reference.keys() | alternative.keys()})
    jacobian = [[derivative(f, j) for j in range(3)] for f in equations]
    singleton = tuple((u, u) for u in CENTER)
    center_jacobian = [[evaluate(df, singleton)[0] for df in row] for row in jacobian]
    weights = inverse(center_jacobian)
    center_values = [evaluate(f, singleton)[0] for f in equations]
    displacement = max(abs(sum(w*v for w, v in zip(row, center_values))) for row in weights)
    jacobian_box = [[evaluate(df, BOX) for df in row] for row in jacobian]

    # For H(x) = x - weights*f(x), bound the infinity norm of DH on the box.
    lipschitz = F(0)
    for i in range(3):
        row_bound = F(0)
        for j in range(3):
            low, high = summed(scaled(weights[i][k], jacobian_box[k][j]) for k in range(3))
            identity = F(i == j)
            row_bound += max(abs(identity - low), abs(identity - high))
        lipschitz = max(lipschitz, row_bound)
    assert displacement < RADIUS / 100
    assert lipschitz < F(1, 100)
    # H strictly maps the box into itself and is a contraction. Its fixed
    # point solves f=0 since weights is invertible.
    print("Displacement < radius/100; Lipschitz constant < 1/100.")


def certify_geometry():
    (b_lo, b_hi), (c_lo, _), (z_lo, _) = BOX
    assert 2 < b_lo <= b_hi < c_lo and z_lo > 0
    # A circle through four points on xy=1 has product of the four signed
    # parameters equal to 1. Rule it out even after squaring, for all
    # distinct choices of signed points, allowing each magnitude twice.
    points = list(range(12))
    for choice in combinations(points, 4):
        values = [BASE[j//2] for j in choice]
        terms = {(sum(v[1] for v in values), sum(v[2] for v in values), 2):
                 prod(v[0] for v in values)}
        lo, hi = evaluate(terms, BOX)
        assert hi < F(49, 50) or lo > F(51, 50)

    # A line meets xy=1 at most twice. Opposite signs at the same magnitude
    # are distinct points. The radius formula depends only on magnitudes.
    for choice in combinations(points, 5):
        magnitudes = [j//2 for j in choice]
        if len(set(magnitudes)) < 5:
            # The two copies give equal radii with any two of the other points.
            continue
        assert sum(set(t).issubset(magnitudes) for t in TRIANGLES) == 2
    print("495 nonconcyclic quadruples; 792 five-point sets with a repeated radius.")


if __name__ == "__main__":
    assert __debug__
    certify_zero()
    certify_geometry()
