"""Find lower bounds for unavoidable forbidden intersection multiplicities."""
from Erdos827StarProfile import *
from itertools import combinations_with_replacement
from functools import lru_cache
# seeds with z3,w3,poles split. Other generator factors may be reducible on the fibre.
def deg0(i,l,tag):
    f=grid(i,l)[tag]
    return int(f.degrees()[3+l]) if f is not None else 1
def factorsdir(seq):
    d,g=seq
    return d-g.degree(),g
def tg(V,W):
    a,u=factorsdir(V);b,v=factorsdir(W)
    return min(a,b)+u.gcd(v).degree()
@cache
def seed0(i):
    return findsplit(i,start=1 if i==4 else 0)
def usepairs(i):
    return sorted(set(tuple(sorted(e))for j,E in catalog(i) for e in C(E,2)))
def wanted(i):
    X=seed0(i)
    G=[grids(X,l)for l in (0,1)]
    supp={}
    for l,e0 in product((0,1),usepairs(i)):
        f,g=e0
        z=X.eliminate(f,g,l)
        if not z:continue
        B={q:m for q,u in G[l].items()if (m:=order(z,u))>0}
        if B:supp[l,e0]=B
    return supp
def splitgrid(X):
    return [{q:tuple(sorted(int(a)for a,n in f.roots()))for q,f in grids(X,l).items()if f.degree()==len(f.roots())} for l in (0,1)]
def select(i,S):
    P=seed0(i)
    D=splitgrid(P)
    H=defaultdict(dict)
    @cache
    def data(f,key):
        return [low(P.fn(f),a,b)for a,b in product(D[0][key[0]],D[1][key[1]])]
    for k in usepairs(i):
        if (0,k)not in S or (1,k)not in S:continue
        for a in S[0,k]:
            if a not in D[0]:continue
            for b in S[1,k]:
                if b not in D[1]:continue
                u,v=[data(j,(a,b))for j in k]
                m=min(f[0]for f in u);n=min(f[0]for f in v)
                if not m*n:continue
                h=min(tg(z,w)if (z[0]==m and w[0]==n)else 0 for z,w in zip(u,v))
                H[k][a,b]=(m,n,h)
    return H
def bound(i,H):
    S=defaultdict(Counter)
    for k,roots in H.items():
        for (a,b),q in roots.items():
            v=q[0]*q[1]+q[2] if len(q)==3 else q[-1]
            S[0,k][a]+=v*deg0(i,1,b)
            S[1,k][b]+=v*deg0(i,0,a)
    return S
def residualz(X,L,E,c=0):
    g=nmod_poly([],p)
    G=grids(X,c)
    for k in C(E,2):
        k=tuple(sorted(k))
        h=X.eliminate(*k,c)
        if not h:continue
        for q,n0 in L.get((c,k),{}).items():
            if n0:
                h,r=divmod(h,G[q]**n0)
                assert not r,(X.i,k,c,q,n0)
        g=g.gcd(h)
        if g.degree()==0:break
    return g
def trial(i):
    S=wanted(i);H=select(i,S);B=bound(i,H);X=seed0(i)
    Z=Counter();Q=Counter();D=Counter()
    for k,L in S.items():
        for a,m in B[k].items():assert L.get(a,0)>=m,(k,a,m,L)
        for a,m in L.items():
            diff=m-B[k][a]
            if diff:Z[k[0],prefix(a),diff]+=1
    for r in H.values():
        for k,g in r.items():
            if g[2]:Q[(prefix(k[0]),prefix(k[1]),g)]+=1
    G=grids(X,0)
    J=Counter()
    for j,e in catalog(i):
        r=residualz(X,B,e)
        t0=typ(e)
        if not r:J[t0,'inf']+=1;continue
        d0=r.degree()
        if not d0:continue
        for a,u0 in G.items():
            m=order(r,u0)
            if m:
                D[prefix(a)]+=1
                r=r//u0**m
        J[t0,'res'if r.degree() else 'bad']+=1
    print(i,X.n,'pairs',len(H),sum(map(len,H.values())),'def',Z.most_common(10),'residual',J,'bad',D,'tangent',Q.most_common(10),flush=True)
if __name__=='__main__':
    for i in map(int,sys.argv[1:]):trial(i)

