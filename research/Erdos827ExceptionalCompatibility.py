"""Check how many of the 15 exceptional fifths can coexist for the fixed four anchors.

Exact integer calculations in Cartesian coordinates scaled by six. The lists
of exceptional fifths are read from the independent elimination certificates.
"""
from fractions import Fraction
from functools import cache
from itertools import combinations
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
BASE = ((3, 12), (6, 6), (12, 3), (18, 2))


def points_in(filename, row_key):
    data = json.loads((ROOT / filename).read_text())
    return {tuple(Fraction(c) * 6 for c in row["point"]) for row in data[row_key]}


def compute():
    extra = sorted(points_in("Erdos827ExceptionalHyperbolaProjection.json", "fifths"))
    assert len(extra) == 15
    assert points_in("Erdos827ExceptionalCircleProjection.json", "circle_fibers") <= set(extra)
    assert (-18, -2) in extra
    assert all(c.denominator == 1 for p in extra for c in p)
    pts = BASE + tuple(tuple(map(int, p)) for p in extra)

    @cache
    def norm(i, j):
        return sum((x-y)**2 for x,y in zip(pts[i], pts[j]))

    @cache
    def area(i, j, k):
        (a,b),(c,d),(x,y) = pts[i],pts[j],pts[k]
        return (a-x)*(d-y) - (b-y)*(c-x)

    @cache
    def score(i, j, k):
        return Fraction(area(i,j,k)**2, norm(i,j)*norm(i,k)*norm(j,k))

    @cache
    def viable(ids):
        if len(ids) < 3:
            return True
        if not all(viable(ids[:k] + ids[k+1:]) for k in range(len(ids))):
            return False
        if len(ids) == 3:
            return bool(area(*ids))
        if len(ids) == 4:
            i,j,k,l = ids
            return norm(i,l)*area(j,k,l)-norm(j,l)*area(i,k,l)+norm(k,l)*area(i,j,l) != 0
        if len(ids) == 5:
            return len({score(*t) for t in combinations(ids, 3)}) < 10
        return True

    current = [tuple(range(4))]
    counts = []
    while current:
        counts.append(len(current))
        last = current
        current = [ids+(i,) for ids in current for i in range(ids[-1]+1, len(pts))
                   if viable(ids+(i,))]
    return counts, [[pts[i] for i in ids[4:]] for ids in last]


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("This certificate requires Python assertions")
    counts, pairs = compute()
    assert counts == [1, 15, 40]
    assert len(pairs) == 40
    print("固定四锚，加零、一、二个例外点的坏构型分别有 1、15、40 个；加三个或更多为零。")
