"""Finite transverse limits at the Pasch old edge (r,Z)=(1,0)."""

from itertools import combinations, product

import sympy as sp


X, D = sp.symbols("x d")
ROOT = sp.sqrt(2)
FIELD = sp.QQ.algebraic_field(ROOT)
HEIGHTS = (sp.Integer(1), ROOT, 2*ROOT, sp.Integer(3))


def poly(expr, variable):
    return sp.Poly(expr, variable, domain=FIELD)


def factors(expr):
    polynomial = sp.Poly(expr, X, D, domain=FIELD)
    assert polynomial
    return {sp.Poly(f, X, D, domain=FIELD).monic().as_expr()
            for f, _ in polynomial.factor_list()[1]}


def all_roots(polynomial):
    assert polynomial
    roots = sp.roots(polynomial.as_expr(), polynomial.gens[0])
    assert sum(roots.values()) == polynomial.degree()
    return tuple(roots)


def collinear_windows():
    for signs in product((1, -1), repeat=4):
        distances = [D-2*a*e*X+a*a for a, e in zip(HEIGHTS, signs)]
        terms = [a*b for a, b in combinations(distances, 2)]
        yield set.union(*(factors(a-b) for a, b in combinations(terms, 2)))


def candidate_points(rows):
    points = set()
    for factor in sorted(rows[0], key=str):
        g = poly(0, X)
        for row in rows[1:]:
            if factor in row:
                continue
            elimination = poly(1, X)
            for other in row:
                resultant = poly(sp.resultant(factor, other, D), X)
                assert resultant
                elimination *= resultant.sqf_part()
            g = g.gcd(elimination)
            if g.degree() == 0:
                break
        for x in all_roots(g):
            h = poly(factor.subs(X, x), D)
            for row in rows:
                value = poly(1, D)
                for other in row:
                    value *= poly(other.subs(X, x), D)
                    if h:
                        value %= h
                h = h.gcd(value)
                if h.degree() == 0:
                    break
            for d in all_roots(h):
                points.add((sp.simplify(x), sp.simplify(d)))
    return points


def verify():
    rows = tuple(collinear_windows())
    assert len(rows) == 16 and all(len(row) == 13 for row in rows)
    points = candidate_points(rows)
    assert points == {(0, d) for d in (-1, -2, -5, -8, -9)}
    for x, d in sorted(points):
        assert not x and d
        for triple in combinations((1, 2, 8, 9), 3):
            if any(q+d == 0 for q in triple):
                continue
            old_top = sp.prod(triple)/sp.Rational(12, 5)**2
            if all(5*(1+d/q) != old_top for q in triple):
                print(f"d={d}: rejected by bounded anchor squares {triple} and one far anchor.",
                      flush=True)
                break
        else:
            raise AssertionError("The far-anchor windows did not exclude this limit.")
    print("No finite transverse X limit, or bounded X with y/Z unbounded.", flush=True)


if __name__ == "__main__":
    assert __debug__
    verify()
