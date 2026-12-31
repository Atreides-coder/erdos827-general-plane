"""固定四锚后，分类使第六点可在 X=Y 上连续移动的第五点。

四锚为 (3,12), (6,6), (12,3), (18,2)，长度单位是原 xy=1 坐标的六倍。
从四锚数据计算三个结式投影。最后检验留下的点和整条活动直线。
运行需要 python-flint，且应保留断言。
"""
from itertools import combinations

from flint import fmpz_mpoly_ctx

import Erdos827ExceptionalFifth as geometry

ANCHORS = (0, 1, 2, 3)
TRIPLES = ((0, 1, 3), (1, 2, 3), (0, 2, 3))
MOVING = geometry.MOVING
PROJECTION_RING = fmpz_mpoly_ctx.get(("U", "V"))
U, V = PROJECTION_RING.gens()


def collision_factors(triple, excluded):
    possible = {}
    triangles = combinations((*triple, MOVING), 3)
    for first, second in combinations(triangles, 2):
        a, b = geometry.radius(first)
        c, d = geometry.radius(second)
        possible.update(geometry.factors(a * d - c * b))
    return [f for name, f in possible.items() if name not in excluded]


def project_groups(groups, slope):
    # U = X + slope*Y, V = Y. Simultaneous roots project to roots of
    # every nonzero pairwise resultant for their chosen collision witnesses.
    def substitute(f):
        return sum(int(c) * (U - slope * V) ** i * V ** j for (i, j), c in f.terms())

    transformed = [[substitute(f) for f in group] for group in groups]
    possible = set()
    for f in transformed[0]:
        projected = []
        for group in transformed[1:]:
            roots = set()
            for g in group:
                resultant = f.resultant(g, 1)
                if not resultant:
                    break  # This choice permits an unrestricted projection.
                roots.update(str(h) for h, _ in resultant.factor()[1])
            else:
                projected.append(roots)
        assert projected, "A common component requires a separate argument"
        possible.update(set.intersection(*projected))
    return possible


def main():
    if not __debug__:
        raise RuntimeError("本证书需要启用 Python 断言")
    # These are all isosceles triples, identifying every possible support line.
    isosceles = {(i, j, k) for i, j in combinations(ANCHORS, 2)
                 for k in set(ANCHORS) - {i, j} if geometry.norm(i, k) == geometry.norm(j, k)}
    assert isosceles == {(0, 2, 1)}
    excluded = set()
    for n, fn in ((1, geometry.norm), (2, geometry.area), (3, geometry.circle)):
        for subset in combinations(ANCHORS, n):
            excluded.update(geometry.factors(fn(*subset, MOVING)))
    groups = [collision_factors(triple, excluded) for triple in TRIPLES]
    assert [len(group) for group in groups] == [6, 6, 6]
    for slope, bound in ((0, 18), (1, 20), (7, 32)):
        assert project_groups(groups, slope) == {f"U + {bound}", f"U - {bound}"}
    points = {(x, u - x) for x in (-18, 18) for u in (-20, 20)
              if x + 7 * (u - x) in (-32, 32)}
    assert points == {(-18, -2), (18, 2)}
    points.difference_update(geometry.FIXED[i] for i in ANCHORS)
    assert points == {(-18, -2)}
    assert geometry.FIXED[4] == (-18, -2)
    good, _ = geometry.check_fixed()
    for four in good:
        allowed = geometry.alternatives(four, geometry.forbidden())
        assert str(geometry.X - geometry.Y) in allowed
    print("三个投影 X、X+Y、X+7Y 分别给出 ±18、±20、±32。")
    print("去掉旧锚且回代后，唯一可让第六点沿整段对称轴变化的第五点为 (-18,-2)/6。")


if __name__ == "__main__":
    main()
