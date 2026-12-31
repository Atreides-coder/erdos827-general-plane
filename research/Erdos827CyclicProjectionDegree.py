"""Complete the cyclic complementary projection using a residual old equation."""

from fractions import Fraction
from math import lcm

import sympy as sp
import z3
from flint import nmod_mat

from Erdos827ComplementaryProjectionBoundary import (
    deflate, initial_rays, laurent_equations, polynomial, restrict, singular,
)
from Erdos827ComplementarySupplementComponents import (
    CASES, VARIABLES, check_mixed_windows, comparisons, evaluate_mod,
)
from Erdos827TranspositionProjectionDegree import check_jet, cleared_equations


CASE = CASES[1]
PAIRS = (0, 1)
SAMPLE = (Fraction(2), Fraction(5))


def extra_equations():
    a, b, c, d, e, f = VARIABLES

    def score_without(t, p):
        j, = (i for i in t if i not in p)
        u, v = (VARIABLES[i] for i in p)
        w = VARIABLES[j]
        return (1+u*w)*(1+v*w)/(u*v*w)

    triplets = ((1, 2, 3), (0, 2, 4), (0, 1, 5), (0, 3, 5), (1, 3, 4), (2, 4, 5))
    pairs = ((1, 3), (2, 4), (0, 5), (0, 5), (1, 3), (2, 4))
    a0, a1, a2, b0, b1, b2 = map(score_without, triplets, pairs)
    D, E, F = sp.symbols("D E F")
    variables = (D, E, F)
    subst = {d: (D-1)/b, e: (E-1)/c, f: (F-1)/a}
    restore = dict(zip(variables, (1+b*d, 1+c*e, 1+a*f)))
    extras = []
    for expr in (a2*b1-a0*b0, a1*b1-a0*b2):
        q = sp.cancel(expr.subs(subst, simultaneous=True)).as_numer_denom()[0]
        pieces = []
        for variable in variables:
            at_zero = q.subs(variable, 0)
            pieces.append(sp.cancel((q-at_zero)/variable))
            q = at_zero
        assert not q
        new = sum(x*y for x, y in zip(pieces, (a1*a2, a0*a2, a0*a1)))
        extras.append(sp.cancel(new.subs(restore, simultaneous=True)).as_numer_denom()[0])
    return tuple(extras)


def initial_support(poly, w):
    values = {p: sum(a*b for a, b in zip(p, w)) for p in poly}
    minimum = min(values.values())
    return {p: poly[p] for p, degree in values.items() if degree == minimum}


def refined_initials(primary, extra, w):
    direction = z3.Reals("w0 w1 w2 w3")
    minima = z3.Reals("n0 n1")
    solver = z3.SolverFor("QF_LRA")
    solver.add(z3.Or(*(x != 0 for x in direction)))

    def weight(p):
        return z3.Sum([a*b for a, b in zip(p, direction) if a])

    for poly in primary:
        active = initial_support(poly, w)
        target = weight(next(iter(active)))
        solver.add(*(weight(p) == target if p in active else weight(p) > target for p in poly))
    tests = []
    for poly, minimum in zip(extra, minima):
        weights = [weight(p) for p in poly]
        solver.add(*(q >= minimum for q in weights))
        flags = [q == minimum for q in weights]
        solver.add(z3.PbGe([(flag, 1) for flag in flags], 2))
        tests.append(flags)
    while (answer := solver.check()) == z3.sat:
        model = solver.model()
        values = tuple(Fraction(str(model.eval(x))) for x in direction)
        scale = lcm(*(t.denominator for t in values))
        v = tuple(int(scale*t) for t in values)
        yield v, [initial_support(poly, v) for poly in primary+extra]
        solver.add(z3.Or(*(z3.Not(f) if z3.is_true(model.eval(f)) else f
                           for group in tests for f in group)))
    assert answer == z3.unsat, solver.reason_unknown()


