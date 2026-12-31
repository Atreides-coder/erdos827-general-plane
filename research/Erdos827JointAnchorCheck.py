"""Independent nine-point bounds and a twelve-point exact control."""
from itertools import combinations as choose, product
from math import comb
from collections import Counter
from Erdos827TwelvePointIVT import main as verify_intervals

if not __debug__:
    raise RuntimeError("Run without -O")


def partitions(n, k):
    if n == 0:
        yield ()
    for a in range(1, min(n, k) + 1):
        for t in partitions(n - a, a):
            yield (a,) + t


def group_cost(d):
    return (min(4 * comb(d, 2), comb(d, 2) + 3 * (9 - d))
            + 3 * (d // 3) + comb(d % 3, 2))


def all_groups(c):
    def cost(t):
        return sum(map(group_cost, t)) + sum(a*b for a, b in choose(t, 2))
    return max(cost(t) for t in partitions(c, c))


def point_bound(b, h, special, alpha2, beta):
    # Twice the local contribution. alpha2 = 2*alpha.
    values = []
    for t, quadratic, m in product(range(b+1), (False, True), range(3)):
        if t > 0 and b > 1 + int(quadratic):
            continue
        if special:
            if not quadratic or m != 2:
                continue
            g = 7
        elif quadratic:
            g = 7 - (m == 2)
        else:
            if m > 1:
                continue
            g = 8 - int(bool(t or m))
        loss = max(0, h-5) if special and b == 2 else 0
        adj = int(b == 2 and t > 0)
        values.append(2*(4*m + 6*g - 3*loss + 7*t - 4*adj
                         - beta*(2*adj - b + t)) + alpha2*(m-b))
    return max(values)


def check_nine():
    for t in partitions(8, 4):
        k, ell = t.count(3), t.count(4)
        q = 8 - len(t)
        assert 4 * (comb(q, 2) - k - 3*ell) <= 6*q + k
    for h, alpha2, beta in ((5, 2, 1), (6, -1, 1), (7, -4, 0)):
        for special in [False, True]:
            print("Twice the local score", h, special, [
                point_bound(b,h,special,alpha2,beta) for b in range(5)])
    bounds = []
    for c in range(10):
        u = 9-c
        scores = []
        for h in range(u+1):
            if c or h < 6:
                alpha2, beta = 2, 1
            elif h == 6:
                alpha2, beta = -1, 1
            else:
                alpha2, beta = -4, 0

            def cost(special):
                return max(point_bound(b,h,special,alpha2,beta) for b in range(5))
            scores.append(h*cost(True) + (u-h)*cost(False)
                          + 6*c*u + 12*all_groups(c))
        bounds.append(max(scores))
    print("Upper bounds for 8W by stable count", bounds)
    assert max(bounds) == 1005 < 8*comb(9,5)


def check_twelve():
    verify_intervals()
    # Labels 2*i and 2*i+1 have the same squared parameter, with index i.
    vertices = tuple(range(12))
    pasch = {(0,2,4), (0,3,5), (1,2,3), (1,4,5)}

    def code(face):
        magnitudes = tuple(i//2 for i in face)
        return 'K' if magnitudes in pasch else magnitudes

    witnesses = Counter()
    for w in choose(vertices, 5):
        matches = [(a,b) for a,b in choose(choose(w,3),2) if code(a)==code(b)]
        assert matches
        witnesses['shared edge' if any(len(set(a)&set(b))==2 for a,b in matches)
                  else 'five labels'] += 1
    assert sum(witnesses.values()) == 792
    print("Certified five-set coverage", dict(witnesses))
    # Mark completeness follows from the product exclusions in verify_intervals.
    distribution = Counter()
    tests = 0
    for K in choose(vertices,7):
        s = set(K)
        pairs = [i for i in K if i%2 == 0 and i+1 in s]
        marks = [(a,a+1,i,j) for a in pairs
                 for i,j in choose(sorted(s-{a,a+1}), 2)]
        distribution[len(marks)] += 1
        if len(marks) != 10:
            continue
        for x in set(vertices)-s:
            assert (x^1) in s
            obs = list(choose(sorted(s-{x^1}),2))
            assert len(obs) == 15 and set(obs[0]) & set(obs[1])
            assert len([i for i in s if i//2 != pairs[0]//2]) == 5
            tests += 1
    print("Seven-anchor mark distribution", dict(sorted(distribution.items())))
    print("Minimum-mark anchor / external label pairs", tests)
    assert distribution == {10:192,20:480,30:120}
    assert tests == 960


def check_binary_example():
    # Exact root brackets from the four binary label example.
    from fractions import Fraction as F
    def S(x):
        return x + F(1, x)
    def radius(x, y, z):
        return 10*(S(x)+S(y)+S(z)+S(x*y*z))
    data = [(2,3,4,5,656,5537,120), (2,4,3,5,377,2059,60),
            (2,5,3,4,235,1057,40), (3,2,4,5,954,2009,30)]
    bounds = []
    for a,b,c,d,start,num,den in data:
        lo,hi = F(start,100),F(start+1,100)
        rhs = S(c)+S(d)+S(a*c*d)-S(b)
        assert F(num,den)==rhs
        assert S(lo)+S(a*b*lo) < rhs < S(hi)+S(a*b*hi)
        assert all(hi < x or x < lo for x in (2,3,4,5))
        assert all(hi < x or y < lo for x,y in bounds)
        bounds.append((lo,hi))
    bounds.append((F(2),F(2)))
    rows = [('124',270,273),('024',428,431),('234',597,601),
            ('014',627,630),('012',716,722),('134',881,885),
            ('123',1009,1017),('034',1440,1444),
            ('023',1662,1673),('013',2563,2576)]
    last=0
    assert {tuple(map(int,r[0])) for r in rows} == set(choose(range(5),3))
    for face,low,up in rows:
        L,H = [radius(*(bounds[int(i)][end] for i in face)) for end in (0,1)]
        assert last < low < L < H < up, (face, L, H)
        last=up
    print("Four binary example brackets and ten disjoint intervals verified.")


if __name__ == '__main__':
    check_nine()
    check_twelve()
    check_binary_example()
