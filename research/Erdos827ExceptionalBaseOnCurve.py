"""支持五锚 B 的十三点反例至少有六点在 xy=1 之外。需 python-flint 0.9.0。"""
from fractions import Fraction
from functools import cache
from itertools import combinations
from math import isqrt, prod

from flint import arb, ctx, fmpq, fmpq_poly, fmpz_poly

BASE = tuple(map(Fraction, ("1/2", "1", "2", "3", "-3")))
EXCEPTIONAL = {-t for t in BASE[:3]}


def rational(x):
    return fmpq(x.numerator, x.denominator)


def score(a, b, c):
    return (1+a*b)*(1+a*c)*(1+b*c)/(a*b*c)


def projected_weights():
    fixed = [t*t for t in BASE[:4]]
    polys = [fmpq_poly([0, rational(score(*triple))]) for triple in combinations(fixed, 3)]
    for a, b in combinations(fixed, 2):
        k = (1+a*b)/(a*b)
        polys.append(fmpq_poly(list(map(rational, (k, k*(a+b), 1+a*b)))))
    factors = set()
    for first, second in combinations(polys, 2):
        assert first != second
        for f, _ in (first-second).numer().factor()[1]:
            factors.add(tuple(map(int, f.coeffs())))
    weights = []
    for coeffs in sorted(factors):
        roots = fmpz_poly(list(coeffs)).complex_roots()
        assert sum(n for _, n in roots) == len(coeffs)-1
        for z, _ in roots:
            if z.imag.is_zero() and z.real > 0:
                weights.append((z.real, coeffs))
            else:
                assert not z.imag.contains(0) or z.real < 0 or z.real.is_zero()
    return weights


def rational_sqrt(coeffs):
    if len(coeffs) != 2:
        return None
    w = Fraction(-coeffs[0], coeffs[1])
    n, d = isqrt(w.numerator), isqrt(w.denominator)
    return Fraction(n, d) if (n*n, d*d) == (w.numerator, w.denominator) else None


def upper_counts(weights, omit_exceptional):
    balls = [arb(rational(t)) for t in BASE]
    exact = list(BASE)
    parameters = [None]*len(BASE)
    prohibited = set(BASE) | {1/prod(triple) for triple in combinations(BASE, 3)}
    if omit_exceptional:
        prohibited.update(EXCEPTIONAL)
    for idx, (weight, coeffs) in enumerate(weights):
        root = rational_sqrt(coeffs)
        for sign in (-1, 1):
            t = None if root is None else sign*root
            if t not in prohibited:
                parameters.append((idx, sign))
                exact.append(t)
                balls.append(sign*weight.sqrt())

    @cache
    def triangle(ids):
        return score(*(balls[i]**2 for i in ids))

    @cache
    def permits(ids):
        if len(ids) == 4:
            vals = [exact[i] for i in ids]
            return None in vals or prod(vals) != 1
        scores = [triangle(t) for t in combinations(ids, 3)]
        return any(a.overlaps(b) for a, b in combinations(scores, 2))

    if omit_exceptional:
        assert {t for t in exact[len(BASE):] if t is not None} == {
            Fraction(6), Fraction(-6), Fraction(3,2), Fraction(-3,2)}
    layer = [tuple(range(5))]
    counts = []
    while layer:
        counts.append(len(layer))
        if omit_exceptional and len(layer[0]) == 7:
            for ids in layer:
                i, j = ids[-2:]
                assert parameters[i] == (parameters[j][0], -parameters[j][1])
        layer = [old+(i,) for old in layer for i in range(old[-1]+1, len(balls))
                 if all(permits(s+(i,)) for k in (3,4) for s in combinations(old,k))]
    return counts


def main():
    if not __debug__:
        raise RuntimeError("This certificate requires assertions")
    ctx.prec = 200
    weights = projected_weights()
    assert len(weights) == 24
    assert upper_counts(weights, False) == [1, 37, 119, 51]
    assert upper_counts(weights, True) == [1, 34, 17]
    witness = BASE + tuple(map(Fraction, (-6, 6, -2)))
    assert all(prod(s) != 1 for s in combinations(witness, 4))
    assert all(len({score(*(t*t for t in tri)) for tri in combinations(s, 3)}) < 10
               for s in combinations(witness, 5))
    print("包含指定五锚的同曲线坏集最大为 8；排除三种例外第六点后，同曲线至多 7 点。")


if __name__ == "__main__":
    main()
