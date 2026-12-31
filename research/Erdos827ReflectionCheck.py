"""Check a dimension bound for three reflected pairs on P(t) = (t, 1/t).

Before a common dilation, the six squared magnitudes are
(1/C, 1/B, 1/A, A, B, C), where 1 < A < B < C.
Erdos827-三对反射的降维.md proves why it suffices to check three witnesses.
For each one, the integer resultants have no common nonconstant divisor
across any choice of the indicated omitted-point conditions.

Dependency: python-flint 0.9.0. Run with Python 3 without the -O flag.
"""

from flint import fmpz_mpoly_ctx


RING = fmpz_mpoly_ctx.get(("A", "B", "C", "Z"))
A, B, C, Z = RING.gens()

# Multiply the original shape by ABC. The free squared dilation Z absorbs it.
SHAPE = (A*B, A*C, B*C, A**2*B*C, A*B**2*C, A*B*C**2)


def remove_monomial(poly):
    """All four variables are nonzero at an admissible real solution."""
    terms = poly.to_dict()
    powers = tuple(map(min, zip(*terms)))
    return RING.from_dict({
        tuple(a - b for a, b in zip(exponents, powers)): coefficient
        for exponents, coefficient in terms.items()
    })


def collision(apex, left, right):
    """Clear denominators from the difference of two triangle scores."""
    p, q = left[0] * left[1], right[0] * right[1]
    s, t = sum(left), sum(right)
    poly = (q - p + apex * (s*q - t*p) * Z
            + apex * p * q * (s - t) * Z**2
            + apex**2 * p * q * (p - q) * Z**3)
    assert poly
    return remove_monomial(poly)


def all_witnesses(five):
    """Pair off the four non-apex points in each of the three possible ways."""
    for i, apex in enumerate(five):
        a, b, c, d = five[:i] + five[i+1:]
        yield collision(apex, (a, d), (b, c))
        yield collision(apex, (a, c), (b, d))
        yield collision(apex, (a, b), (c, d))


def projected_conditions(anchor, omission, nonzero_factors):
    """Return the alternative necessary equations for this omitted point."""
    five = SHAPE[:omission] + SHAPE[omission+1:]
    alternatives = []
    for witness in all_witnesses(five):
        result = anchor.resultant(witness, "Z")
        assert result and result.degrees()[3] == 0
        result = remove_monomial(result)
        for factor in nonzero_factors:
            while not result % factor:
                result = result // factor
        if not result.is_constant():
            alternatives.append(result)
    return alternatives


def check(apex_index, unequal_products, expected_counts):
    # apex_index and omission are zero-based internally.
    four = SHAPE[:apex_index] + SHAPE[apex_index+1:5]
    a, b, c, d = four
    anchor = collision(SHAPE[apex_index], (a, d), (b, c))
    # Order, positivity, and the necessary strict outer-product inequality
    # show that none of these factors vanishes on this branch.
    excluded = (A-1, B-1, C-1, A-B, A-C, B-C,
                A*B-1, A*C-1, B*C-1, unequal_products)

    common = None
    counts = []
    for omission in (0, 4, 1)[:len(expected_counts)]:
        alternatives = projected_conditions(anchor, omission, excluded)
        if common is None:
            common = alternatives
        else:
            divisors = {}
            for previous in common:
                for current in alternatives:
                    divisor = previous.gcd(current)
                    if not divisor.is_constant():
                        divisors[str(divisor)] = divisor
            common = list(divisors.values())
        counts.append(len(common))

    assert counts == expected_counts and common == []
    print(f"apex {apex_index+1}, nonconstant gcd counts: {counts}")


if __name__ == "__main__":
    check(2, A*C - B**2, [14, 1, 0])
    check(3, C - A*B**2, [14, 1, 0])
    check(4, C - A**2*B, [14, 0])
