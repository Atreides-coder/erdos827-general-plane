"""精确排除 B 加三种例外第六点后再补至十三点。需 python-flint 0.9.0。"""
from fractions import Fraction
from math import prod
from bisect import bisect_left
from itertools import combinations

from flint import arb, ctx, fmpz_poly

from Erdos827ExceptionalSixth import CollisionData, SPECIAL, X, Y, base, projection


def projection_polynomials(groups, slope):
    """消去 V；返回覆盖所有容许孤立点的 U 坐标的不可约整数多项式。"""
    U, V = projection.U, projection.V
    transforms = {}
    for group in groups:
        for name, f in group.items():
            if name not in transforms:
                transforms[name] = sum(int(c)*(U-slope*V)**i*V**j for (i,j),c in f.terms())
    possible = set()
    for name in groups[0]:
        projected_groups = []
        for other in groups[1:]:
            if name in other:  # 此组也可整条使用当前曲线，不能加投影约束
                continue
            roots = set()
            for alt in other:
                res = transforms[name].resultant(transforms[alt],1)
                if not res:
                    break
                coefs = [0]*(1+res.degrees()[0])
                for (i,j), c in res.terms():
                    assert j == 0
                    coefs[i] = int(c)
                for h, _ in fmpz_poly(coefs).factor()[1]:
                    roots.add(tuple(map(int,h.coeffs())))
            else:
                projected_groups.append(roots)
        assert projected_groups
        possible.update(set.intersection(*projected_groups))
    return possible


def real_roots(polynomials):
    result=[]
    for h in sorted(polynomials):
        roots=fmpz_poly(list(h)).complex_roots()
        assert sum(m for _,m in roots) == len(h)-1
        for z,_ in roots:
            if z.imag.is_zero():
                result.append((z.real,h))
            else:
                assert not z.imag.contains(0)
    return result


def projection_boxes(groups):
    x,u,v = [real_roots(projection_polynomials(groups,s)) for s in (0,1,7)]
    # Strict certified separation verifies the approximate key used only to sort.
    vballs = sorted((z for z,_ in v),key=float)
    assert all(a.upper()<b.lower() for a,b in zip(vballs,vballs[1:]))
    upper = [b.upper() for b in vballs]
    result=[]
    for xball,h in x:
        for uball,k in u:
            vball=7*uball-6*xball
            index=bisect_left(upper,vball.lower())
            if index<len(upper) and vball.overlaps(vballs[index]):
                result.append((xball,uball,h,k))
    return result


def evaluate(poly,x,u):
    return sum((int(c)*x**i*u**j for (i,j),c in poly.terms()),arb(0))


def cauchy_bound(h):
    a=abs(h[-1])
    return 1+max((abs(c)+a-1)//a for c in h[:-1])


def zero_proof(poly,x,u,h,k,value):
    """范数下界：代数整数非零时，其有理数域范数的绝对值至少为一。"""
    dx,du=poly.degrees()
    scale=abs(h[-1])**dx*abs(k[-1])**du
    rx,ru=cauchy_bound(h),cauchy_bound(k)
    bound=scale*sum(abs(int(c))*rx**i*ru**j for (i,j),c in poly.terms())
    degree=(len(h)-1)*(len(k)-1)
    assert bound >= 1
    return value.abs_upper()*scale*bound**(degree-1) < 1


def general_position_tests(data):
    tests=[]
    for n,fn in ((1,data.dist),(2,data.area),(3,data.circle)):
        for subset in combinations(range(data.n),n):
            poly=fn(*subset,data.n)
            # The isolated-coordinate polynomials are for x and u=x+y.
            tests.append(sum(c*X**i*(Y-X)**j for (i,j),c in poly.terms()))
    return tests


def area(a,b,c):
    return (a[0]-c[0])*(b[1]-c[1])-(b[0]-c[0])*(a[1]-c[1])


def norm(a,b):
    return (a[0]-b[0])**2+(a[1]-b[1])**2


def radius_fraction(a,b,c):
    return norm(a,b)*norm(a,c)*norm(b,c),area(a,b,c)**2


def possible_collision(five):
    ratios=[radius_fraction(*t) for t in combinations(five,3)]
    return any((a*d-b*c).contains(0) for (a,b),(c,d) in combinations(ratios,2))


def verify_six(sixth, circle_count, max_degree):
    data=CollisionData((*base.FIXED,sixth))
    groups=data.equations()
    common=set.intersection(*(set(g) for g in groups))
    circles=base.assemble_circles(base.check_fixed()[1],base.forbidden())
    assert common<=set(circles) and sum(circles[g].total_degree()//2 for g in common)==circle_count
    remaining=[{k:f for k,f in g.items() if k not in common} for g in groups]
    boxes=projection_boxes(remaining)
    tests=general_position_tests(data)
    fixed=tuple(tuple(map(arb,p)) for p in data.fixed)
    candidates=[]
    excluded=0
    for x,u,h,k in boxes:
        for poly in tests:
            value=evaluate(poly,x,u)
            if value.contains(0) and zero_proof(poly,x,u,h,k,value):
                excluded+=1
                break
        else:
            point=x,u-x
            if all(possible_collision((*t,point)) for t in combinations(fixed,4)):
                if not circle_count:
                    assert len(h) == len(k) == 2
                    a, b = Fraction(-h[0], h[1]), Fraction(-k[0], k[1])
                    assert (a, b-a) in (*SPECIAL, (-sixth[0], -sixth[1]))
                candidates.append(point)
    neighbors=[set() for _ in candidates]
    for i,j in combinations(range(len(candidates)),2):
        p,q=candidates[i],candidates[j]
        if all(possible_collision((*t,p,q)) for t in combinations(fixed,3)):
            neighbors[i].add(j)
            neighbors[j].add(i)
    assert max(map(len,neighbors)) <= max_degree
    edges=sum(map(len,neighbors))//2
    print(sixth,"三向投影交叠",len(boxes),"精确排除退化",excluded,"孤立候选",len(candidates),
          "相容图边数",edges,"最大度",max(map(len,neighbors)),flush=True)
    return len(candidates),edges


def main():
    if not __debug__:
        raise RuntimeError("请启用 Python 断言")
    ctx.prec=384
    assert [verify_six(sixth, 4, 1) for sixth in SPECIAL] == [(375,17),(277,13),(374,18)]
    print("四个圆每个至多添一点，孤立候选至多共取两个；六锚至多补到十二点。")
    for sixth in ((36, 1), (-36, -1), (9, 4), (-9, -4)):
        assert verify_six(sixth, 0, 3) == (4, 6)
        # All four candidate positions are on xy=1 in the unscaled plane.
        from Erdos827ExceptionalBaseOnCurve import BASE, score
        t = Fraction(sixth[0], 6)
        allowed = (-BASE[0], -BASE[1], -BASE[2], -t)
        count = 0
        for pair in combinations(allowed, 2):
            params = BASE + (t,) + pair
            if all(prod(four) != 1 for four in combinations(params, 4)) and all(
                len({score(*(v*v for v in tr)) for tr in combinations(five,3)}) < 10
                for five in combinations(params,5)):
                count += 1
        assert count > 0
    print("四种普通有理曲线点各只剩原曲线上的四个候选；配合曲线计数，每种六锚的全平面最优值均为八。")


if __name__=="__main__":
    main()
