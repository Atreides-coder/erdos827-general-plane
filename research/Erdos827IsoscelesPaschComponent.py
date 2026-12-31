"""Check the real isosceles Pasch component and its 240 joint windows.

Run with SymPy, python-flint 0.9.0, and assertions enabled. The interval
check constructs a smooth real patch. The coefficient check reduces the
number field of its actual central point. At that residue all 192 seed
curves have unit gcd for the 240 homogenized window products.
"""

from fractions import Fraction
from itertools import combinations, combinations_with_replacement, product
from math import prod
from unittest.mock import patch

import sympy as sp
from flint import arb, ctx, fmpq, fq_default_ctx, fq_default_poly_ctx

import Erdos827PaschFamilyProjection as projection
from Erdos827PaschFamilyProjection import det, dot, sub
from Erdos827TwelvePointCheck import inverse


PRIME = 1129
ROOT = 916  # residue of the positive real sqrt(209)
SQUARED = (316, 900, 1, 378, 4, 187)
PARAMETERS = (155, 1099, 1, 1038, 2, 656)
OLD_CORE = (0, 1, 2, 4)
CORE = (1, 2, 3, 5)
CENTER = tuple(map(Fraction, ("0.155636518087244", "0.938377238721862",
                              "3.727507188286145")))
WIDTH = Fraction(1, 10**6)
PARAMETER_WIDTH = Fraction(1, 10**10)


def real(value):
    value = Fraction(value)
    return arb(fmpq(value.numerator, value.denominator))


def ball(mid, radius):
    return real(mid) + arb(0, real(radius))


def scores(a, b, c):
    return a + b + c + 1/a + 1/b + 1/c + a*b*c + 1/(a*b*c)


def derivative(a, b, z):
    return (1 + a*b) * (1 - 1/(a*b*z*z))


def jacobian(a, c, e, b, d, f):
    return (
        (0, derivative(a, f, d), derivative(a, d, f)),
        (derivative(c, d, b), derivative(b, c, d), 0),
        (derivative(e, f, b), 0, derivative(b, e, f)),
    )


def real_patch_check():
    with ctx.workprec(128):
        u = ball(1, PARAMETER_WIDTH)
        v = ball(2, PARAMETER_WIDTH)
        leg_product = u*v
        l = (u + v)*(1 - 1/(leg_product**2))
        signed_apex = (l - (l*l + 16/leg_product).sqrt())/4
        a, c, e = signed_apex**2, u*u, v*v
        center = tuple(map(real, CENTER))
        box = tuple(ball(x, WIDTH) for x in CENTER)
        b, d, f = center
        mid = Fraction("0.116316479271808")
        weights = [[real(x) for x in row]
                   for row in inverse(jacobian(mid, 1, 4, *CENTER))]

        matrix = jacobian(a, c, e, *box)
        for i in range(3):
            row_bound = sum(abs(int(i == j) - sum(weights[i][k]*matrix[k][j]
                                                for k in range(3))) for j in range(3))
            assert row_bound < real("0.001")
        reference = scores(a, c, e)
        residual = (scores(a, d, f)-reference, scores(b, c, d)-reference,
                    scores(b, e, f)-reference)
        assert all(abs(dot(row, residual)) < real(WIDTH)/2 for row in weights)

        b, d, f = box
        values = (a, b, c, d, e, f)
        assert signed_apex < 0 and all(x > 0 for x in values)
        assert a < b < d < c < f < e
        for indices in combinations_with_replacement(range(6), 4):
            if max(indices.count(i) for i in indices) <= 2:
                assert not (prod(values[i] for i in indices)-1).contains(0)

    print("Certified a smooth two-parameter real patch and all old general-position conditions.")


def reduce_value(value):
    return sum(int(coef.numerator) * pow(int(coef.denominator), -1, PRIME)
               * pow(ROOT, len(value) - i - 1, PRIME)
               for i, coef in enumerate(value)) % PRIME


def evaluate_mod(poly, values):
    return sum(reduce_value(coef.to_list()) * prod(pow(value, degree, PRIME)
               for value, degree in zip(values, exponents))
               for exponents, coef in poly.rep.terms()) % PRIME


def number_field_check():
    b, d, f = sp.symbols("b d f")
    root = sp.sqrt(209)
    field = sp.QQ.algebraic_field(root)
    signed_apex = (9-root)/16
    a = signed_apex**2
    reference = 5*(1+a)*(1+4*a)/(4*a)

    def relation(x, y, z, variables):
        return sp.Poly((1+x*y)*(1+x*z)*(1+y*z)-reference*x*y*z,
                       *variables, domain=field)

    fs = relation(a, d, f, (f, d, b)).subresultants(relation(4, b, f, (f, d, b)))
    ds = relation(1, b, d, (d, b)).subresultants(
        sp.Poly(fs[-1].as_expr(), d, b, domain=field))
    factors = sp.Poly(ds[-1].as_expr(), b, domain=field).factor_list()[1]
    assert [(p.degree(), m) for p, m in factors] == [(1, 1), (1, 3), (12, 1)]
    linear = [p.monic().as_expr() for p, _ in factors if p.degree() == 1]
    # The roots of the two linear factors are the two conjugates of a.
    conjugate_a = ((9+root)/16)**2
    assert sp.expand(linear[0]*linear[1] - (b-a)*(b-conjugate_a)) == 0
    with ctx.workprec(128):
        for sign in (-1, 1):
            linear_root = ((9 + sign*arb(209).sqrt())/16)**2
            assert not ball(CENTER[0], WIDTH).overlaps(linear_root)

    assert (ROOT*ROOT-209) % PRIME == 0
    assert (16*PARAMETERS[0]-9+ROOT) % PRIME == 0
    assert tuple(t*t % PRIME for t in PARAMETERS) == SQUARED
    assert len(set(SQUARED)) == 6
    _, beta, _, delta, _, phi = SQUARED
    assert evaluate_mod(factors[-1][0].monic(), (beta,)) == 0
    for equation, variable, values in ((ds[-2], d, (delta, beta)),
                                       (fs[-2], f, (phi, delta, beta))):
        assert equation.degree(variable) == 1
        assert evaluate_mod(equation, values) == 0
        assert evaluate_mod(equation, (1, *values[1:])) != evaluate_mod(
            equation, (0, *values[1:]))
    print("Certified the central point's number-field reduction modulo 1129.")


