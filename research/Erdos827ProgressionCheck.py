"""Verify the six-term geometric progression theorem in the research note.

Squared magnitudes are lambda*q**j, j=0,...,5, with q>1; z=lambda**2>0.
Assume no four different squared magnitudes have product one. All arithmetic
is in integer polynomial rings. Requires python-flint 0.9.0 and Python 3.
"""

from itertools import combinations

from flint import fmpz_mpoly_ctx, fmpz_poly


RING = fmpz_mpoly_ctx.get(("q", "z"))
Q, Z = RING.gens()
INDICES = tuple(range(6))


def radius_polynomial(triple):
    # Multiply 4R² by the same positive factor lambda³*q¹² for every triple.
    total = sum(triple)
    return (Q**(12 + total) * Z**3 + sum(Q**(12 + j) for j in triple) * Z**2
            + sum(Q**(12 - j) for j in triple) * Z + Q**(12 - total))


def canonical(factor):
    return str(factor if factor.leading_coefficient() > 0 else -factor)


def one_sign(coefficients):
    return all(c >= 0 for c in coefficients) or all(c <= 0 for c in coefficients)


def witness_factors(omitted, excluded):
    remaining = [i for i in INDICES if i != omitted]
    triangles = list(combinations(remaining, 3))
    factors = {}
    for a, b in combinations(triangles, 2):
        if len(set(a) & set(b)) != 1:
            continue
        difference = radius_polynomial(a) - radius_polynomial(b)
        assert difference
        for factor, _ in difference.factor()[1]:
            key = canonical(factor)
            if key in excluded or one_sign(factor.compose(Q + 1, Z, ctx=RING).coeffs()):
                continue
            factors[key] = factor
    return factors


def project(f, g):
    r = f.resultant(g, "z")
    assert r
    terms = r.to_dict()
    assert all(j == 0 for i, j in terms)
    coefficients = [0] * (max(i for i, j in terms) + 1)
    for (i, j), c in terms.items():
        coefficients[i] = c
    return fmpz_poly(coefficients)


def main():
    assert __debug__
    excluded = set()
    for four in combinations(INDICES, 4):
        forbidden = Z**2 * Q**sum(four) - 1
        excluded.update(canonical(f) for f, _ in forbidden.factor()[1])
    groups = [witness_factors(i, excluded) for i in INDICES]
    counts = [len(g) for g in groups]
    assert counts == [9, 12, 13, 13, 12, 9]

    # Each factor of group zero is a possible branch. In another group the
    # point must lie on at least one factor, so projected roots are united
    # inside that group and intersected with those from earlier groups.
    closed_at = [0] * 6
    for key, first in groups[0].items():
        possible = None
        for omitted, group in enumerate(groups[1:], 1):
            if key in group:
                continue
            surviving = {}
            for other in group.values():
                res = project(first, other)
                if possible is None:
                    for h, _ in res.factor()[1]:
                        if not one_sign(h(fmpz_poly([1, 1])).coeffs()):
                            surviving[str(h)] = h
                else:
                    for name, h in possible.items():
                        if name not in surviving and not res % h:
                            surviving[name] = h
            possible = surviving
            if not possible:
                closed_at[omitted] += 1
                break
        assert possible == {}
    assert closed_at == [0, 6, 2, 1, 0, 0]
    print("Admissible factors by omitted index:", counts)
    print("Branches ruled out by omitted index:", closed_at)


if __name__ == "__main__":
    main()
