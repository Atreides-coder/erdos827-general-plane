"""Identify the one edge in the one-mark specialization. Run with and without --second."""
from itertools import combinations as C
import Erdos827GenericFive as g

if not __debug__:
    raise RuntimeError("Enable assertions")
B = g.make(1)
windows = [W for W in C(B,4) if len({g.rr(*t) for t in C(W,3)}) == 4]
rows = [g.window(W,1) for W in windows]
F,S = g.points(rows,g.projection(rows))
base = [tuple(map(F,p)) for p in B]
pts = [p for p,m in S if m==1]
assert len(pts)==327
new = [g.diff(g.add(base[2],base[3]),base[i]) for i in (0,1)]
assert all(p in pts for p in new)
P = base+new
assert all(not g.norm(g.diff(*U)).is_zero() for U in C(P,2))
assert all(not g.cross(*U).is_zero() for U in C(P,3))
for a,b,c,d in C(P,4):
    assert not (g.norm(g.diff(a,d))*g.cross(a,b,c)
        -g.norm(g.diff(a,b))*g.cross(a,d,c)
        -g.norm(g.diff(a,c))*g.cross(a,b,d)).is_zero()
def q(a,b,c):
    return g.cross(a,b,c)**2/(g.norm(g.diff(a,b))*g.norm(g.diff(a,c))*g.norm(g.diff(b,c)))
marked = [W for W in C(range(7),4)
          if len({q(*(P[i] for i in tri)) for tri in C(W,3)})<4]
assert marked==list(C([0,1,2,3,5,6],4))
triples=list(C(base,3))
assert all(g.bad((*T,*new),1) for T in triples)
print("p",g.p,"reflections",new,"GP true, marked quads",len(marked))
# Erdos827GenericFive.py verifies there is at most one compatible unordered pair.

