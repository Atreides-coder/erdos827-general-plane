"""Audit full labels in the generic five-anchor certificate, both specializations.
Requires the local Erdos827GenericFive.py and python-flint 0.9.0.
"""
from collections import defaultdict,Counter
from itertools import combinations as C,product
import Erdos827GenericFive as g
if not __debug__:
    raise RuntimeError("Enable assertions")

def partitions(S):
    if not S:
        yield ()
        return
    v=S[-1]
    for A in partitions(S[:-1]):
        yield (*A,(v,))
        for i in range(len(A)):
            yield (*A[:i],(*A[i],v),*A[i+1:])

n=range(6)
five=list(map(frozenset,C(n,5)))
T=list(map(frozenset,C(n,3)))
seed=frozenset([frozenset((0,1,2)),frozenset((0,3,4))])
pairs=Counter()
classes=Counter()
codes=Counter()
k=0
B=g.make(k)
rows=[g.window(V,k) for V in C(B,4)]
G=g.projection(rows)
F,S=g.points(rows,G)
assert G.degree()==267
Bc=[tuple(F(v)for v in P)for P in B]
for pt,e in S:
    if e>1:
        continue
    P=Bc+[pt]
    for A,BB in C(P,2):
        assert not g.norm(g.diff(A,BB)).is_zero()
    for A,BB,C0,D in C(P,4):
        assert not (g.norm(g.diff(A,D))*g.cross(A,BB,C0)
               -g.norm(g.diff(A,BB))*g.cross(A,D,C0)
               -g.norm(g.diff(A,C0))*g.cross(A,BB,D)).is_zero()
    R=defaultdict(list)
    for tr in T:
        a,b,c=[P[i] for i in tr]
        assert not g.cross(a,b,c).is_zero()
        R[g.cross(a,b,c)**2/(g.norm(g.diff(a,b))*g.norm(g.diff(a,c))*g.norm(g.diff(b,c)))].append(tr)
    blocks=[U for U in R.values() if len(U)>1]
    sizes=tuple(sorted(map(len,blocks)))
    marks=sum(len(t|u)==4 for U in blocks for t,u in C(U,2))
    classes[sizes,marks]+=1
    found=set()
    for refine in product(*(partitions(U)for U in blocks)):
        clusters=[K for group in refine for K in group if len(K)>1]
        collisions=[(t,u)for K in clusters for t,u in C(K,2)]
        same=[K for K in clusters if seed<=set(K)]
        if not same or not all(any((t|u)<=W for t,u in collisions)for W in five):
            continue
        edge=tuple(sorted(tuple(sorted(t-{5}))for t in same[0]if 5 in t))
        if edge in (((1,3),(2,4)),((1,4),(2,3))):
            assert len(clusters)==1 and len(same[0])==4
            kind="P"
        elif edge==((1,2),(3,4)):
            kind="L"
        else:
            assert len(edge)==1 and 0 in edge[0]
            kind="M"
        found.add(kind)
        pairs[kind]+=1
    assert len(found)==1,found
    codes[next(iter(found))]+=1
assert classes=={((4,),0):16,((4,),2):2,((2,3),2):72,((2,2,3),3):8}
assert pairs==codes=={"P":16,"L":2,"M":80}
print("p",g.p,"specialized classes and shared-edge counts",classes)
print("types",codes,"including refinements",pairs)
