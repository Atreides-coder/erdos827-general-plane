"""精确分类 P(1/2), P(1), P(2), P(3), P(−3) 的第六点正维纤维。

P(t)=(t,1/t)，未知第六点的坐标为 (X/6,Y/6)。程序在 Q[X,Y] 上分解所有半径碰撞等式，
剔除一般位置禁止的因子。共同的实曲线恰有十五个圆、两条非退化直角双曲线、一条直线。
需要 python-flint 0.9.0。有限孤立候选不在本证书的分类范围内。
"""
from fractions import Fraction
from functools import cache
from itertools import combinations

from flint import fmpz_mpoly_ctx

RING = fmpz_mpoly_ctx.get(("X", "Y"))
X, Y = RING.gens()
FIXED = ((3,12),(6,6),(12,3),(18,2),(-18,-2))
POINTS = [tuple(map(RING.constant,p)) for p in FIXED] + [(X,Y)]
ANCHORS = tuple(range(5))
MOVING = 5


def norm(i, j):
    return sum((a-b)**2 for a,b in zip(POINTS[i],POINTS[j]))


def area(i, j, k):
    (a,b),(c,d),(e,f) = [POINTS[t] for t in (i,j,k)]
    return (a-e)*(d-f) - (b-f)*(c-e)


def circle(i, j, k, l):
    return norm(i,l)*area(j,k,l)-norm(j,l)*area(i,k,l)+norm(k,l)*area(i,j,l)


@cache
def radius(triangle):
    i,j,k = triangle
    numerator = norm(i,j)*norm(i,k)*norm(j,k)
    denominator = area(i,j,k)**2
    common = numerator.gcd(denominator)
    return numerator // common, denominator // common


def factors(p):
    assert p
    result = {}
    for f,_ in p.factor()[1]:
        f = f // (f.content() if f.leading_coefficient() > 0 else -f.content())
        result[str(f)] = f
    return result


def check_fixed():
    assert all(area(*t) for t in combinations(ANCHORS,3))
    assert all(circle(*t) for t in combinations(ANCHORS,4))
    good = []
    for four in combinations(ANCHORS,4):
        values = []
        for t in combinations(four,3):
            n,d = radius(t)
            values.append(Fraction(int(n.coefficient(0)),int(d.coefficient(0)))/36)
        if len(set(values)) == 4:
            good.append(four)
            assert values == [Fraction(25,2),Fraction(325,18),Fraction(481,18),Fraction(925,18)]
    assert good == [(0,1,2,3),(0,1,2,4)]
    return good, [Fraction(25,2),Fraction(325,18),Fraction(481,18),Fraction(925,18)]


def forbidden():
    result = {}
    for count,condition in ((1,norm),(2,area),(3,circle)):
        for subset in combinations(ANCHORS,count):
            result.update(factors(condition(*subset,MOVING)))
    return set(result)


def alternatives(four, excluded):
    result = {}
    for t,u in combinations(combinations((*four,MOVING),3),2):
        n,d = radius(t)
        m,e = radius(u)
        result.update(factors(n*e-m*d))
    return {name:f for name,f in result.items() if name not in excluded}


def assemble_circles(radii, excluded):
    result = {}
    for i,j in combinations((0,1,2),2):
        for r in radii:
            # r is 4R² in original coordinates; length scale is six here.
            scaled = 36*r
            assert scaled > int(norm(i,j).coefficient(0))
            # Exactly two distinct real circles of this radius pass through i,j.
            equation = (scaled.denominator*norm(i,j)*norm(i,MOVING)*norm(j,MOVING)
                        - scaled.numerator*area(i,j,MOVING)**2)
            result.update(factors(equation))
    return {name:f for name,f in result.items() if name not in excluded}


def determinant3(M):
    (a,b,c),(d,e,f),(g,h,i)=M
    return a*(e*i-f*h)-b*(d*i-f*g)+c*(d*h-e*g)


def main():
    if not __debug__:
        raise RuntimeError("请保留 Python 断言，不要使用 -O")
    good, radii = check_fixed()
    excluded = forbidden()
    left,right = [alternatives(t,excluded) for t in good]
    common = set(left) & set(right)
    assert (len(left),len(right),len(common)) == (38,38,14)
    circles = assemble_circles(radii,excluded)
    assert set(circles) <= common
    degrees = sorted(f.total_degree() for f in circles.values())
    assert degrees == [2]*7+[4]*4
    # A rational irreducible quadratic gives one circle. A rational irreducible
    # quartic here is the product of the two distinct real circle equations.
    line = X-Y
    first = 3*X**2+2*X*Y-45*X-3*Y**2+45*Y-72
    second = 3*X**2-2*X*Y-45*X-3*Y**2+45*Y+72
    assert common-set(circles) == {str(line),str(first),str(second)}
    # Matrices are twice the symmetric matrices of the homogenised conics.
    for middle,constant in [(2,-72),(-2,72)]:
        M=((6,middle,-45),(middle,-6,45),(-45,45,2*constant))
        assert determinant3(M) != 0
    print("好四点 2 组；每组 38 个容许因子；14 个公共有理不可约因子。")
    print("全部实一维成分：15 个圆、2 条非退化直角双曲线、直线 X=Y。")


if __name__ == "__main__":
    main()
