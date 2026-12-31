"""Bound the number of extra points off all eighteen support curves of B."""
from fractions import Fraction
from functools import cache
from itertools import combinations
from math import prod

from flint import arb, ctx, fmpz_mpoly_ctx

from Erdos827ExceptionalIsolated import (
    CollisionData, area, cauchy_bound, general_position_tests, norm,
    real_roots,
)
from Erdos827ExceptionalIsolatedOnCurve import possibilities
from Erdos827ExceptionalSixth import SPECIAL, base as fixed_geometry
from Erdos827ExceptionalSupportedCompatibility import clique_layers


@cache
def refined_roots(coeffs, precision):
    with ctx.workprec(precision):
        return [root for root,_ in real_roots([coeffs])]


def eval_terms(terms, coords):
    return sum((int(c)*prod(x**int(e) for x,e in zip(coords,powers))
                for powers,c in terms), arb(0))


def certified_zero(poly, coords, coeffs):
    terms = list(poly.terms())
    if not eval_terms(terms,coords).contains(0):
        return False
    scale = prod(abs(p[-1])**d for p,d in zip(coeffs,poly.degrees()))
    bounds = [cauchy_bound(p) for p in coeffs]
    height = scale*sum(abs(int(c))*prod(b**n for b,n in zip(bounds,powers))
                       for powers,c in terms)
    degree = prod(len(p)-1 for p in coeffs)
    precision = 384 + scale.bit_length() + (degree+1)*height.bit_length()
    with ctx.workprec(precision):
        refined = []
        for p,x in zip(coeffs,coords):
            matches = [r for r in refined_roots(p,precision) if r.overlaps(x)]
            assert len(matches) == 1
            refined.append(matches[0])
        value = eval_terms(terms,refined)
        return value.contains(0) and value.abs_upper()*scale*height**(degree-1) < 1


def certified_degenerate(row, tests):
    x,u,h,k = row
    return any(certified_zero(poly,(x,u),(h,k)) for poly in tests)


PAIR_RING = fmpz_mpoly_ctx.get(("X", "U", "Y", "V"))


def circle_det(a,b,c,d):
    return norm(a,d)*area(b,c,d)-norm(b,d)*area(a,c,d)+norm(c,d)*area(a,b,d)


def certified_pair_degenerate(left, right):
    x,u,h,k = left
    y,v,m,n = right
    X,U,Y,V = PAIR_RING.gens()
    p,q = (X,U-X),(Y,V-Y)
    coords, coeffs = (x,u,y,v), (h,k,m,n)
    fixed = fixed_geometry.FIXED
    tests = [area(a,p,q) for a in fixed]
    tests += [circle_det(a,b,p,q) for a,b in combinations(fixed,2)]
    return any(certified_zero(poly,coords,coeffs) for poly in tests)


def main():
    if not __debug__:
        raise RuntimeError("This certificate requires assertions")
    ctx.prec = 384
    base, boxes = possibilities()
    candidates = []
    retained = []
    for x,u,h,k in boxes:
        if len(h) == len(k) == 2:
            a,b = Fraction(-h[0],h[1]), Fraction(-k[0],k[1])
            if (a,b-a) in SPECIAL:
                continue
        candidates.append((x,u-x))
        retained.append((x,u,h,k))
    layers = list(clique_layers(candidates, base))
    assert list(map(len, layers)) == [1349, 75, 13, 3]
    tests = general_position_tests(CollisionData(fixed_geometry.FIXED))
    active = {i for edge in layers[1] for i in edge}
    degenerate = {i for i in active if certified_degenerate(retained[i], tests)}
    edges = [(i,j) for i,j in layers[1] if not ({i,j} & degenerate)]
    edges = {(i,j) for i,j in edges
             if not certified_pair_degenerate(retained[i],retained[j])}
    triples = [ids for ids in layers[2] if all(e in edges for e in combinations(ids,2))]
    assert (len(active), len(degenerate), len(edges)) == (123, 12, 7)
    assert not triples
    X,U,_,_ = PAIR_RING.gens()
    hyperbola = X*(U-X)-36
    for i in {k for edge in edges for k in edge}:
        x,u,h,k = retained[i]
        assert certified_zero(hyperbola,(x,u,arb(0),arb(0)),(h,k,(0,1),(0,1)))
    print(f"{len(active)} 个关联顶点中，精确剔除 {len(degenerate)} 个退化点；余 {len(edges)} 条边。")
    print("七条边的两端都位于原双曲线上，该分支已排除。")
    print("假定的十三点坏构型中，八枚新增点至多有一枚位于共同支撑曲线以外。")


if __name__ == "__main__":
    main()
