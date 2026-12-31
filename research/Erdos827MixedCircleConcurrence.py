"""Certify mixed-radius concurrence at a general-position, extendible Pasch base."""

from fractions import Fraction
from itertools import combinations, product

import sympy as sp
from flint import arb, ctx, fmpq
from sympy.printing.pycode import PythonCodePrinter

from Erdos827TwelvePointCheck import inverse


FIXED = "0.660177338135"
CENTER = ("2.090587429593", "0.492100067919", "0.971159152325",
          "0.578011689689", "1.256782965705", "-1.471074548175", "-1.185455033108")
PASCH = ((0, 2, 5), (0, 3, 4), (1, 2, 4), (1, 3, 5))
ORDINARY = (0, 1, 3)
HITS = ((((0, 1), (1, 1)), PASCH[0]), (((0, 1), (-1, -1)), PASCH[0]),
        (((2, 3), (1, 1)), PASCH[0]), (((2, 3), (-1, 1)), ORDINARY))
FIVE_CENTER = ("0.673841549075444723310410", "1.993601614458147224595689",
               "0.515144675324015407962327", "0.974803146657042873750186",
               "0.598458556432608383717866", "1.243708990619983651763570",
               "-1.420562998483303581698343", "-1.161424568557394331029159")
FIVE_HITS = (*HITS, (((1, 5), (-1, 1)), (1, 2, 3)))


class RationalPrinter(PythonCodePrinter):
    def _print_Rational(self, value):
        return f"fmpq({value.p}, {value.q})"


def exact(s):
    value = Fraction(s)
    return fmpq(value.numerator, value.denominator)


def point(t):
    return t, 1 / t


def diff(a, b):
    return a[0] - b[0], a[1] - b[1]


def squared(a):
    return a[0] ** 2 + a[1] ** 2


def det(a, b):
    return a[0] * b[1] - a[1] * b[0]


def old_score(u, tri):
    a, b, c = (u[i] ** 2 for i in tri)
    return (1 + a * b) * (1 + a * c) * (1 + b * c) / (a * b * c)


def radius_data(q, a, b):
    u, v = diff(a, q), diff(b, q)
    return squared(diff(a, b)) * squared(u) * squared(v), det(u, v) ** 2


def symbolic_system(fixed, hits):
    u = sp.symbols("u0:6")
    q = sp.symbols("x y")
    variable_anchors = u if fixed is None else u[1:]
    variables = (*variable_anchors, *q)
    if fixed is not None:
        u = (sp.Rational(fixed), *variable_anchors)
    old = old_score(u, PASCH[0])
    equations = [old_score(u, tri) - old for tri in PASCH[1:]]
    for ((i, j), (si, sj)), tri in hits:
        num, den = radius_data(q, point(si * u[i]), point(sj * u[j]))
        equations.append(num - den * old_score(u, tri))
    options = dict(modules=[{"fmpq": fmpq}], printer=RationalPrinter(), cse=True)
    evaluate = sp.lambdify(variables, equations, **options)
    jacobian = sp.lambdify(variables, [[sp.diff(f, v) for v in variables] for f in equations],
                          **options)
    return evaluate, jacobian


def certify_zero(fixed, coordinates, hits):
    evaluate, jacobian = symbolic_system(fixed, hits)
    center = [arb(exact(s)) for s in coordinates]
    width = arb(exact("0.00000001"))
    box = [v + arb(0, width) for v in center]
    at_center = [[arb(v) for v in row] for row in jacobian(*center)]
    middle = [[Fraction(str(v.mid().fmpq())) for v in row] for row in at_center]
    weights = [[arb(fmpq(q.numerator, q.denominator)) for q in row] for row in inverse(middle)]
    errors = evaluate(*center)
    whole = [[arb(v) for v in row] for row in jacobian(*box)]
    assert all(v.is_finite() for row in whole for v in row)
    for i, row in enumerate(weights):
        assert abs(sum(a * v for a, v in zip(row, errors))) < width / 100
        slope = sum(abs(arb(int(i == j)) - sum(a * whole[k][j] for k, a in enumerate(row)))
                    for j in range(len(row)))
        assert slope < arb("0.01")
    anchors = tuple(box[:-2])
    if fixed is not None:
        anchors = (arb(exact(fixed)), *anchors)
    print(f"A contraction certifies {len(errors)} equalities.")
    return anchors, tuple(box[-2:])


def check_geometry(u, q, hits):
    anchors = [point(s * t) for t in u for s in (-1, 1)]
    points = [*anchors, q]
    assert not (q[0] * q[1] - 1).contains(0)
    for a, b, c in combinations(points, 3):
        assert not det(diff(b, a), diff(c, a)).contains(0)
    for a, b, c, d in combinations(points, 4):
        b, c, d = (diff(t, a) for t in (b, c, d))
        test = squared(b) * det(c, d) - squared(c) * det(b, d) + squared(d) * det(b, c)
        assert not test.contains(0)

    classes = {PASCH[0] if tri in PASCH else tri for _, tri in hits}
    scores = [old_score(u, tri) for tri in sorted(classes)]
    assert all(not (a - b).contains(0) for a, b in combinations(scores, 2))
    window = [point(-t) for t in u[:4]] + [q]
    scores = []
    for a, b, c in combinations(window, 3):
        num, den = radius_data(a, b, c)
        scores.append(num / den)
    assert all(not (a - b).contains(0) for a, b in combinations(scores, 2))
    print("All thirteen points are in general position and a five-point window is rainbow.")


def check_standard_witnesses(u, q, hits):
    old = {tri: old_score(u, tri) for tri in combinations(range(6), 3)}
    for a, b in combinations(old, 2):
        if a not in PASCH or b not in PASCH:
            assert not (old[a] - old[b]).contains(0)
    values = {}
    circle_hits = {(edge, tri) for edge, tri in hits}
    circle_hits |= {(edge, tri) for edge, ref in hits if ref in PASCH for tri in PASCH}
    for edge in combinations(range(6), 2):
        for signs in product((-1, 1), repeat=2):
            key = edge, signs
            a, b = (point(u[i] * s) for i, s in zip(edge, signs))
            num, den = radius_data(q, a, b)
            values[key] = num / den
            for tri, score in old.items():
                if len(set(edge) & set(tri)) == 1 and (key, tri) not in circle_hits:
                    assert not (values[key] - score).contains(0)
    for tri in combinations(range(6), 3):
        for signs in product((-1, 1), repeat=3):
            sign = dict(zip(tri, signs))
            scores = [values[e, tuple(sign[i] for i in e)] for e in combinations(tri, 2)]
            assert all(not (a - b).contains(0) for a, b in combinations(scores, 2))
    print(f"Exactly {len(hits)} standard circle witnesses and no common-edge witness.")


if __name__ == "__main__":
    assert __debug__
    ctx.prec = 150
    for fixed, coordinates, hits in ((FIXED, CENTER, HITS), (None, FIVE_CENTER, FIVE_HITS)):
        u, q = certify_zero(fixed, coordinates, hits)
        check_geometry(u, q, hits)
        check_standard_witnesses(u, q, hits)
