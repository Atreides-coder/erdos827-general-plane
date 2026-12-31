"""Run after Erdos827GenericFive / Erdos827FivePaschAudit.
The optional second prime repeats the alias table only."""
from collections import Counter
from itertools import combinations
import sys
import Erdos827ZeroEdges as E

if not __debug__:
    raise RuntimeError("Enable assertions")

X,Z = E.reflect(1,3,4)
B = E.base + [X,Z]
counts = Counter()
for Y in E.pts:
    if Y in (X,Z):
        continue
    # Cross multiplication even when an extra point degenerates modulo p.
    good = []
    for u in (3,5):
        for v in (4,6):
            if all(E.g.bad((*T,Y),False) for T in combinations(B[:3]+[B[u],B[v]],4)):
                good.append((u,v))
    assert good[0] == (3,4)
    if len(good)==1:
        counts["one"]+=1
        continue
    hit=E.hit(Y)
    assert hit in (((0,1),),((0,2),))
    if len(good)==3:
        # The unique refinement forces an impossible third observer.
        assert any(E.q(B[1],B[j],Y)==E.q(B[1],B[3],B[4]) for j in (3,4))
        counts["three blocked"]+=1
        continue
    assert len(good)==2 and good[1] in ((3,6),(5,4))
    j=3 if good[1]==(3,6) else 4
    k=3-hit[0][1]
    for a,b in combinations([0,3-k,j],2):
        assert E.q(B[a],B[b],Y)==E.q(B[a],B[b],B[k])
    assert Y==E.reflect(j,1,2)[k-1]
    counts[f"two H012{j} antipode {k}"]+=1
assert counts=={"one":88,"three blocked":4,
                **{f"two H012{j} antipode {k}":1 for j in (3,4) for k in (1,2)}}
print('prime',E.g.p,'alias counts',sorted(counts.items()),flush=True)
if "--second" in sys.argv:
    sys.exit(0)

import Erdos827DoubleReflection as D
from flint import nmod_poly

def partial(k,windows):
    group=[0,1,2,3,4,5,6,k]
    L=[*D.K.gens(),D.det(D.mat(range(1,5))),D.a-D.f*D.c]
    for i in group[5:]:
        L.extend([D.Z[i][1],D.W[i][1]])
    for i,j in combinations(group,2):
        for t in [D.Z,D.W]:
            L.append(D.dif(t[i],t[j])[0])
    assert all(z!=0 for z in L)
    guards=sorted({str(h):h for g in L for h,e in g.factor()[1]}.values(),
                  key=lambda h:(len(h),str(h)))
    U=[(h,D.byline(h)) for h in guards]
    G=None
    print('p',D.p,'label',k,'unit factors available',len(U),flush=True)
    for T in windows:
        prod=nmod_poly([1],D.p)
        n,clear,maxdegree=0,0,0
        for A,B in combinations(combinations(tuple(map(int,T)),3),2):
            if T=="01457" and 7 not in A+B:
                continue # 0145 is good by general position and the H formula.
            P=D.comparison(A,B,D.h,D.q)
            H=D.comparison(A,B,D.hl,D.ql)
            assert P!=0 and H.degree()==P.total_degree()
            n+=1
            for r,s in U:
                while s.degree()>0 and (H%s).degree()<0 and P%r==0:
                    P=P//r
                    H=H//s
                    clear+=1
            assert H.degree()==P.total_degree()
            maxdegree=max(maxdegree,H.degree())
            prod*=H
        assert n==(39 if T=="01457" else 45)
        G=prod if G is None else G.gcd(prod)
        print('window',T,'comparisons',n,'unit divisions',clear,
              'degree',prod.degree(),'max one',maxdegree,'gcd degree',G.degree(),flush=True)
    assert G.degree()==0

partial(7,("01457","02357","12457"))
partial(8,("02458","02468","12458"))

