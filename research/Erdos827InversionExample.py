"""Rational local test of both mixed-core alternatives. No global counterexample.
Run with Python >= 3.10 and assertions enabled. All coordinates, squared radii,
and determinants are exact. See Erdos827-反演同心圆的联合正控.md.
"""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations as C
from math import comb

if not __debug__:
    raise RuntimeError("Enable assertions")

O = (F(0), F(0))
# (x numerator, y numerator, common denominator)
DATA = [(0,0,1),(-56,-32,65),(-16,-64,85),(-4,-2,5),(-4,-22,25),
        (70,28,145),(22,-4,25),(64,8,65),(64,-8,65),
        (9,-32,65),(-43,-6,65),(1,-98,85),(-11,-84,85)]
P = [(F(a,c),F(b,c)) for a,b,c in DATA]


def unit(t):
    t=F(t)
    return ((1-t*t)/(1+t*t), 2*t/(1+t*t))


def sq(a,b=O):
    return sum((x-y)**2 for x,y in zip(a,b))


def inverse(x):
    return tuple(t/sq(x) for t in x)


def grid(a,b,c,d):
    # The four nonparallel intersections of two pairs of lines.
    for i in (a,b):
        for j in (c,d):
            u,v=unit(i)
            w,z=unit(j)
            det=u*z-v*w
            assert det and u*u+v*v==w*w+z*z==1
            x,y=(z-v/2)/det,(u/2-w)/det
            assert u*x+v*y==1 and w*x+z*y==F(1,2)
            yield inverse((x,y))


def branch(p,a,b,c):
    center=tuple(x+y/2 for x,y in zip(p,unit(a)))
    for t in (b,c):
        q=tuple(x+y/2 for x,y in zip(center,unit(t)))
        assert sq(p,center)==sq(q,center)==F(1,4)
        yield q


def area(a,b,c):
    x,y=P[a]
    u,v=P[b]
    w,z=P[c]
    return (u-x)*(z-y)-(v-y)*(w-x)


def cyclic(a,b,c,d):
    # Translate d to the origin and expand the 3x3 incircle determinant.
    return (sq(P[a],P[d])*area(d,b,c) + sq(P[b],P[d])*area(d,c,a)
            + sq(P[c],P[d])*area(d,a,b))


def radius2(a,b,c):
    return sq(P[a],P[b])*sq(P[b],P[c])*sq(P[c],P[a])/(4*area(a,b,c)**2)


def check(n):
    V=range(n)
    assert len(set(P[:n]))==n
    assert all(area(*t) for t in C(V,3))
    assert all(cyclic(*w) for w in C(V,4))
    R={t:radius2(*t) for t in C(V,3)}
    classes=defaultdict(list)
    for t,x in R.items():
        classes[x].append(t)
    repeated={x:L for x,L in classes.items() if len(L)>1}
    expected={F(1,4):[(0,1,2),(0,3,4),(0,5,6),(0,7,8)],
              F(1):[(0,1,3),(0,2,4),(0,5,7),(0,6,8)]}
    if n==13:
        expected[F(1,4)]+=[(1,9,10),(2,11,12)]
    assert repeated==expected
    assert all(len(set(a)&set(b))<2 for L in repeated.values() for a,b in C(L,2))
    # Even disconnected quadruples in each class need at least nine points.
    assert min(len(set().union(*U)) for L in repeated.values() for U in C(L,4))==9
    print(f'n={n} GP pass: {comb(n,3)} triples, {comb(n,4)} quadruples')
    print(f'{len(R)} triangles, {len(classes)} distinct radii, zero marked quadruples')
    for r,L in repeated.items():
        print(f'R^2={r}:',*L)
    hits={w:[(a,b) for a,b in C(C(w,3),2) if R[a]==R[b]] for w in C(V,5)}
    hist=Counter(len(z) for z in hits.values())
    assert hist==({0:116,1:8,2:2} if n==9 else {0:1275,1:10,2:2})
    assert len(hits)==comb(n,5)
    print('five-sets by number of collisions:',sorted(hist.items()))
    for w,z in hits.items():
        if z:
            assert all(len(set(a)&set(b))==1 for a,b in z)
            print(' ',w,z)
    assert [w for w,z in hits.items() if len(z)==2]==[(0,1,2,3,4),(0,5,6,7,8)]
    if n==13:
        assert hits[0,1,2,9,10]==[((0,1,2),(1,9,10))]
        assert hits[0,1,2,11,12]==[((0,1,2),(2,11,12))]


if __name__=='__main__':
    assert P[1:5]==list(grid(-3,-2,-1,F(-1,3)))
    assert P[5:9]==list(grid(F(-1,3),0,F(-1,2),F(1,2)))
    assert P[9:11]==list(branch(P[1],0,0,2))
    assert P[11:13]==list(branch(P[2],0,-2,-4))
    for n in (9,13):
        check(n)
    print("Both local conditions hold. The 13-point example has 1275 good five-sets.")
