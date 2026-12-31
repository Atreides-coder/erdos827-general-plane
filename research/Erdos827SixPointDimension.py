"""Certify one regular starting configuration for the nine-dimensional family of bad sextuples.

The centres on the x-axis have abscissas 0, 3/10, 8/10, 14/10.
The family proof then varies all eight centre coordinates and the common
radius independently. Run with python-flint (tested with 0.9.0).
"""
from itertools import combinations
from flint import arb, ctx, fmpq


def area(a, b, c):
    return (a[0]-c[0])*(b[1]-c[1]) - (a[1]-c[1])*(b[0]-c[0])


def distance_sq(a, b):
    return (a[0]-b[0])**2 + (a[1]-b[1])**2


def incircle(a, b, c, d):
    return (distance_sq(a,d)*area(b,c,d) - distance_sq(b,d)*area(a,c,d)
            + distance_sq(c,d)*area(a,b,d))


def score(a, b, c):
    return distance_sq(a,b)*distance_sq(a,c)*distance_sq(b,c)/area(a,b,c)**2


def main():
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    ctx.prec = 96
    centers = [arb(fmpq(x,10)) for x in (0,3,8,14)]
    points = []
    for a,b in combinations(centers,2):
        h = 1-((a-b)/2)**2
        assert h > 0
        points.append(((a+b)/2,h.sqrt()))
    assert all(abs(area(*t)) > fmpq(1,200) for t in combinations(points,3))
    assert all(abs(incircle(*t)) > fmpq(3,1000) for t in combinations(points,4))
    values = [score(*t) for t in combinations(points[:4],3)]
    assert all(not x.overlaps(y) for x,y in combinations(values,2))
    print("Six points in general position, four of them a rainbow anchor; all circle pairs transverse.")


if __name__ == "__main__":
    main()
