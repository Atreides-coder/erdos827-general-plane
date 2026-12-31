"""Arithmetic certificates for unbounded paths at the zero Pasch corner."""

from functools import reduce
from itertools import combinations, product

import sympy as sp

from Erdos827PaschZeroEdge import FIELD, HEIGHTS
from Erdos827PaschZeroEdgeThin import (
    SIGNS, check_comparable_infinity, common_points, factors, signed,
)


def check_extreme_directions():
    reciprocal_averages = []
    horizontal_centres = []
    isotropic = sp.Poly(0, sp.Symbol("d"), domain=FIELD)
    d = isotropic.gens[0]
    for signs in SIGNS:
        pts = signed(signs)
        r = [1/(a*b) for a,b in combinations(pts,2)]
        assert len(set(r)) == 6
        reciprocal_averages.append({sp.simplify((a+b)/2) for a,b in combinations(r,2)})
        v = [(a+b,a*a+b*b) for a,b in combinations(pts,2)]
        assert all(x != y for x,y in combinations(v,2))
        horizontal_centres.append({sp.simplify((c-d)/(2*(a-b)))
                                   for (a,c),(b,d) in combinations(v,2) if a != b})
        if not isotropic or isotropic.degree():
            products = [(d-2*a)*(d-2*b) for a,b in combinations(pts,2)]
            p = sp.Poly(sp.prod(a-b for a,b in combinations(products,2)),d,domain=FIELD)
            isotropic = isotropic.gcd(p)
    assert not reduce(set.intersection,reciprocal_averages)
    assert reduce(set.intersection,horizontal_centres) == {0}
    assert isotropic.degree() == 0
    slopes = [int(a*a*b*b) for a,b in combinations(HEIGHTS,2)]
    assert len(set(slopes)) == 6  # The complementary pair at x=0 is unique by sums.


def check_vertical_metrics():
    lam,x,mu = sp.symbols("lam x mu")
    values = [[a*a+b*b-2*x*(a+b+lam/(a*b))+lam**2/(a*a*b*b)
               for a,b in combinations(signed(signs),2)] for signs in SIGNS]
    any_new = [set.union(*(factors(a-b,lam,x) for a,b in combinations(v,2)))
               for v in values]
    candidates = common_points(any_new,lam,x)
    far = 12*sp.sqrt(5)/5
    old = {sp.prod(triangle) for triangle in combinations(HEIGHTS,3)}
    expected = {(0,0)} | {(sign*r,0) for r in old | {far} for sign in (1,-1)}
    assert candidates == expected

    # At an old radius match mu is the same across all signed windows.
    # Global reflection sends the negative values of lam to the positive ones.
    for radius in sorted(old, key=str):
        rows = []
        for row in values:
            vv = [value.subs(lam,radius) for value in row]
            equalities = [a-b for a,b in combinations(vv,2)]
            if any(sp.expand(f) == 0 for f in equalities):
                continue
            rows.append(set.union(*(factors(f,x,mu) for f in
                                    [*equalities,*(mu-a for a in vv)])))
        assert not common_points(rows,x,mu,omit_zero=True)
    print("Bounded horizontal coordinate: vertical limits reduce to x=0 and the listed heights.",
          flush=True)


def check_far_replacement():
    far_square = sp.Rational(144,5)
    possible_offsets = []
    magnitudes = [a*a for a in HEIGHTS]
    for triple in combinations(magnitudes,3):
        product_squared = sp.prod(triple)
        assert product_squared != far_square
        possible_offsets.append({e*(b-c)*(1-far_square/product_squared)
                                 for b,c in combinations(triple,2) for e in (-1,1)})
    common = reduce(set.intersection,possible_offsets)
    assert common == {sp.Rational(-24,5),sp.Rational(24,5)}
    anchor_change = -far_square/6
    assert all(b-a != anchor_change for a,b in product(common,repeat=2))
    print("The two far labels give incompatible offsets at the same X.",flush=True)


if __name__ == "__main__":
    assert __debug__
    check_comparable_infinity()
    check_extreme_directions()
    check_vertical_metrics()
    check_far_replacement()
