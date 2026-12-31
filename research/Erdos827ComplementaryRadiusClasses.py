"""Modular rank certificate for complementary three-triangle radius classes.

The proof note lifts the ranks by homogeneous coefficient matrices and treats
the positive fibers separately. Requires python-flint 0.9.0 and assertions.
"""

from itertools import combinations_with_replacement
from math import isqrt

from flint import nmod_mat, nmod_mpoly_ctx


PRIME = 10007
BASE = (2, 3, 7)


def monomials(degree):
    for indices in combinations_with_replacement(range(5), degree):
        yield tuple(indices.count(i) for i in range(5))


def homogeneous_equations(permutation):
    ring = nmod_mpoly_ctx.get(("y0", "y1", "y2", "R", "H"), PRIME)
    y0, y1, y2, radius, homogenizer = ring.gens()
    values = (y0, y1, y2)
    inverse_values = []
    equations = []
    for i, value in enumerate(values):
        b, c = (BASE[j] for j in range(3) if j != i)
        bc = b*c
        offset = b + pow(b, -1, PRIME) + c + pow(c, -1, PRIME)
        linear = pow(1+bc, -1, PRIME)*(radius-offset*homogenizer)
        inverse_values.append(bc*(linear-value))
        equations.append(value**2-linear*value+pow(bc, -1, PRIME)*homogenizer**2)

    scores = []
    for a, omitted in zip(BASE, permutation):
        j, k = (i for i in range(3) if i != omitted)
        inv_a = pow(a, -1, PRIME)
        scores.append(
            (a+inv_a)*homogenizer**2
            + (values[j]+values[k]+inverse_values[j]+inverse_values[k])*homogenizer
            + a*values[j]*values[k]+inv_a*inverse_values[j]*inverse_values[k]
        )
    return [*equations, scores[0]-scores[1], scores[0]-scores[2]]


def coefficient_matrix(equations, degree):
    columns = {term: index for index, term in enumerate(monomials(degree))}
    rows = []
    for equation in equations:
        terms = equation.to_dict()
        for multiplier in monomials(degree-2):
            row = [0]*len(columns)
            for term, coefficient in terms.items():
                exponents = tuple(a+b for a, b in zip(term, multiplier))
                row[columns[exponents]] = coefficient
            rows.append(row)
    return nmod_mat(rows, PRIME)


def main():
    assert __debug__
    assert all(PRIME % k for k in range(2, isqrt(PRIME)+1))
    cases = (
        ("transposition", (1, 0, 2), 6, (350, 210, 210)),
        ("three-cycle", (1, 2, 0), 5, (175, 126, 124)),
    )
    for name, permutation, degree, expected in cases:
        matrix = coefficient_matrix(homogeneous_equations(permutation), degree)
        result = matrix.nrows(), matrix.ncols(), matrix.rank()
        assert result == expected
        print(f"{name}: degree {degree}, {result[0]} by {result[1]}, rank {result[2]}.")


if __name__ == "__main__":
    main()