def radius_terms(xyz, a, b, seed_circle):
    x, y, z = xyz
    chord = sub(b, a)
    ax, ay = x-a[0]*z, y-a[1]*z
    area = det(chord, (ax, ay))
    if seed_circle is None:
        bx, by = x-b[0]*z, y-b[1]*z
        na, nb = ax*ax+ay*ay, bx*bx+by*by
    else:
        center, constant = seed_circle
        na = 2*dot(sub(center, a), (x, y)) + (dot(a, a)-constant)*z
        nb = 2*dot(sub(center, b), (x, y)) + (dot(b, b)-constant)*z
    return dot(chord, chord)*na*nb, area*area


def windows(xyz, quartets, seed_circle, map_degree):
    opposite_degree = 12 if seed_circle is None else 8
    for four, atoms in zip(projection.QUARTETS, quartets):
        pulled = tuple(projection.pullbacks(xyz, atoms, seed_circle))
        for bits in product((1, -1), repeat=4):
            signs = dict(zip(four, bits))
            terms = [(poly, degree) for support, poly, degree in pulled
                     if all(signs[label] == sign for label, sign in support.items())]
            assert len(terms) == 24
            points = [projection.point(label, sign) for label, sign in signs.items()]
            radii = {(i, j): radius_terms(xyz, points[i], points[j], seed_circle)
                     for i, j in combinations(range(4), 2)}
            for j in range(1, 4):
                opposite = tuple(k for k in range(1, 4) if k != j)
                n1, d1 = radii[0, j]
                n2, d2 = radii[opposite]
                terms.append((n1*d2-n2*d1, opposite_degree))
            half_degree = 90 if seed_circle is None else 60
            assert sum(degree for _, degree in terms) == 2*half_degree
            yield [(poly, (degree//2)*map_degree) for poly, degree in terms]


def no_projective_root(xyz, quartets, seed_circle=None, *, map_degree=2):
    gcd = None
    excludes_infinity = False
    count = 0
    for terms in windows(xyz, quartets, seed_circle, map_degree):
        count += 1
        if all(p.degree() == degree for p, degree in terms):
            excludes_infinity = True
        if gcd is None or gcd.degree() > 0:
            value = projection.RING.one()
            for p, _ in terms:
                value = value*p if gcd is None else (value*p) % gcd
            if gcd is not None:
                gcd = gcd.gcd(value)
            elif value:
                gcd = value
    assert count == 240
    return excludes_infinity and gcd is not None and gcd.degree() == 0


def joint_check():
    field = fq_default_ctx(PRIME, 2, "v", fq_type="FQ_NMOD")
    ring = fq_default_poly_ctx(field)
    with patch.multiple(projection, PRIME=PRIME, PARAMETERS=PARAMETERS, SQUARED=SQUARED,
                        FIELD=field, RING=ring, T=ring.gen()):
        old_a, old_b, old_c = (projection.point(i, 1) for i in (0, 2, 4))
        assert dot(sub(old_a, old_b), sub(old_a, old_b)) == dot(
            sub(old_a, old_c), sub(old_a, old_c))
        assert (0, 2, 4) == tuple(i for i in OLD_CORE if i != 1)
        quartets = [(tuple(projection.circles(q)), tuple(projection.coedges(q)))
                    for q in projection.QUARTETS]
        # Parametrize the actual bisector directly, avoiding the collapsed
        # conic projection along the direction (1,u*v).
        t = ring.gen()
        bisector = (old_a[0]+t, old_a[1]+2*t, ring.one())
        assert no_projective_root(bisector, quartets, map_degree=1)
        coedges = circles = 0
        for support, a, b, c, coeff in projection.coedges(CORE):
            xyz = projection.coedge_projection(a, b, c, coeff)
            assert no_projective_root(xyz, quartets), support
            coedges += 1
        for support, a, b, radius in projection.circles(CORE):
            for center in projection.circle_centers(a, b, radius):
                xyz = projection.circle_projection(a, center)
                seed = center, dot(center, center)-radius
                assert no_projective_root(xyz, quartets, seed), support
                circles += 1
        assert (coedges, circles) == (96, 96)
    print("All 240 windows on the bisector and 192 alternate branches: no projective common root.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    real_patch_check()
    number_field_check()
    joint_check()
