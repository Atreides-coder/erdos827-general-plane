"""Eliminate the last two active hits in the three-common-singleton four-cycle.
Run twice with argv[1] = 1, -1. Keep assertions on. python-flint 0.9.0.
"""
from functools import reduce
import sys
from Erdos827JointCFGeometry import (
    k, j, p, q, eps, Q, c, Cw, e, Ew, s, A, B0, C, strip,
    algcd, qrest, qqcls, norm, xcc, info, sample
)

assert __debug__ and eps in (1,-1)


def common_denominator(arr):
    den = reduce(lambda x,y: x*(y//x.gcd(y)), (z.den for z in arr))
    co = [[xi*(den//z.den) for xi in z.x] for z in arr]
    common = algcd(sum(co, []))
    assert common
    return [Q([xi//common for xi in row]) for row in co], strip(common)


def mixed(center):
    Y = (c-e)*(Cw-Ew)
    if center == 0:
        gc = (c-k*p)*Q(p,k)
        ge = (e-k*q)*Q(q,k)
        W = 2-gc*(Ew-Q(k,q))*Q(1,q*k)-ge*(Cw-Q(k,p))*Q(1,p*k)
    else:
        gc = (c-1-j*p)*Q(p,j)
        ge = (e-1-eps*j*q)*Q(q,eps*j)
        W = 2-gc*(Ew-1-Q(eps*j,q))*Q(1,q*eps*j)-ge*(Cw-1-Q(j,p))*Q(1,p*j)
    return Y, W


def check(center):
    # Polynomials in a common squared radius, ordered from degree two to zero.
    active = [Q(xi) for xi in qqcls()[0]]
    Y, W = mixed(center)
    corner, drop = common_denominator([
        W*W.conj(1), -Y*W.conj(1)-W*Y.conj(1), Y*Y.conj(1)])
    assert drop.is_constant()
    assert all(not any(z.x[i] for i in (1,3,4,5,6,7)) for z in corner)
    x0,x1,x2 = active
    y0,y1,y2 = corner
    mid = x0*y2-x2*y0
    resultant = mid*mid-(x0*y1-x1*y0)*(x1*y2-x2*y1)
    (reduced,), carry = common_denominator([resultant])
    assert not any(reduced.x[i] for i in (1,3,4,5,6,7))
    # Common factors of the two resultant coefficients must not be lost.
    for fac, mult in carry.factor()[1]:
        assert any(fac == cc for cc, _ in norm(xcc()))
        print(eps,center,"CC",*info(fac),mult,flush=True)
    # The last sign change exchanges e and f.  The other sign choices
    # were already taken into account by the two quadratics.
    pol = strip(reduced.x[0]**2 - s*reduced.x[2]**2)
    assert pol and not pol.is_constant()
    H = A*(e-Ew) + B0*e*(e-1) + C*Ew*(Ew-1)
    forbidden = [v0 for v0, _ in norm(H)]
    print(eps,center,"after stripping",*info(pol),flush=True)
    factors = pol.factor()[1]
    assert factors
    for fac, mult in sorted(factors,key=lambda pair:info(pair[0])):
        if any(fac == hyp for hyp in forbidden):
            print(eps,center,"extra endpoint",*info(fac),mult,flush=True)
            continue
        tup, rows = sample(fac,eps)
        assert [v0[0] for v0 in rows] == [10,10]
        print(eps,center,"test",*info(fac),mult,tup,rows,flush=True)


if __name__ == "__main__":
    for index in (map(int,sys.argv[2:]) if len(sys.argv)>2 else (0,1)):
        assert index in (0,1)
        check(index)

