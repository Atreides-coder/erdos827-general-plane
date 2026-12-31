"""Check all four coordinate projections of the 395 binary witness systems.

Run with Python 3.11+, python-flint 0.9.0, and assertions enabled.
The symbolic substitutions use integer Laurent coefficients. The finite-field
rank checks certify nonzero minors over the rational function field only when
combined with those substitutions and the interpolation argument in the note.
"""

from collections import Counter
from functools import cache
from itertools import combinations, product
from math import prod

from flint import nmod_mat, nmod_mpoly_ctx

from Erdos827BinaryWindowCertificate import TRIANGLES, order_templates


PRIME = 10007
SAMPLE = (2, 5, 11)
FIXED = (0, 1, 2)
FREE = (3, 4, 5)
RING = nmod_mpoly_ctx.get(("d", "e", "f"), PRIME)
ZERO, INFINITY = "0", "infinity"
# A finite nonzero coordinate is (sign, Laurent exponents in a,b,c).
COORDINATES = (
    ZERO, INFINITY, (-1, (-1, 0, 0)), (-1, (0, -1, 0)), (-1, (0, 0, -1)),
    (1, (0, 0, 1)), (1, (-1, -1, -1)),
)
POINTS = tuple(product(COORDINATES, repeat=3))
MONOMIALS = {powers: i for i, powers in enumerate(product(range(5), repeat=3))}


def relabel(template, fixed):
    permutation = fixed + tuple(i for i in range(6) if i not in fixed)
    inverse = {old: new for new, old in enumerate(permutation)}
    triangles = [tuple(sorted(inverse[i] for i in t)) for t in TRIANGLES]
    return tuple(sorted(tuple(sorted((triangles[i], triangles[j]))) for i, j in template))


@cache
def cleared_equation(pair):
    """Multiply by the free variables in the union and homogenize each to degree 2."""
    support = set(pair[0]) | set(pair[1])
    assert len(support) == 5
    degrees = tuple(2 * int(i in support) for i in FREE)
    terms = Counter()
    for triangle, sign in zip(pair, (1, -1)):
        for labels in (*((i,) for i in triangle), triangle):
            for exponent in (-1, 1):
                fixed_powers = tuple(exponent * int(i in labels) for i in FIXED)
                free_powers = tuple(degree // 2 + exponent * int(i in labels)
                                    for degree, i in zip(degrees, FREE))
                terms[fixed_powers, free_powers] += sign
    return degrees, tuple((fixed, free, term) for (fixed, free), term in terms.items() if term)


def vanishes_identically(degrees, terms, point):
    coefficients = Counter()
    for fixed, free, coefficient in terms:
        powers = list(fixed)
        for coordinate, exponent, degree in zip(point, free, degrees):
            if coordinate == ZERO:
                if exponent:
                    break
            elif coordinate == INFINITY:
                if exponent != degree:
                    break
            else:
                sign, monomial = coordinate
                coefficient *= sign ** exponent
                powers = [p + exponent * q for p, q in zip(powers, monomial)]
        else:
            coefficients[tuple(powers)] += coefficient
    return not any(coefficients.values())


@cache
def symbolic_zeros(pair):
    degrees, terms = cleared_equation(pair)
    return frozenset(point for point in POINTS if vanishes_identically(degrees, terms, point))


@cache
def sample_equation(pair):
    degrees, terms = cleared_equation(pair)
    coefficients = Counter()
    for fixed, free, coefficient in terms:
        value = prod(pow(coordinate, exponent, PRIME)
                     for coordinate, exponent in zip(SAMPLE, fixed))
        coefficients[free] += coefficient * value
    return degrees, {free: value % PRIME for free, value in coefficients.items() if value % PRIME}


def multiplication_corank(system):
    rows = []
    for pair in system:
        degrees, coefficients = sample_equation(pair)
        for shift in product(*(range(5 - degree) for degree in degrees)):
            row = [0] * len(MONOMIALS)
            for powers, value in coefficients.items():
                monomial = tuple(i + j for i, j in zip(powers, shift))
                row[MONOMIALS[monomial]] = value
            rows.append(row)
    assert len(rows) == 216
    return len(MONOMIALS) - nmod_mat(rows, PRIME).rank()


def padded_resultant(left, right, axis, right_degree):
    """Use fixed homogeneous degrees, even if right loses its leading coefficient."""
    assert left.degrees()[axis] == 2 and not right.is_zero()
    missing = right_degree - right.degrees()[axis]
    assert missing >= 0
    result = left.resultant(right, axis)
    if missing:
        leading = RING.from_dict({
            powers[:axis] + (0,) + powers[axis + 1:]: value
            for powers, value in left.to_dict().items() if powers[axis] == 2
        })
        result *= leading ** missing
    return result


def eliminant_degree(system):
    two_variable = {}
    for pair in system:
        degrees, coefficients = sample_equation(pair)
        if 0 in degrees:
            two_variable[degrees] = RING.from_dict(coefficients)
    assert len(two_variable) == 3
    a_de = two_variable[2, 2, 0]
    b_df = two_variable[2, 0, 2]
    c_ef = two_variable[0, 2, 2]
    inner = padded_resultant(b_df, c_ef, 2, 2)
    eliminant = padded_resultant(a_de, inner, 1, 4)
    coefficients = eliminant.to_dict()
    assert coefficients and all(e == f == 0 for _, e, f in coefficients)
    assert sum(value * pow(17, d, PRIME) for (d, _, _), value in coefficients.items()) % PRIME
    degree = eliminant.degrees()[0]
    assert degree <= 16
    return degree


def main():
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    templates = order_templates()
    fixed_triples = tuple(combinations(range(4), 3))
    ranks = Counter()
    eliminants = Counter()
    finite_positive = Counter()
    for template, fixed in product(templates, fixed_triples):
        system = relabel(template, fixed)
        points = frozenset.intersection(*(symbolic_zeros(pair) for pair in system))
        for point in points:
            if all(coord not in (ZERO, INFINITY) and coord[0] == 1 for coord in point):
                assert len(set(point)) < 3 or COORDINATES[5] in point
                finite_positive[point] += 1
        assert all(len({point[axis] for point in points}) <= 3 for axis in range(3))
        corank = multiplication_corank(system)
        assert corank == len(points), (template, fixed, corank, points)
        ranks[corank] += 1
        eliminants[eliminant_degree(system)] += 1
    assert sum(ranks.values()) == 1580
    assert ranks == {0: 213, 2: 441, 4: 799, 5: 2, 6: 53, 8: 72}
    assert eliminants == {12: 125, 13: 71, 14: 730, 15: 439, 16: 215}
    assert finite_positive == {tuple(COORDINATES[i] for i in (5, 6, 6)): 2}
    print(f"1239 sorted templates, {len(templates)} orbits, {sum(ranks.values())} projections.")
    print("Specialized eliminant degrees:", dict(sorted(eliminants.items())))
    print("Coranks, equal to exact inadmissible common-point counts:", dict(sorted(ranks.items())))


if __name__ == "__main__":
    main()
