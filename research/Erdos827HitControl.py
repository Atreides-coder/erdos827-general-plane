"""Test the converse to the simultaneous hit counts.
Equalities via IVT identities, strict separations via Arb enclosures.
"""
from itertools import combinations as choose
from collections import Counter
from math import prod
from Erdos827TwelvePlaneSaturation import six_squared_magnitudes, arb, PASCH, K, score

if not __debug__:
    raise SystemExit("Run without -O")
x=six_squared_magnitudes()
assert set(PASCH)=={(0,2,4),(0,3,5),(1,2,3),(1,4,5)}
p=[(s*u.sqrt(),s/u.sqrt()) for u in x for s in (1,-1)]
p.append((arb(3),arb(7)))
V=range(13)
def diff(i,j):
    return p[i][0]-p[j][0],p[i][1]-p[j][1]
def d(i,j):
    a,b=diff(i,j)
    return a*a+b*b
def area(i,j,k):
    a,b=diff(j,i)
    c,e=diff(k,i)
    return a*e-b*c
def separated(v):
    return v>0 or v<0
for e in choose(V,2):
    assert d(*e)>0
for i,j,k,l in choose(V,4):
    det=d(i,l)*area(l,j,k)-d(j,l)*area(l,i,k)+d(k,l)*area(l,i,j)
    assert separated(det),(i,j,k,l)
classes={}
radii={}
for t in choose(V,3):
    a=area(*t)
    assert separated(a)
    v=prod(d(i,j) for i,j in choose(t,2))/(a*a) # 4R^2
    if 12 in t:
        c=('new',t)
    else:
        h=tuple(i//2 for i in t)
        c=('old',('pasch' if h in PASCH else h))
        assert v.overlaps(score(*(x[i] for i in h)))
        if h in PASCH:
            assert v.overlaps(K)
    classes[t]=c
    if c in radii:
        assert radii[c].overlaps(v)
    else:
        radii[c]=v
for a,b in choose(radii,2):
    assert separated(radii[a]-radii[b]),(a,b)
def good(W):
    return len({classes[t] for t in choose(W,3)})==10
counts=Counter((12 in w,good(w)) for w in choose(V,5))
assert sum(counts.values())==1287 and not counts[False,True]
print("GP: 78 distances, 286 areas, 715 circle determinants OK")
print("Distinct radii:", len(radii),"new:",sum(k[0]=='new' for k in radii))
print("Old bad:",counts[False,False],"new bad:",counts[True,False],"new good:",counts[True,True])
print("First good:",next(w for w in choose(V,5) if good(w)))
records={(i,frozenset(t)) for t in classes for u in classes
         if classes[t]==classes[u] and set(t)&set(u) for i in set(u)-set(t)}
assert not any(i==12 or 12 in t for i,t in records)
for k,bound in [(3,9),(4,26),(5,43),(6,70)]:
    z=[sum(i in D and not t.isdisjoint(D) for i,t in records) for D in choose(V,k)]
    print("k",k,"sets",len(z),"min",min(z),"max",max(z),"threshold",bound)
    assert min(z)>=bound
