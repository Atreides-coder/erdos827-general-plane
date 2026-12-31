"""Triangle with three different active branches. Geometry is independent of labels in other faces."""
from Erdos827ConicPair import form,tri,eqtable,ecode,obase,through,cache
from Erdos827TwoOld import mark
from Erdos827FourMotion import R,p,s,t,RR,validate,aspoly,nmod_poly,Mark,area,sq
from itertools import combinations as C,permutations as perm,product
from collections import defaultdict,Counter
from math import prod
from random import Random
import sys
V=tuple(range(6))
T=V[:3];U=V[3:]
TT=tuple(C(V,3))
face=tuple(C(V,4));WIN=tuple(C(V,5))
def obs(q,j):
    return tuple(i for i in T if i!=q)if q<3 else (q-3,j)
def act(h,e):
    return ecode(tri(*(h[j]for j in u)) for u in e)
def fk(q,j):return mark((*T,j),obs(q,j))
def frames():
    # first extension 3 chosen full rank
    G=set()
    for P in perm(range(6),3):
        def tr(h,q):return h[q%3]+q//3*3
        G.add(min((tr(h,P[0]),*sorted(tr(h,q)for q in P[1:]))for h in perm(T)))
    return sorted(G)
FR=frames()
@cache
def initial(f):
    return tuple(fk(q,j)for q,j in zip(f,U))
@cache
def clean(L):
    r=eqtable(L,6)
    for a,b in C(V,2):
        if max(Counter(r[tri(a,b,j)]for j in V if j not in (a,b)).values())>2:return
    for a,b in C(U,2):
        if len({r[v]for v in C(T+(a,b),3)})!=8:return
        if any(len({r[v]for v in C(h+(a,b),3)})!=4 for h in C(T,2)):return
    edges=tuple(e for e in C(TT,2)if r[e[0]]==r[e[1]])
    return edges
@cache
def stabilizer(f):
    return [g for h in perm(T)for g in (h+U,h+(3,5,4)) if set(act(g,e)for e in initial(f))==set(initial(f))]
def possible(f):
    start=initial(f)
    mm=[tuple(mark((j,)+U,o)for o in C((j,)+U,2))for j in T]
    xx=[tuple(e for e in C(C(tuple(i for i in V if i!=j),3),2)if len(through(e))==5)for j in T]
    assert all(len(a)==15 for a in xx)
    R={}
    def put(e):
        L=start+tuple(e)
        A=clean(L)
        if A is None:return
        key=min(tuple(sorted(act(h,v)for v in A))for h in stabilizer(f))
        R.setdefault(key,tuple(e))
    for u,v in C(T,2):
        for e in product(mm[u],mm[v]):put(e)
    for u in T:
        for e in product(mm[u],xx[u]):put(e)
    for e in product(*xx):put(e)
    return list(R.values())
@cache
def trials(i):
    u=possible(FR[i])
    clean.cache_clear()
    return u
def typ(CS):
    return (len(CS),sum(len(through(h))==4 for h in CS))
def label(z):return ''.join(map(str,z[0]))+':'+''.join(map(str,z[1]))
def show(CS):return ' '.join(label(z)for z in CS)
if __name__=='__main__':
    for i,f in enumerate(FR):print(i,f,stabilizer(f),Counter(typ(z)for z in trials(i)),flush=True)

