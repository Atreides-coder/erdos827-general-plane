"""An explicit seven-point planar obstruction with no general-position eighth point.

Coordinates are in the basis (1, omega), omega^2 + omega + 1 = 0.
All tests, including elimination of the unknown eighth point, are exact.
Requires python-flint 0.9.0.
"""
from functools import cache
from itertools import combinations

from Erdos827EquilateralSpiral import (
    A, B, ONE, ZERO, RING, det, irreducible_factors, norm, rotate, subtract, univariate,
)

# 0 is the centre, 1,2,3 and 4,5,6 the two equilateral orbits. Label 7 is free.
POINTS = [(ZERO, ZERO)]
for z in ((ONE, ZERO), (RING.constant(4), ONE)):
    POINTS.extend((z, rotate(z), rotate(rotate(z))))
POINTS.append((A, B))
WINDOWS = (
    (0, 1, 2, 5), (0, 1, 2, 6), (0, 1, 4, 5), (0, 1, 4, 6),
    (0, 1, 5, 6), (0, 2, 4, 5), (0, 2, 4, 6), (1, 2, 3, 4),
)


@cache
def squared_distance(i, j):
    return norm(subtract(POINTS[i], POINTS[j]))


@cache
def area(i, j, k):
    return det(subtract(POINTS[i], POINTS[k]), subtract(POINTS[j], POINTS[k]))


def cocircular(i, j, k, l):
    return (squared_distance(i, l)*area(j, k, l) - squared_distance(j, l)*area(i, k, l)
            + squared_distance(k, l)*area(i, j, l))


@cache
def radius_ratio(triple):
    i, j, k = triple
    return squared_distance(i,j)*squared_distance(i,k)*squared_distance(j,k), area(i,j,k)**2


def equality(left, right):
    n, d = radius_ratio(left)
    m, e = radius_ratio(right)
    return n*e - m*d


def main():
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    forbidden = set()
    for count, test in ((2, squared_distance), (3, area), (4, cocircular)):
        for subset in combinations(range(8), count):
            polynomial = test(*subset)
            assert polynomial, subset
            forbidden.update(name for name, _ in irreducible_factors(polynomial))
    for five in combinations(range(7),5):
        assert any(not equality(x,y) for x,y in combinations(combinations(five,3),2)), five

    groups = []
    polynomials = {}
    for four in WINDOWS:
        group = set()
        for x,y in combinations(combinations((*four,7),3),2):
            polynomial = equality(x,y)
            assert polynomial
            for name, factor in irreducible_factors(polynomial):
                if name not in forbidden:
                    polynomials[name] = factor
                    group.add(name)
        groups.append(group)
    moved = {name:p.compose(A+17*B,B) for name,p in polynomials.items()}
    assert all(p.degrees()[1] == p.total_degree() for p in moved.values())
    first = min(groups,key=len)
    others = sorted((g for g in groups if g is not first),key=lambda g:len(first & g))
    for name in sorted(first):
        candidates = None
        for g in others:
            if name in g:
                continue
            surviving = {}
            for other in sorted(g):
                res = univariate(moved[name].resultant(moved[other],1),0)
                assert res
                if candidates is None:
                    surviving.update((str(h),h) for h,_ in res.factor()[1])
                else:
                    surviving.update((k,h) for k,h in candidates.items() if k not in surviving and not res % h)
            candidates = surviving
            if not candidates:
                break
        assert candidates == {}, name
    print("Seven points in general position; all 21 five-subsets are bad.")
    print("Eight four-point windows exclude every general-position eighth point.")


if __name__ == "__main__":
    main()
