"""Dimension certificate for the 197 remaining systems with a ternary class.

Requires python-flint 0.9.0 and SymPy. Run with assertions enabled.
The accompanying proof lifts the ranks using rational boundary points and
handles finite positive fibers independently of the modular computation.
"""

from collections import Counter
from itertools import combinations, permutations, product
from math import isqrt, prod

import sympy
from flint import nmod_mat, nmod_mpoly_ctx

from Erdos827ComplementaryRadiusClasses import BASE, PRIME, monomials


LABELS = tuple(range(6))
TRIPLES = tuple(combinations(LABELS, 3))
FIRST = ((0, 1, 5), (0, 2, 4), (1, 2, 3))
FIXED = frozenset(range(3))
DEGREE = 6


def classes(edges):
    components = []
    for a, b in edges:
        joined = {a, b}
        separate = []
        for component in components:
            if joined & component:
                joined |= component
            else:
                separate.append(component)
        components = [*separate, joined]
    return tuple(sorted(tuple(sorted(c)) for c in components))


def relabel(system, permutation):
    return tuple(sorted(
        tuple(sorted(tuple(sorted(permutation[i] for i in triangle)) for triangle in component))
        for component in system
    ))


def systems():
    choices = [
        [(a, b) for a, b in combinations(TRIPLES, 2) if set(a) | set(b) == set(LABELS)-{i}]
        for i in range(3)
    ]
    assert list(map(len, choices)) == [15, 15, 15]
    marked_permutations = [p+tuple(i+3 for i in p) for p in permutations(range(3))]
    marked = set()
    complementary = set()
    for edges in product(*choices):
        system = classes([*combinations(FIRST, 2), *edges])
        if any(len(c) > 3 or any(len(set(a) & set(b)) > 1 for a, b in combinations(c, 2))
               for c in system):
            continue
        representative = min(relabel(system, p) for p in marked_permutations)
        if any(len(c) == 3 and {i for i, n in Counter(i for t in c for i in t).items() if n == 1}
               == FIXED for c in system):
            complementary.add(representative)
        else:
            marked.add(representative)
    assert Counter(len(s) for s in complementary) == {2: 3, 3: 24}
    assert Counter(len(s) for s in marked) == {4: 169, 3: 53}
    unmarked = set()
    for system in marked:
        if len(system) == 4:
            unmarked.add(system)
        else:
            placements = [relabel(system, p) for p in permutations(LABELS)]
            unmarked.add(min(s for s in placements if FIRST in s))
    assert Counter(len(s) for s in unmarked) == {4: 169, 3: 28}
    return sorted(unmarked)


def comparisons(system):
    return tuple((component[0], t) for component in system if component != FIRST
                 for t in component[1:])


def comparison_degree(a, b):
    return max(2, len(set(a)-FIXED), len(set(b)-FIXED))


def modular_equations():
    ring = nmod_mpoly_ctx.get(("y0", "y1", "y2", "R", "H"), PRIME)
    y0, y1, y2, radius, h = ring.gens()
    values = (y0, y1, y2)
    inverses = []
    equations = []
    for i, value in enumerate(values):
        b, c = (BASE[j] for j in range(3) if j != i)
        bc = b*c
        offset = b + pow(b, -1, PRIME) + c + pow(c, -1, PRIME)
        linear = pow(1+bc, -1, PRIME)*(radius-offset*h)
        inverses.append(bc*(linear-value))
        equations.append(value**2-linear*value+pow(bc, -1, PRIME)*h*h)

    scores = {}
    for triangle in TRIPLES:
        fixed_product = prod(BASE[i] for i in triangle if i in FIXED)
        variable = [i-3 for i in triangle if i not in FIXED]
        constant = sum(BASE[i] + pow(BASE[i], -1, PRIME) for i in triangle if i in FIXED)
        singles = constant*h + sum(values[j] + inverses[j] for j in variable)
        triple_product = fixed_product*prod(values[j] for j in variable)
        reciprocal = pow(fixed_product, -1, PRIME)*prod(inverses[j] for j in variable)
        scores[triangle] = singles*h*h+(triple_product+reciprocal)*h**(3-len(variable))
    return equations, scores, h


