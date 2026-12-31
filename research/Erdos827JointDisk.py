"""Exact rational six-anchor control."""
assert __debug__
from fractions import Fraction as F
from itertools import combinations as choose
rows = [(0,0,1),(1,0,1),(2007706,-697818,1463905),(-62,66,205),
        (-1323782,-688974,10447945),(634,78,505)]
P = {i:(F(a,m),F(b,m)) for i,(a,b,m) in zip("xLcdef",rows)}
def norm(a,b):
    return sum((u-v)**2 for u,v in zip(a,b))
def rad2(t):
    a,b,c = map(P.get,t)
    D = (a[0]-c[0])*(b[1]-c[1])-(a[1]-c[1])*(b[0]-c[0])
    assert D
    return norm(a,b)*norm(b,c)*norm(a,c)/(4*D**2)
r = {"".join(t):rad2(t) for t in choose(P,3)}
assert len(set(r.values())) == 16
assert r["xcd"] == r["xef"] == 4 and r["Lcd"] == r["Lef"] == F(9,4)
assert r["xLc"] == r["xLd"] == F(205,242)
assert r["xLe"] == r["xLf"] == F(505,338)
assert sorted(set(r.values()))[-3:] == [F(505,338),F(9,4),4]
for k in (4,5):
    for S in choose(P,k):
        values = {rad2(t) for t in choose(S,3)}
        assert len(values) > 1 if k==4 else len(values)==9
print("Six anchors in general position: 16 distinct radii, 6 bad five-sets, correct order.")
