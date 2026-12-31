"""Six triangles, two disjoint length-two paths. Complete split specialization and capacity bound."""
from itertools import combinations as C, product
import Erdos827FourMotion as fm
from Erdos827TailRingCap import certificate
from flint import nmod_poly
p=fm.p
def inv(q):return pow(q,-1,p)
def unit(q):return (q%p,inv(q))
def add(*a):return tuple(sum(x)%p for x in zip(*a))
def minus(x):return tuple((-t)%p for t in x)
def sub(x,y):return add(x,minus(y))
def split(W):
    z,w=W
    if not z*w:raise ValueError
    t=nmod_poly([z,-(w*z)%p,w],p)
    roots=[unit(int(a)) for a,n in t.roots() if n==1 and a]
    if len(roots)!=2:raise ValueError
    assert add(*roots)==W
    return sorted(roots)
eqs={tuple(int(i)+1 for i in s)for s in '012 013 024 145 235 345'.split()}
def group(t):
    u=tuple(sorted(t))
    return 0 if u in eqs else u
def candidates(a,b,h):
    X=unit(1);A=unit(a);B=unit(b);H=unit(h)
    M=split(add(X,A,minus(B),H))
    N=split(add(X,B,minus(A),H))
    allP=[]
    for c,d in product(M,N):
        Y=add(X,A,minus(c));Z=add(X,B,minus(d))
        # O-Y unit and Z-O unit; their sum is Z-Y
        for t in split(sub(Z,Y)):
            W=add(Y,t,H)
            P=[None,X,A,B,Y,Z,W]
            if not fm.validate(P[1:]):raise ValueError
            R={t:fm.RR(*(P[i]for i in t))for t in C(range(1,7),3)}
            if not all((group(t)==group(u))==(R[t]==R[u])for t,u in C(R,2)):raise ValueError
            allP.append(P)
    assert len(allP)==8
    return allP
def search():
    for h in range(2,50000):
        try:points=candidates(7,11,h)
        except ValueError:continue
        print(7,11,h,flush=True);return 7,11,h
def prove(x):
    for P in candidates(*x):
        print('case',P[4:])
        W=(2,3,4,5)
        keep=certificate(P,W,group)
        assert [(i,h.degree())for i,h in keep]==[(7,1),(16,1),(23,1),(27,1)]
if __name__=='__main__':
    assert __debug__
    prove((7,11,23))
    print("Eight lifts checked, capacity at most four in each.")
