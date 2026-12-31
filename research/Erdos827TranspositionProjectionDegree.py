"""Exact affine fibre degree and forbidden jets for the transposition cover."""

from itertools import combinations

import sympy as sp
from flint import nmod_mat

from Erdos827ComplementaryProjectionBoundary import PERMUTATION, singular, verify as verify_boundary
from Erdos827ComplementarySupplementComponents import (
    CASES, Case, VARIABLES, check_mixed_windows, comparisons, evaluate_mod,
)


def invert(series):
    a, b, c = series
    return 1/a, -b/a**2, b*b/a**3-c/a**2


def multiply(left, right):
    return tuple(sum(left[i]*right[k-i] for i in range(k+1)) for k in range(3))


def score(values, triangle):
    x, y, z = (values[i] for i in triangle)
    terms = (x, y, z, multiply(multiply(x, y), z))
    reciprocal = tuple(map(invert, terms))
    return tuple(sum(a[k]+b[k] for a, b in zip(terms, reciprocal)) for k in range(3))


def check_jet(values, degree, pi=PERMUTATION):
    values = tuple(tuple(map(sp.sympify, v)) if isinstance(v, tuple)
                   else (sp.sympify(v), 0, 0) for v in values)
    for left, right in comparisons(pi):
        l = score(values, left)
        r = score(values, right)
        for k in range(degree):
            assert sp.cancel(l[k]-r[k]) == 0
    if degree > 1:
        assert any(v[1] != 0 for v in values)


def check_forbidden_01():
    a, b = sp.symbols("a b")
    # Swap the first two labels in both triples to obtain the paired copies.
    def verify_and_swap(values, degree):
        check_jet(values, degree)
        perm = (1, 0, 2, 4, 3, 5)
        check_jet(tuple(values[i] for i in perm), degree)

    verify_and_swap((a, b, a, -1/a, (-1/a, 1, 0), -1/b), 2)
    c = 1/(a*a*b)
    verify_and_swap((a, b, c, a, a, c), 1)
    for i in (sp.I, -sp.I):
        check_jet((a, b, i/(a*b), -i, -i, -i), 1)

    verify_and_swap((a, b, -1/a, a, -1/b, -1/a), 1)
    verify_and_swap((a, b, -1/a, -1/b, a, -1/a), 1)
    denom = (a-b)*(1+a*b)
    d2 = (-a**4*b*b+a**4-2*a**3*b)/denom
    e2 = (a**5*b+a**3*b)/denom
    f2 = (a**3*b+a*b)/denom
    verify_and_swap((a, b, (-1/a, 1, 0), (a, a*a, d2),
                     (a, 0, e2), (-1/a, 0, f2)), 3)
    print("The disjoint universally forbidden schemes have total length 18.", flush=True)


def check_diagonal_quartic():
    # Four other forbidden points at x1=x0 and x3=x4 lift by a two-variable Jacobian.
    d, f = sp.symbols("d f")
    quartic = sp.Poly(10000*f**4-1120*f**3-1764*f**2-280*f+625, f)
    assert quartic.gcd(quartic.diff()).degree() == 0
    assert all(quartic.eval(q) != 0 for q in (5, -sp.Rational(1, 2), sp.Rational(1, 20)))
    image = (10000*f**3+61380*f**2+22486*f-13555)/63250
    actual = (2, 2, 5, d, d, f)
    equations = []
    for left, right in comparisons(PERMUTATION):
        def value(t):
            entries = tuple(sp.sympify(actual[i]) for i in t)
            p = sp.prod(entries)
            return sum(x+1/x for x in entries) + p + 1/p

        equation = sp.cancel(value(left)-value(right))
        if equation:
            equations.append(equation)
    assert len(equations) == 2
    assert quartic.gcd(sp.Poly(f*image, f)).degree() == 0
    denominator_checks = [sp.cancel(g.subs(d, image)).as_numer_denom() for g in equations]
    assert all(sp.Poly(n, f).rem(quartic).is_zero and
               quartic.gcd(sp.Poly(h, f)).degree() == 0 for n, h in denominator_checks)
    jacobian = sp.Matrix(equations).jacobian((d, f))
    numerator, denominator = sp.cancel(jacobian.det().subs(d, image)).as_numer_denom()
    assert all(quartic.gcd(sp.Poly(q, f)).degree() == 0 for q in (numerator, denominator))


