"""Classify candidates outside the 18 supporting curves after adding a point on xy=1."""
from functools import cache
from itertools import combinations
from math import prod

from flint import arb, ctx, fmpq_poly, fmpz_poly

import Erdos827ExceptionalBaseOnCurve as curve
import Erdos827ExceptionalIsolated as isolated
from Erdos827ExceptionalSixth import SPECIAL, base


@cache
def roots(coefficients):
    return isolated.real_roots([coefficients])


def same_root(box, coeffs, value_box, value, modulus):
    if not box.overlaps(value_box):
        return False
    expression = fmpq_poly(list(coeffs))(value) % modulus
    if expression:
        return False
    hits = [r for r, _ in roots(coeffs) if r.overlaps(value_box)]
    assert len(hits) == 1 and hits[0].overlaps(box)
    return True


def possibilities():
    data = isolated.CollisionData(base.FIXED)
    groups = data.equations()
    common = set.intersection(*(set(g) for g in groups))
    assert len(common) == 14
    remaining = [{k:f for k,f in g.items() if k not in common} for g in groups]
    fixed = tuple(tuple(map(arb,p)) for p in data.fixed)
    tests = isolated.general_position_tests(data)
    candidates = []
    for x, u, h, k in isolated.projection_boxes(remaining):
        for poly in tests:
            v = isolated.evaluate(poly,x,u)
            if v.contains(0) and isolated.zero_proof(poly,x,u,h,k,v):
                break
        else:
            if all(isolated.possible_collision((*s,(x,u-x))) for s in combinations(fixed,4)):
                candidates.append((x,u,h,k))
    assert len(candidates) == 1352
    return fixed, candidates


def verify_parameter(t, weight_poly, fixed, candidates):
    z = fmpz_poly([0,1])
    factors = fmpz_poly(list(weight_poly))(z*z).factor()[1]
    matches = [f for f,_ in factors if any(root.overlaps(t) for root,_ in roots(tuple(map(int,f.coeffs()))))]
    assert len(matches) == 1
    mod = fmpq_poly(matches[0].coeffs())
    v = fmpq_poly([0,1]) % mod
    g, inv, _ = v.xgcd(mod)
    assert g == 1
    q = 6*t,6/t
    known = [(arb(x),arb(x+y),fmpq_poly([x]),fmpq_poly([x+y])) for x,y in SPECIAL]
    for sign in (-1,1):
        known.append((sign*q[0],sign*(q[0]+q[1]),sign*6*v,sign*6*(v+inv)))
    count = 0
    for x,u,h,k in candidates:
        if all(isolated.possible_collision((*s,(x,u-x),q)) for s in combinations(fixed,3)):
            assert any(same_root(x,h,a,f,mod) and same_root(u,k,b,g,mod) for a,b,f,g in known)
            count += 1
    return count


def main():
    if not __debug__:
        raise RuntimeError("This certificate requires assertions")
    ctx.prec=384
    fixed, candidates=possibilities()
    prohibited=set(curve.BASE)|curve.EXCEPTIONAL|{1/prod(s) for s in combinations(curve.BASE,3)}
    counts=[]
    for w,h in curve.projected_weights():
        r=curve.rational_sqrt(h)
        for sign in (-1,1):
            if r is None or sign*r not in prohibited:
                counts.append(verify_parameter(sign*w.sqrt(),h,fixed,candidates))
    assert len(counts)==34 and max(counts)<=5
    print("全部34个曲线参数均已核验。共同分量外的候选只可能是三个已排除反足点、新点本身或其反足。")


if __name__ == "__main__":
    main()
