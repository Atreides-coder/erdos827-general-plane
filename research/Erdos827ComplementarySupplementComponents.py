"""Verify two genuine two-dimensional old-base components have no generic supplement.

Requires Singular 4.4, SymPy and python-flint 0.9.0. All evidence is
recomputed: the real patch, exact specialized elimination, the map from
the point's number field to a finite field, and the 240 joint windows.
"""

from dataclasses import dataclass
from fractions import Fraction
from itertools import combinations, combinations_with_replacement
from math import prod
from subprocess import run

import sympy as sp
from flint import ctx, fq_default_ctx, fq_default_poly_ctx, nmod_poly
from unittest.mock import patch

import Erdos827PaschFamilyProjection as projection
from Erdos827IsoscelesPaschComponent import (
    ball, derivative, no_projective_root, real, scores,
)
from Erdos827TwelvePointCheck import inverse


VARIABLES = sp.symbols("x0:6")
CORE = (0, 1, 2, 3)
PARAMETER_WIDTH = Fraction("0.0000000000001")
WIDTH = Fraction("0.00000001")


@dataclass(frozen=True)
class Case:
    permutation: tuple
    center: tuple
    degree: int
    prime: int
    residue: tuple
    parameters: tuple


CASES = (
    Case((1, 0, 2), ("0.03683724356102093", "4.779111991884585",
                    "1.9018414283720515", "2.845578159013883"),
         24, 1039, (2, 5, 966, 79, 506, 380), (630, 573, 643, 783, 600, 797)),
    Case((1, 2, 0), ("0.19488291032120159", "0.3156896529617617",
                    "6.622251479987635", "0.13043728650959804"),
         34, 3881, (2, 5, 2395, 1693, 698, 1946), (3277, 2811, 3180, 3122, 2571, 2895)),
)


def triangle_classes(pi):
    first = tuple(tuple(i for i in range(3) if i != j) + (j+3,) for j in range(3))
    second = tuple((j,) + tuple(i+3 for i in range(3) if i != k) for j, k in enumerate(pi))
    return first, second


def comparisons(pi):
    return [(cls[0], triangle) for cls in triangle_classes(pi) for triangle in cls[1:]]


def gradient(values, triangle, k):
    if k not in triangle:
        return 0
    i, j = (i for i in triangle if i != k)
    return derivative(values[i], values[j], values[k])


def jacobian(values, pi):
    return [[gradient(values, s, k)-gradient(values, t, k) for k in range(2, 6)]
            for s, t in comparisons(pi)]


def check_real_patch(case):
    with ctx.workprec(128):
        center = tuple(map(Fraction, case.center))
        weights = [[real(item) for item in row]
                   for row in inverse(jacobian((2, 5, *center), case.permutation))]
        parameters = (ball(2, PARAMETER_WIDTH), ball(5, PARAMETER_WIDTH))
        box = (*parameters, *(ball(x, WIDTH) for x in center))
        middle = (*parameters, *map(real, center))
        residuals = [scores(*(middle[i] for i in s))-scores(*(middle[i] for i in t))
                     for s, t in comparisons(case.permutation)]
        assert all(abs(projection.dot(row, residuals)) < real(WIDTH)/2 for row in weights)
        matrix = jacobian(box, case.permutation)
        for i in range(4):
            row_bound = sum(abs(int(i == j)-sum(weights[i][k]*matrix[k][j]
                                               for k in range(4))) for j in range(4))
            assert row_bound < real("0.001")
        assert all(v > 0 for v in box)
        assert all(not a.overlaps(b) for a, b in combinations(box, 2))
        for q in combinations_with_replacement(range(6), 4):
            if max(q.count(i) for i in q) <= 2:
                assert not (prod(box[i] for i in q)-1).contains(0)
        groups = triangle_classes(case.permutation)
        triangles = tuple(combinations(range(6), 3))
        radius = {t: scores(*(box[i] for i in t)) for t in triangles}
        for s, t in combinations(triangles, 2):
            if not any(s in group and t in group for group in groups):
                assert not radius[s].overlaps(radius[t])