def check_forbidden_02():
    # Of the 01 schemes, 12 degrees transfer under the maps listed in the proof.
    a, b = sp.symbols("a b")  # here b means x2
    check_forbidden_01()
    for i in (sp.I, -sp.I):
        check_jet((a, i, b, i, -1/b, i), 1)

    denom = (a-b)*(a*b+1)
    d2 = (-a**4*b-2*a**3+a*a*b)/(b*denom)
    f2 = (-2*a**3*b**3-2*a**3*b)/denom
    check_jet((a, (-1/a, 1, 0), b, (-1/b, -a/b, d2), (-1/b, -a/b, d2),
               (b, -a*b, f2)), 3)

    # The degree-14 forbidden group x1=x0: lengths 4, 5, 1, 4 by x5.
    c = 1/(a*a*b)
    check_jet((a, a, b, a, c, b), 1)
    check_jet((a, a, b, c, a, b), 1)
    slope = (a**4*b-a**3+a*a*b-a)/(a**3*b*b-b)
    check_jet((a, a, b, (a, slope, 0), (a, slope, 0), (b, 1, 0)), 2)

    check_jet((a, a, b, -1/b, -1/b, -1/a), 1)
    check_jet((a, (a, a*a, 0), b, (-1/a, 1, 0), -1/b, (-1/a, 1, 0)), 2)
    check_jet((a, (a, 1, 0), b, -1/b, -1/a, -1/a), 2)

    check_jet((a, a, b, a, a, c), 1)
    check_diagonal_quartic()
    print("The second projection has at least 12 + 2 + 3 + 14 forbidden degrees.",
          flush=True)


def cleared_equations(pi):
    def f(t):
        return "*".join(f"(1+x{i}*x{j})" for i, j in combinations(t, 2))

    def m(t):
        return "".join(f"*x{i}" for i in sorted(t))

    return ",".join(f(s)+m(set(t)-set(s))+"-"+f(t)+m(set(s)-set(t))
                    for s, t in comparisons(pi))


def exact_lex(fixed):
    free = tuple(i for i in range(6) if i not in fixed)
    variables = ",".join(f"x{i}" for i in free)
    product = "*".join(f"x{i}" for i in free)
    guards = "*".join(f"(1+x{i}*x{j})" for i, j in combinations(range(6), 2))
    a, b = fixed
    source = f"""
ring r=0,({variables}),dp;
number x{a}=2;number x{b}=5;option(redSB);
ideal I={cleared_equations(PERMUTATION)};
LIB "elim.lib";
ideal G=slimgb(I); ideal J={product}; G=std(sat(G,J));
print(vdim(G)); J={guards}; G=std(sat(G,J));
ring lex=0,(x3,x4,x5,x{free[0]}),lp;
ideal L=fglm(r,G); print("LEX"); print(L); quit;
"""
    lines = singular(source)
    marker = lines.index("LEX")
    rank, = map(int, lines[:marker])
    symbols = dict(zip(map(str, VARIABLES), VARIABLES))
    equations = tuple(sp.sympify(row.rstrip(",").replace("^", "**"), locals=symbols)
                      for row in lines[marker+1:])
    return rank, VARIABLES[free[0]], equations


def verify_degree_factor(projection, case, length):
    actual_length, parameter, (first, *rest) = exact_lex(projection)
    assert actual_length == length
    factors = sp.Poly(first, parameter, domain=sp.QQ).factor_list()[1]
    primitive, = [f.monic() for f, m in factors if f.degree() == case.degree and m == 1]
    free = VARIABLES.index(parameter)
    prime = case.prime
    root = case.residue[free]
    assert evaluate_mod(primitive, root, prime) == 0
    for i in range(3, 6):
        unknown = VARIABLES[i]
        for g in rest:
            if g.free_symbols-{parameter} != {unknown} or sp.degree(g, unknown) != 1:
                continue
            lead = sp.Poly(g.coeff(unknown), parameter, domain=sp.QQ).rem(primitive)
            if lead.is_zero:
                continue
            numerator = sp.Poly(-g.subs(unknown, 0), parameter, domain=sp.QQ)
            expression = (numerator*sp.invert(lead, primitive)).rem(primitive)
            assert evaluate_mod(expression, root, prime) == case.residue[i]
            break
        else:
            raise AssertionError(f"No linear recovery of {unknown}.")
    assert tuple(t*t % prime for t in case.parameters) == case.residue
    variables = tuple(i for i in range(6) if i not in projection)

    def derivative(tri, i):
        if i not in tri:
            return 0
        x = case.residue[i]
        j, k = (j for j in tri if j != i)
        p = case.residue[j]*case.residue[k] % prime
        return (1+p)*(1-pow(p*x*x, -1, prime)) % prime

    jacobian = [[derivative(left, i)-derivative(right, i) for i in variables]
                for left, right in comparisons(PERMUTATION)]
    assert nmod_mat(jacobian, prime).rank() == 4
    check_mixed_windows(case)
    print(f"{projection}: primitive degree {case.degree}, simple fibre, all 240 windows checked.",
          flush=True)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    verify_boundary()
    check_forbidden_02()
    case_02 = Case(PERMUTATION, (), 23, 1201, (2, 1068, 5, 1066, 250, 253),
                   (865, 800, 1046, 924, 984, 953))
    verify_degree_factor((0, 1), CASES[0], 42)
    verify_degree_factor((0, 2), case_02, 54)
