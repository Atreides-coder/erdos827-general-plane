"""Exact rational check of the seven-anchor deletion weights. No dependencies."""
from fractions import Fraction as F
from math import comb


def choose(n, k):
    return comb(n, k) if 0 <= k <= n else 0


def counts(big, small):
    """big: whole pairs, represented once, exceptional singleton, unrestricted outside."""
    r, s, t, u = big
    a, b, c, d = small
    return (choose(t, c) * choose(u, d) * choose(r, a)
            * sum(choose(r-a, k) * 2**k * choose(s, b-k) for k in range(b+1)))


def size(q):
    a, b, c, d = q
    return 2*a+b+c+d


def bound(t):
    # Recursive ceiling. If k-subsets at the minimum force their (k-1)-children
    # all tight, one exceptional k-subset in a (k+1)-subset is impossible.
    low = {7: t}
    for n in range(8, 14):
        v = (n*low[n-1]+n-5)//(n-4)
        if (n >= 9 and (n-4)*v == n*low[n-1]+1
                and (n-5)*low[n-1] == (n-1)*low[n-2]):
            v += 1
        low[n] = v
    return low


def prove(singletons, weights):
    all_points = (4, 0, singletons, 5-singletons)
    small = [(a, b, c, 4-2*a-b-c) for a in range(2)
             for b in range(4) for c in range(singletons+1)
             if 0 < 4-2*a-b-c and counts(all_points, (a,b,c,4-2*a-b-c))]
    for p in small:
        coeff = sum(w * counts(q, p) for q,w in weights)
        total = counts(all_points, p)
        assert coeff <= total
        print('support', p, 'coefficient', coeff, 'available', total)
    low = bound(18)
    interior = 4*choose(6+singletons, 2)
    val = F(interior)
    for q,w in weights:
        assert w > 0 and counts(all_points, q)
        rhs = low[size(q)] - q[0]*choose(size(q)-q[3]-2, 2)
        val += w * rhs
        print('subset', q, 'weight', w, 'rhs', rhs)
    print('global bound', val)
    return val


if __name__ == '__main__':
    for t in (17,18,19):
        print('minimum', t, list(bound(t).values()))
    assert prove(1, [
        ((0,3,0,4), F(1237,1392)), ((1,1,1,3), F(223,116)),
        ((1,3,0,2), F(23,580)), ((1,3,1,1), F(1139,348)),
        ((2,1,0,2), F(3977,1160)), ((1,3,1,3), F(2)),
        ((2,2,0,3), F(74,87)), ((2,2,1,4), F(9,464)),
    ]) == F(55478,145)
    assert prove(0, [
        ((0,3,0,4), F(5)), ((1,3,0,2), F(10)), ((2,0,0,3), F(5))
    ]) == 380
