"""One passive outer triangle, all choices for a mirror and the opposite window."""
from Erdos827Bridge import *
import Erdos827ThreePair as ep
from Erdos827ThreeJoint import joint
import sys
from collections import Counter

def peers(m,T,c,j):
    tag,rec=prep(m,T,c,j)
    assert tag=='use'
    L=list(zmarks(m))+[(T,tri(5,*(set(T)-{c})))]
    L.append(tuple(tri(*(5 if i==-1 else i for i in q))for q in rec[-2:]))
    return tuple(L)
def cubic(seed,m):
    j,l=m
    assert m in M and base(seed)
    a,b,c=curve(seed,j);e,f,g=curve(seed,l)
    assert a*e
    V=b*e-f*a;H=c*e-g*a
    P=H*H*a-b*H*V+c*V**2
    assert P.degree()==(2 if typ(j)[0] and typ(l)[0] else 4) and V.gcd(P).degree()==0
    for i in I[:4]:
        if iden(j,i) and iden(l,i):
            P,r=divmod(P,nmod_poly([-proj(base(seed)[i]),1],p));assert not r
    return P,V,H
def degree_check(m):
    seed={(3,12):3,(3,13):0}.get(m,0)
    P,V,H=cubic(seed,m)
    assert P.degree()==(3 if m in [(3,12),(3,13)] else 1)
    assert sum(n for h,n in P.factor()[1])==1
    return seed,P.degree()
@cache
def points(m,seed):
    if base(seed) is None:return ()
    P,V,H=cubic(seed,m)
    out=[]
    for u,n in sorted((int(u),n)for u,n in P.roots()):
        if n!=1: continue
        w=int(-H(u)/V(u))
        A=base(seed)+[((u+k*w)%p,w)]
        if not validate(A) or len({RR(*a)for a in C(A,3)})!=7:continue
        assert all(RR(*(A[j]for j in x))==RR(*(A[j]for j in y))for x,y in zmarks(m))
        out.append(A)
    return tuple(out)
def reps0(m):
    out=[]
    z=zmarks(m)
    def permf(g,t):return tri(*(g[i] for i in t))
    def table(g):return sorted(tuple(sorted(permf(g,t) for t in pair))for pair in z)
    ok=[g for g in permutations(I) if table(g)==table(I)]
    for T in data(m)[1]:
        for c in T:
            if min((permf(g,T),g[c])for g in ok)==(T,c):out.append((T,c))
    return out
def discovery(m,T,c,limit=2000):
    todo=[j for j in range(39)if prep(m,T,c,j)[0]=='use']
    nd={}
    for seed in range(limit):
        for b,A in enumerate(points(m,seed)):
            nd0=circle(A,T,c)
            for j in todo[:]:
                tag,F=pull(A,m,T,c,j,nd0)
                if tag!='use':continue
                q=F.roots()
                if sum(w for a,w in q)!=F.degree():continue
                pts=[]
                for z,e in sorted((int(z),e)for z,e in q):
                    v=int(nd0[0](z)/nd0[1](z))
                    if proj((z,v)) in set(map(proj,A)):break
                    pts.append((z,v))
                else:
                    nd[j]=(seed,b,F.degree(),pts)
                    todo.remove(j)
            if not todo:return nd
    return nd
def startindex():
    for i,m in enumerate(M):
        assert degree_check(m)
        for T,c in reps0(m):
            nd=discovery(m,T,c)
            todo=[j for j in range(39)if prep(m,T,c,j)[0]=='use'and j not in nd]
            print(i,''.join(map(str,T)),c,len(nd),sum(len(d[3])for d in nd.values()),max(d[0]for d in nd.values()),'left',*todo,flush=True)
            for j,(a,b,l,q) in sorted(nd.items()):
                print('   ',j,a,b,l,len(q),flush=True)
def evaluate(L,B,sd=6):
    if not forced(L,B):return 'transitive'
    rr=check6(L,B,sd)
    if not rr:return 'none'
    return ''.join(map(str,rr[1]))+'='+str(rr[0])
def testone(i,T,c,limit=550):
    ep.relation=lambda P:eqtable(P)
    m=M[i]
    nd=discovery(m,T,c,limit)
    for j,(a,b,l,q)in sorted(nd.items()):
        L=peers(m,T,c,j)
        A=points(m,a)[b]
        print(j,a,b,l,*[evaluate(L,A+[x])for x in q],flush=True)
if __name__=='__main__':
    if len(sys.argv)==1:startindex()
    else:testone(int(sys.argv[1]),tuple(map(int,sys.argv[2])),int(sys.argv[3]))

