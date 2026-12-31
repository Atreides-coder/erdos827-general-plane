"""Subset-of-degrees search with simultaneous six-anchor capacity tests."""
from Erdos827StarProof import *
from Erdos827IsoAudit import tightening
from Erdos827IsoCert import runcheck
from Erdos827IsoAudit import check as verifyrule
from functools import lru_cache
import Erdos827ThreePair as ep
@lru_cache(maxsize=76)
def sam(i,n):
    try:return Affine(i,n)
    except (ValueError,ZeroDivisionError,AssertionError):return None
@lru_cache(maxsize=84)
def gridsafe(i,n):
    X=sam(i,n)
    if X is None:return False
    try:return validtrial(X)
    except (ValueError,ZeroDivisionError,AssertionError):return False
@lru_cache(maxsize=3)
def costs(i):return loadcost(i)
def regular(X,B,E):
    # two honest finite P^1 projections of the same solution
    try:
        a,b=rootscap(X,B,E)
        if not a or not b:return
        return a,b
    except (AssertionError,ValueError,ZeroDivisionError):return
def residue(X,pol,E,a,c):
    G=pol[1-c]
    for e in E:
        f=X.fn(e)
        Q=f.compose(s,xx(a)) if c else f.compose(xx(a),s)
        G=G.gcd(aspoly(Q))
    if G.degree()<0:return
    ws=sorted((int(w),int(n)) for w,n in G.roots())
    if sum(n for w,n in ws)!=G.degree():return
    return [X.eval(w,a)if c else X.eval(a,w)for w,n in ws]
def pointsavail(P):
    return P is not None and None not in P
def rawsteps(i,E,n=24,B=None):
    if B is None:B=costs(i)
    for j in range(n):
        X=sam(i,j)
        if X is None or not gridsafe(i,j):continue
        z=regular(X,B,E)
        if z:yield X,z
def maskf(ch,e,omit=()):
    return mask(ch,omit)
def scoring(i,E,B=None,n=24,pr=False):
    if B is None:B=costs(i)
    yes=[-1,-1];wk=[-1,-1];src=[[],[]]
    for X,r in rawsteps(i,E,n,B):
        for l,k in enumerate(r):
            val=mask(k)
            if (yes[l]&val)!=yes[l]:
                yes[l]&=val
                src[l].append((X.n,[],val))
            if not yes[l]:return 0,l,src[l],[]
            roots=sorted(int(a)for a,n0 in k.roots())
            wk[l]&=mask(k,roots)
            if pr:print(X.n,l,k.degree(),yes[l].bit_count(),wk[l].bit_count(),len(roots),flush=True)
    return yes,wk,src,None
def total(i):
    V=Counter();W=Counter()
    for j,E in catalog(i):
        if ranks(i,E)!=5:continue
        m,o,q,a=scoring(i,E,n=12)
        if m==0:V['zero']+=1;continue
        V['ok'if 0 in o else 'left']+=1
        W[max((ranks(i,E),),default=0),min(l.bit_count()for l in o)]+=1
    print(i,V,W.most_common(8),flush=True)
if __name__=='__main__':
    for i in map(int,sys.argv[1:]):total(i)