def boundary_equalities():
    """Return the exact equality tests at the 24 rational projective points."""
    fixed = sympy.symbols("a b c", positive=True)
    p = [prod(fixed[j] for j in range(3) if j != i) for i in range(3)]
    rogue = 1/prod(fixed)
    low = [tuple(-1/fixed[j] for j in range(3) if j != i) for i in range(3)]
    sets = []
    for branch in product((0, 1), repeat=3):
        for values in (
            tuple(low[i][branch[i]] for i in range(3)),
            tuple(fixed[i] if branch[i] else rogue for i in range(3)),
        ):
            all_values = fixed+values
            scores = {}
            for t in TRIPLES:
                a, b, c = (all_values[i] for i in t)
                scores[t] = sympy.expand(a+b+c+1/a+1/b+1/c+a*b*c+1/(a*b*c))
            sets.append({(a, b) for a, b in combinations(TRIPLES, 2) if scores[a] == scores[b]})

        def leading(t, degree):
            variable = [i-3 for i in t if i not in FIXED]
            if len(variable) != degree:
                return sympy.S.Zero
            a = prod((fixed[i] for i in t if i in FIXED), start=sympy.S.One)
            return sympy.cancel(
                a*prod(branch[i]/(1+p[i]) for i in variable)
                + 1/a*prod((1-branch[i])*p[i]/(1+p[i]) for i in variable)
            )

        scores = {(t, d): leading(t, d) for t in TRIPLES for d in (2, 3)}
        sets.append({(a, b) for a, b in combinations(TRIPLES, 2)
                     if scores[a, comparison_degree(a, b)] == scores[b, comparison_degree(a, b)]})
    assert len(sets) == 24
    return sets


def rank_at_sample(chosen, equations, scores, h):
    rows = []
    columns = {term: i for i, term in enumerate(monomials(DEGREE))}
    polynomials = [(f, 2) for f in equations]
    for a, b in chosen:
        degree = comparison_degree(a, b)
        polynomial = scores[a]-scores[b]
        if degree == 2:
            polynomial = polynomial // h
        polynomials.append((polynomial, degree))
    for polynomial, degree in polynomials:
        terms = polynomial.to_dict()
        for monomial in monomials(DEGREE-degree):
            row = [0]*len(columns)
            for exponents, coefficient in terms.items():
                indices = tuple(a+b for a, b in zip(exponents, monomial))
                row[columns[indices]] = coefficient
            rows.append(row)
    return len(columns)-nmod_mat(rows, PRIME).rank()


def check_exceptional_fiber_locus():
    a, b, c = sympy.symbols("a b c")
    low = 2*a*a*(b*c)**2-2*b*c-a*(b+c)*((b*c)**2-1)
    high = 2*b*b*(a*c)**2-2*a*c+b*(a+c)*((a*c)**2-1)
    assert sympy.gcd(low, high) == 1


def main():
    assert __debug__
    assert all(PRIME % k for k in range(2, isqrt(PRIME)+1))
    catalog = systems()
    check_exceptional_fiber_locus()
    boundary = boundary_equalities()
    equations, scores, h = modular_equations()
    histogram = Counter()
    for system in catalog:
        chosen = comparisons(system)
        assert len(chosen) == 3
        boundary_count = sum(all(pair in point for pair in chosen) for point in boundary)
        corank = rank_at_sample(chosen, equations, scores, h)
        assert boundary_count == corank, (system, boundary_count, corank)
        histogram[len(system), corank] += 1
    assert histogram == {
        (4, 0): 93, (4, 1): 8, (4, 2): 62, (4, 3): 3, (4, 4): 3,
        (3, 0): 7, (3, 1): 2, (3, 2): 13, (3, 4): 6,
    }
    print("169 and 28 label orbits, all covered by degree-six rank certificates.")
    print("Modular coranks equal the numbers of symbolic boundary points.")
    print("The two critical-radius difference polynomials are coprime.")


if __name__ == "__main__":
    main()
