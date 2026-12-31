"""固定五锚 B 的全部例外第六点，依赖 python-flint 0.9.0。"""
from itertools import combinations
from fractions import Fraction
from functools import cache

import Erdos827ExceptionalFifth as base
import Erdos827ExceptionalLineProjection as projection

X, Y = base.X, base.Y
R = base.RING
TRIPLES = tuple(combinations(range(5), 3))
GOOD_BASE, RADII = base.check_fixed()
SPECIAL = tuple((-x, -y) for x, y in base.FIXED[:3])


def ray_candidates():
    excluded = base.forbidden()
    groups = {t: projection.collision_factors(t, excluded) for t in TRIPLES}
    for i, j in combinations(range(3), 2):
        r = 3-i-j  # complement in {0,1,2}
        a, b = base.FIXED[r]
        selected = [polys for t, polys in groups.items() if i not in t or j not in t]
        assert len(selected) == 7
        for slope in (0, 1, 7):
            c = a + slope*b
            assert projection.project_groups(selected, slope) == {f"U - {c}", f"U + {c}"}
        possibilities = {(x, u-x) for x in (-a, a) for u in (-a-b, a+b)
                         if x+7*(u-x) in (-a-7*b, a+7*b)}
        assert possibilities == {(a,b),(-a,-b)}


class CollisionData:
    def __init__(self, fixed):
        self.fixed = fixed
        self.n = len(fixed)
        self.points = [tuple(map(R.constant, p)) for p in fixed] + [(X, Y)]

    def dist(self, i, j):
        a, b = self.points[i]
        c, d = self.points[j]
        return (a-c)**2+(b-d)**2

    def area(self, i, j, k):
        (a,b), (c,d), (e,f) = [self.points[t] for t in (i,j,k)]
        return (a-e)*(d-f)-(b-f)*(c-e)

    def circle(self, i,j,k,l):
        return (self.dist(i,l)*self.area(j,k,l) - self.dist(j,l)*self.area(i,k,l)
                + self.dist(k,l)*self.area(i,j,l))

    @cache
    def radius(self, t):
        i,j,k=t
        n=self.dist(i,j)*self.dist(i,k)*self.dist(j,k)
        d=self.area(i,j,k)**2
        common=n.gcd(d)
        return n//common, d//common

    def verify_fixed(self):
        vertices=tuple(range(self.n))
        assert len(set(self.fixed)) == self.n
        assert all(self.area(*t) for t in combinations(vertices,3))
        assert all(self.circle(*t) for t in combinations(vertices,4))
        squares = {}
        for t in combinations(vertices,3):
            n,d = self.radius(t)
            squares[t] = Fraction(int(n.coefficient(0)),int(d.coefficient(0)))
        for t in combinations(vertices,5):
            values=[squares[s] for s in combinations(t,3)]
            assert len(set(values)) < 10
        return [t for t in combinations(vertices,4)
                if len({squares[s] for s in combinations(t,3)}) == 4]

    def equations(self):
        good = self.verify_fixed()
        forbidden = set()
        for n,test in ((1,self.dist),(2,self.area),(3,self.circle)):
            for t in combinations(range(self.n),n):
                forbidden.update(base.factors(test(*t,self.n)))
        groups=[]
        for t in good:
            allowed={}
            for s,w in combinations(combinations((*t,self.n),3),2):
                a,b=self.radius(s)
                c,d=self.radius(w)
                allowed.update(base.factors(a*d-c*b))
            groups.append({k:p for k,p in allowed.items() if k not in forbidden})
        return groups


def hyperbola_candidates():
    for i, j, h in ((0,1,1),(1,2,-1)):
        r=3-i-j
        f=3*X**2+h*2*X*Y-3*Y**2-45*X+45*Y-h*72
        assert tuple(k for k,p in enumerate(base.FIXED) if not f(*p)) == (0,1,2)
        a,b,c = [base.FIXED[k] for k in (i,j,r)]
        twice_center = tuple(u+v for u,v in zip(a,b))
        # Use doubled arguments to keep this check integral.
        cx,cy=twice_center
        assert 6*cx+2*h*cy-90 == 0 and 2*h*cx-6*cy+90 == 0
        candidate = tuple(u-v for u,v in zip(twice_center,c))
        assert not f(*candidate)
        data = CollisionData((*base.FIXED,candidate))
        good = data.verify_fixed()
        assert any(sum(not f(*data.fixed[k]) for k in t) < 3 for t in good)


def main():
    if not __debug__:
        raise RuntimeError("请保留 Python 断言")
    ray_candidates()
    hyperbola_candidates()
    common_counts=[]
    for point in SPECIAL:
        groups=CollisionData((*base.FIXED,point)).equations()
        common=set.intersection(*(set(g) for g in groups))
        # The earlier circle certificate identifies each common factor, including
        # quartics which split into two distinct geometrically real circles.
        circles=base.assemble_circles(RADII,base.forbidden())
        assert common <= set(circles)
        assert sum(circles[g].total_degree()//2 for g in common) == 4
        common_counts.append((len(groups),len(common)))
    for p,q in combinations(SPECIAL,2):
        a,b=(-36//p[0],-36//p[1]),(-36//q[0],-36//q[1])
        assert a in base.FIXED and b in base.FIXED
        data=CollisionData((p,q,a,b))
        assert not data.circle(0,1,2,3)
    print("能使第七点连续变化的第六点恰为", SPECIAL, "（坐标已乘六）。")
    print("这三种选择的（好四子集数，公共有理曲线因子数）分别为",common_counts)
    print("任意两种选择均造成四点共圆。")


if __name__ == "__main__":
    main()