def check_boundary_cycle(extras):
    eqs = laurent_equations(CASE.permutation)
    primary = restrict(eqs, PAIRS, SAMPLE)
    extra = restrict([dict(sp.Poly(p, *VARIABLES).terms()) for p in extras], PAIRS, SAMPLE)
    old = list(initial_rays(primary))
    assert len(old) == 8
    surviving = []
    for w, _, _ in old:
        for v, initials in refined_initials(primary, extra, w):
            fixing = next(i for i, t in enumerate(v) if t)
            dropped = [{p[:fixing]+p[fixing+1:]: k for p, k in poly.items()} for poly in initials]
            assert all(len(p) == len(q) for p, q in zip(initials, dropped))
            parts = [polynomial(poly, ("z0", "z1", "z2")) for poly in dropped]
            source = ('ring R=0,(z0,z1,z2,U),dp; ideal I='
                      + ",".join((*parts, "U*z0*z1*z2-1")) + ";dim(std(I));quit;")
            dimension, = map(int, singular(source))
            if dimension == -1:
                continue
            differences = [tuple(a-b for a, b in zip(p, next(iter(poly))))
                           for poly in initials for p in poly]
            assert sp.Matrix(differences).rank() == 3 and dimension == 0
            surviving.append(v)
    assert len(surviving) == 6
    assert all(deflate(eqs, PAIRS, v, SAMPLE) == 1 for v in surviving)
    print("Cycle: both two-dimensional weight cones removed and all six remaining rays excluded.",
          flush=True)


def check_forbidden(extras):
    a, b = VARIABLES[:2]
    for i in (sp.I, -sp.I):
        points = ((a, b, i, i, i, -1/a), (a, b, i/(a*b), -i, -i, -i))
        for pt in points:
            check_jet(pt, 1, pi=CASE.permutation)
            mapping = dict(zip(VARIABLES, pt))
            assert all(sp.cancel(p.subs(mapping, simultaneous=True)) == 0 for p in extras)


def check_cycle_fibre(extras):
    pre, post = VARIABLES[:2]
    polynomials = [str(p.subs({pre: 2, post: 5})).replace("**", "^") for p in extras]
    e1, e2 = polynomials
    source = f"""
ring r=0,(x2,x3,x4,x5),dp;
number x0=2;number x1=5;option(redSB);
ideal I={cleared_equations(CASE.permutation)};
LIB "elim.lib";
ideal G=slimgb(I); ideal J=x2*x3*x4*x5; G=std(sat(G,J));
poly E1={e1}; poly E2={e2};
G=std(G+ideal(reduce(E1,G),reduce(E2,G))); dim(G); vdim(G);
ring lex=0,(x3,x4,x5,x2),lp;
ideal L=fglm(r,G); print("LEX"); print(L); quit;
"""
    data = singular(source)
    marker = data.index("LEX")
    assert list(map(int, data[:marker])) == [0, 38]
    env = dict(zip(map(str, VARIABLES), VARIABLES))
    first, *rest = [sp.sympify(row.rstrip(",").replace("^", "**"), locals=env)
                    for row in data[marker+1:]]
    parameter = VARIABLES[2]
    roots = sp.Poly(first, parameter, domain=sp.QQ).factor_list()[1]
    primitive, = [f.monic() for f, m in roots if f.degree() == 34 and m == 1]
    prime = CASE.prime
    beta = CASE.residue[2]
    assert evaluate_mod(primitive, beta, prime) == 0
    for p, unknown, value in zip(rest, reversed(VARIABLES[3:]), reversed(CASE.residue[3:])):
        leading = p.coeff(unknown)
        assert leading.is_Rational and leading != 0
        expr = -p.subs(unknown, 0)/leading
        assert expr.free_symbols <= {parameter}
        assert evaluate_mod(sp.Poly(expr, parameter, domain=sp.QQ), beta, prime) == value
    assert tuple(t*t % prime for t in CASE.parameters) == CASE.residue

    def derivative(tri, i):
        if i not in tri:
            return 0
        x = CASE.residue[i]
        j, k = (j for j in tri if j != i)
        p = CASE.residue[j]*CASE.residue[k] % prime
        return (1+p)*(1-pow(p*x*x,-1,prime)) % prime

    jacobian = [[derivative(left, i)-derivative(right, i) for i in range(2, 6)]
                for left, right in comparisons(CASE.permutation)]
    assert nmod_mat(jacobian, prime).rank() == 4
    check_mixed_windows(CASE)
    print("Cycle: degree bound 38-4=34, simple degree-34 fibre, all 240 windows checked.",
          flush=True)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    residual = extra_equations()
    check_boundary_cycle(residual)
    check_forbidden(residual)
    check_cycle_fibre(residual)
