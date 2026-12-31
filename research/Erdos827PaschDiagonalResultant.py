"""Nonzero Pasch-family eliminants for diagonal collisions and curve-only pairs.

The companion proof lifts the finite-field checks to the real Pasch family.
Requires SymPy and python-flint 0.9.0; use Python with assertions enabled.
"""

from itertools import combinations, product

import sympy
from flint import fq_default_ctx, fq_default_poly_ctx, nmod_poly

from Erdos827ExtensionCertificate import collisions


PRIME = 1103
SQUARED = (69, 572, 552, 882, 4, 816)
PARAMETERS = (276, 456, 161, 144, 2, 394)
LABELS = tuple(range(6))
QUARTETS = tuple(combinations(LABELS, 4))


def check_specialization():
    """Reduce the IVT sample from its actual characteristic-zero number field."""
    b, d, f = sympy.symbols("b d f")

    def q(n, m, u, v):
        return 16*(m+n*u)*(m+n*v)*(1+u*v)-495*n*m*u*v

    bd, df, bf = q(1, 2, b, d), q(1, 16, d, f), q(4, 1, b, f)
    f_sequence = sympy.subresultants(df, bf, f)
    d_sequence = sympy.subresultants(bd, f_sequence[-1], d)
    factors = sympy.factor_list(d_sequence[-1])[1]
    minimal = [factor for factor, _ in factors if sympy.degree(factor, b) > 1]
    assert len(minimal) == 1 and sympy.degree(minimal[0], b) == 12
    assert sympy.Poly(minimal[0], b).count_roots(sympy.Rational(5, 64), sympy.Rational(2, 25)) == 1
    assert all(
        sympy.Poly(factor, b).count_roots(sympy.Rational(5, 64), sympy.Rational(2, 25)) == 0
        for factor, _ in factors if sympy.degree(factor, b) == 1
    )
    _, beta, _, delta, _, phi = SQUARED
    assert int(minimal[0].subs(b, beta)) % PRIME == 0

    def check_linear(poly, var, known, solution):
        line = sympy.Poly(poly.subs(known), var)
        assert line.degree() == 1 and int(line.LC()) % PRIME != 0
        assert int(line.eval(solution)) % PRIME == 0

    check_linear(d_sequence[-2], d, {b: beta}, delta)
    check_linear(f_sequence[-2], f, {b: beta, d: delta}, phi)
    assert SQUARED[0] == pow(16, -1, PRIME) and SQUARED[2] == pow(2, -1, PRIME)
    assert tuple(t*t % PRIME for t in PARAMETERS) == SQUARED
    assert len({s*t % PRIME for t in PARAMETERS for s in (1, -1)}) == 12


def sub(a, b):
    return a[0]-b[0], a[1]-b[1]


def dot(a, b):
    return a[0]*b[0]+a[1]*b[1]


def det(a, b):
    return a[0]*b[1]-a[1]*b[0]


def cmul(a, b):
    return a[0]*b[0]-a[1]*b[1], a[0]*b[1]+a[1]*b[0]


def point(t):
    return t % PRIME, pow(t, -1, PRIME)


def size(a):
    return dot(a, a) % PRIME


def score(labels):
    a, b, c = (SQUARED[i] for i in labels)
    return (1+a*b)*(1+a*c)*(1+b*c)*pow(a*b*c, -1, PRIME) % PRIME


def coedge_norm(a, b, c, w, norm, t):
    chord_product = cmul(sub(a, b), sub(a, c))
    e = t*det(chord_product, cmul(w, w)) + norm*det(chord_product, cmul(b, c))
    o = -det(chord_product, cmul(w, (b[0]+c[0], b[1]+c[1])))
    return e*e-t*norm*o*o


def circle_norm(a, b, radius_score, w, norm, t):
    aa, bb = t+size(a), t+size(b)
    u, v = dot(a, w), dot(b, w)
    chord = sub(b, a)
    length = size(chord)
    d, c = det(chord, w), det(a, b) % PRIME
    e = length*(norm*aa*bb+4*t*u*v)-radius_score*(t*d*d+norm*c*c)
    o = -2*(length*(aa*v+bb*u)+radius_score*c*d)
    return e*e-t*norm*o*o


def standard_product(four, w, norm, t):
    result = nmod_poly([1], PRIME)
    for labels in combinations(four, 3):
        for signs in product((1, -1), repeat=3):
            a, b, c = (point(s*PARAMETERS[i]) for i, s in zip(labels, signs))
            for apex, other1, other2 in ((a, b, c), (b, a, c), (c, a, b)):
                result *= coedge_norm(apex, other1, other2, w, norm, t)
    for i, j in combinations(four, 2):
        remainder = tuple(k for k in four if k not in (i, j))
        for s, t_sign in product((1, -1), repeat=2):
            a, b = point(s*PARAMETERS[i]), point(t_sign*PARAMETERS[j])
            for k in (i, j):
                result *= circle_norm(a, b, score((k, *remainder)), w, norm, t)
    return result


def check_diagonal_resultants():
    t = nmod_poly([0, 1], PRIME)
    count = 0
    for i, j in combinations(LABELS, 2):
        first = (0, 1, 2, 3) if (i, j) == (3, 5) else tuple(k for k in LABELS if k not in (i, j))
        weight = 2 if (i, j) in ((1, 5), (2, 5)) else 1
        for sign in (1, -1):
            a, b = point(PARAMETERS[i]), point(sign*PARAMETERS[j])
            w = tuple((size(a)-t)*b[k]-(size(b)-t)*a[k] for k in range(2))
            norm = dot(w, w)
            values = [standard_product(four, w, norm, t) for four in QUARTETS]
            f = values[QUARTETS.index(first)]
            g = sum((pow(weight, k, PRIME)*value for k, value in enumerate(values)),
                    nmod_poly([], PRIME))
            assert f.degree() == g.degree() == 960
            assert f.resultant(g) != 0, (i, j, sign)
            count += 1
    assert count == 30
    print("30 nonzero degree-960 resultant reductions for diagonal-collision branches.")


def check_curve_pair_ranks():
    field = fq_default_ctx(PRIME, 2, "w", fq_type="FQ_NMOD")
    ring = fq_default_poly_ctx(field)

    def p(quartet):
        value = ring(1)
        for coeff in collisions(quartet):
            value *= ring(list(coeff))
        return value

    twice_weight = {(0, 1, 2, 3), (0, 1, 2, 5), (0, 1, 3, 5)}
    for core in QUARTETS:
        old = tuple(field(SQUARED[i]) for i in core)
        expected = [field(SQUARED[i]) for i in LABELS if i not in core]
        base = p(old)
        roots = [r for r, mult in base.roots() if mult == 1]
        assert base.degree() == len(roots) == 30
        weight = 2 if core in twice_weight else 1
        found = []
        for u in roots:
            values = [p((*triple, u)) for triple in combinations(old, 3)]
            merged = sum((weight**k*value for k, value in enumerate(values)), ring(0))
            for v in roots:
                if u != v and merged(v) == 0:
                    found.append((u, v))
        assert len(found) == 2 and tuple(expected) in found and tuple(reversed(expected)) in found
    print("For all 15 cores, the 870-point curve-pair algebra has exactly 2 zero eigenvalues.")


if __name__ == "__main__":
    assert __debug__
    check_specialization()
    check_diagonal_resultants()
    check_curve_pair_ranks()