def elimination_script(pi):
    def product_of_chords(t):
        return "*".join(f"(1+x{i}*x{j})" for i, j in combinations(t, 2))

    def monomial(labels):
        return "".join(f"*x{i}" for i in sorted(labels))

    equations = []
    for s, t in comparisons(pi):
        equations.append(product_of_chords(s)+monomial(set(t)-set(s))+"-"
                         +product_of_chords(t)+monomial(set(s)-set(t)))
    nonzero = "*".join(f"(1+x{i}*x{j})" for i, j in combinations(range(6), 2))
    return "\n".join((
        "ring r=0,(x2,x3,x4,x5),dp;",
        "number x0=2; number x1=5; option(redSB);",
        "ideal I=" + ",".join(equations) + ";",
        "LIB \"elim.lib\";",
        "ideal G=slimgb(I); ideal J=x2*x3*x4*x5;",
        "G=std(sat(G,J)); J=" + nonzero + "; G=std(sat(G,J));",
        "if (dim(G)!=0) { ERROR(\"Expected a zero-dimensional specialized ideal.\"); }",
        "ring lex=0,(x3,x4,x5,x2),lp;",
        "ideal L=fglm(r,G);",
        "print(\"BEGIN_LEX\"); print(L); print(\"END_LEX\"); quit;",
    ))


def lex_polynomials(pi):
    result = run(["Singular", "-q"], input=elimination_script(pi),
                 text=True, capture_output=True, check=True)
    lines = result.stdout.splitlines()
    start, end = lines.index("BEGIN_LEX"), lines.index("END_LEX")
    rows = [s.removesuffix(",").replace("^", "**") for s in lines[start+1:end]]
    assert len(rows) == 4
    constants = dict(zip(map(str, VARIABLES), VARIABLES))
    return tuple(sp.sympify(row, locals=constants) for row in rows)


def evaluate_mod(poly, value, prime):
    coefficients = [int(q.p)*pow(int(q.q), -1, prime) % prime
                    for q in reversed(poly.all_coeffs())]
    return int(nmod_poly(coefficients, prime)(value))


def check_number_field(case):
    variable = VARIABLES[2]
    first, *others = lex_polynomials(case.permutation)
    factors = sp.Poly(first, variable, domain=sp.QQ).factor_list()[1]
    genuine, = [p.monic() for p, m in factors if p.degree() == case.degree and m == 1]
    with ctx.workprec(128):
        for p, m in factors:
            if p.degree() != case.degree:
                assert p.degree() == 1
                leading, constant = p.all_coeffs()
                r = -constant/leading
                assert not ball(case.center[0], WIDTH).overlaps(real(Fraction(int(r.p), int(r.q))))
    prime = case.prime
    beta = case.residue[2]
    assert evaluate_mod(genuine, beta, prime) == 0
    for poly, unknown, value in zip(others, reversed(VARIABLES[3:]),
                                    reversed(case.residue[3:])):
        linear = poly.coeff(unknown)
        assert linear.is_Rational and linear != 0
        expression = -poly.subs(unknown, 0)/linear
        assert expression.free_symbols <= {variable}
        assert evaluate_mod(sp.Poly(expression, variable, domain=sp.QQ),
                            beta, prime) == value
    assert tuple(t*t % prime for t in case.parameters) == case.residue


def check_mixed_windows(case):
    field = fq_default_ctx(case.prime, 2, "v", fq_type="FQ_NMOD")
    ring = fq_default_poly_ctx(field)
    with patch.multiple(projection, PRIME=case.prime, PARAMETERS=case.parameters,
                        SQUARED=case.residue, FIELD=field, RING=ring, T=ring.gen()):
        atoms = [(tuple(projection.circles(q)), tuple(projection.coedges(q)))
                 for q in projection.QUARTETS]
        line_count = circle_count = 0
        for _, a, b, c, k in projection.coedges(CORE):
            assert no_projective_root(projection.coedge_projection(a, b, c, k), atoms)
            line_count += 1
        for _, a, b, radius in projection.circles(CORE):
            for center in projection.circle_centers(a, b, radius):
                seed = center, projection.dot(center, center)-radius
                assert no_projective_root(projection.circle_projection(a, center), atoms, seed)
                circle_count += 1
        assert (line_count, circle_count) == (96, 96)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    for case in CASES:
        check_real_patch(case)
        print(f"{case.permutation}: certified a genuine smooth two-dimensional real patch.",
              flush=True)
        check_number_field(case)
        print(f"Central number-field degree {case.degree}, reduced modulo {case.prime}.",
              flush=True)
        check_mixed_windows(case)
        print("All 240 windows on each of 192 seeds: no projective common root.", flush=True)
