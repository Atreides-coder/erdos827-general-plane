"""A one-parameter 13-point family with exactly 16 maximal triangles.

This is a proof by the real implicit function theorem. Fractions verify
all base conditions, nonsingularity and strict first-order inequalities.
The parameter is any sufficiently small positive epsilon. The family
has no bad four-set, and it does have good five-sets.

Use Python 3.10+ with assertions enabled. No numerical root solver is used.
"""

from fractions import Fraction as F
from itertools import combinations
from math import isqrt


LABELS = tuple(range(-6, 7))
VARY = LABELS[:8]  # both Cartesian coordinates on each
OMIT = ((-6, 2, 4), (-5, 2, 3))
NEGATIVE = (-2, -1, 3)


def initial(t):
    denominator = 1009 + 7*t + 3*t**3
    return (F(123*t + 29*t**3 + 3, denominator),
            F(17*t + 11*t**3 + 56, denominator))


P = {i: initial(i) for i in LABELS}


def area(i, j, k):
    a, b = P[i]
    c, d = P[j]
    e, f = P[k]
    return (c-a)*(f-b) - (d-b)*(e-a)


def length_squared(i, j):
    return sum((x-y)**2 for x, y in zip(P[i], P[j]))


def product(t):
    a, b, c = t
    return length_squared(a, b)*length_squared(b, c)*length_squared(c, a)


def circle_determinant(four):
    return sum((-1)**i * sum(u*u for u in P[x]) *
               area(*(a for a in four if a != x)) for i, x in enumerate(four))


def row(t):
    """Differential of the signed doubled area at epsilon zero."""
    a, b, c = t

    def gradient(i, j):
        return P[i][1] - P[j][1], P[j][0] - P[i][0]

    g = {a: gradient(b, c), b: gradient(c, a), c: gradient(a, b)}
    return [y for i in VARY for y in g.get(i, (F(0), F(0)))]


def solve(matrix, rhs):
    """Exact elimination on the transposed square Jacobian."""
    n = len(matrix)
    assert len(rhs) == n and all(len(r) == n for r in matrix)
    augmented = [list(r) + [v] for r, v in zip(matrix, rhs)]
    for i in range(n):
        pivot = next(j for j in range(i, n) if augmented[j][i])
        augmented[i], augmented[pivot] = augmented[pivot], augmented[i]
        scale = augmented[i][i]
        augmented[i] = [x / scale for x in augmented[i]]
        for j in range(n):
            if j != i:
                scale = augmented[j][i]
                augmented[j] = [x - scale*y for x, y in zip(augmented[j], augmented[i])]
    solution = [r[-1] for r in augmented]
    assert [sum(a*b for a, b in zip(r, solution)) for r in matrix] == rhs
    return solution


def sqrt_interval(value):
    scale = 10**12
    lower = isqrt((value.numerator * scale**2) // value.denominator)
    a, b = F(lower, scale), F(lower+1, scale)
    assert a**2 <= value < b**2
    return a, b


def derivative_bounds(t, selected):
    # Signed curvature k_u = 2 area_u / sqrt(product_u) vanishes on these
    # triples at epsilon=0. The chosen equations are k_u = sign_u epsilon.
    # Write d area_t as a combination of d area_u for u selected.
    transpose = list(zip(*(row(u) for u in selected)))
    weights = solve(transpose, row(t))
    lo = hi = F(0)
    for u, w in zip(selected, weights):
        if u == NEGATIVE:
            w = -w
        a, b = sqrt_interval(product(u) / product(t))
        lo += min(w*a, w*b)
        hi += max(w*a, w*b)
    return lo, hi


def main():
    assert len(set(P.values())) == 13
    triples = list(combinations(LABELS, 3))
    quads = list(combinations(LABELS, 4))
    collinear = [t for t in triples if not area(*t)]
    selected = [t for t in collinear if t not in OMIT]
    assert len(collinear) == 18 and collinear == [t for t in triples if sum(t) == 0]
    assert len(selected) == 16 and NEGATIVE in selected
    assert len(quads) == 715 and all(circle_determinant(q) for q in quads)
    finite = {product(t) / (4 * area(*t)**2) for t in triples if t not in collinear}
    assert len(finite) == 268
    print("Base: 18 collinear triples, 268 different finite radii, 715 nonzero circle determinants")
    for t, lower in zip(OMIT, (1079, 1516)):
        lo, hi = derivative_bounds(t, selected)
        assert F(lower, 1000) < lo < hi < F(lower+1, 1000)
        print(f"Signed curvature derivative on {t} lies in ({lower}/1000, {lower+1}/1000)")
    print("The 16 by 16 area Jacobian is invertible")
    # For all sufficiently small positive epsilon the omitted triples
    # have nonzero distinct curvatures greater than epsilon; all 268 finite
    # radii remain distinct and bounded. The 16 chosen triples have radius
    # exactly 1/epsilon. Continuity preserves every circle determinant.
    colors = {t: 'maximal' if t in selected else t for t in triples}
    assert all(len({colors[t] for t in combinations(q, 3)}) == 4 for q in quads)
    degree = [sum(i in t for t in selected) for i in LABELS]
    assert sum(v*(v-4) for v in degree) == 2
    counts = [len({colors[t] for t in combinations(five, 3)})
              for five in combinations(LABELS, 5)]
    assert len(counts) == 1287 and counts.count(10) == 1214 and counts.count(9) == 73
    print("Maximal-layer degrees:", degree)
    print("All 715 four-sets good; of 1287 five-sets, 1214 good and 73 bad")


if __name__ == '__main__':
    main()
