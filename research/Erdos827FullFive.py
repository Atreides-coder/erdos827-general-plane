from itertools import combinations as C
from random import Random
from collections import Counter
from flint import nmod_mpoly_ctx,nmod_poly,fmpz
import Erdos827FourMotion as m
p=m.p=1000033
assert fmpz(p).is_prime()
I=min(int(h) for h,n in nmod_poly([1,0,1],p).roots())
m.R=nmod_mpoly_ctx.get(('s','t'),p)
m.s,m.t=m.R.gens()
m.Z=m.s+m.k*m.t,m.t
def bases(seed):
    r=Random(8891+seed)
    a,b,c=[r.randrange(3,p) for _ in range(3)]
    return [(int(x+I*pow(x,-1,p))%p,int(x-I*pow(x,-1,p))%p) for x in (a,-a,b,-b,c)]
def jobs():
    rows=[line.split() for line in open('Erdos827RichFive.txt')]
    return [(a,b,sum(int(r[0]=='ok' and r[1]==b+a) for r in rows if len(r)>1)) for typ,a,b,n in [r for r in rows if r and r[0]=='job']]
def candidates(B,a,b):
    if not m.validate(B):return []
    f,g=[m.Mark(*[(B+[m.Z])[int(z)] for z in r]) for r in (a,b)]
    J=f.derivative(0)*g.derivative(1)-f.derivative(1)*g.derivative(0)
    R=m.aspoly(f.resultant(g,1))
    if not R:return []
    ret=[]
    for h,u in R.roots():
        z=int(h)
        f1,g1=[m.aspoly(q.compose(m.R.constant(z),m.s)) for q in (f,g)]
        for v,k in f1.gcd(g1).roots():
            X=(z+m.k*int(v))%p,int(v)
            if not J(z,int(v)) or (X[0]*X[0]-X[1]*X[1]-4*I)%p==0 or not m.validate(B+[X]):continue
            ret.append(X)
    return sorted(ret)
def relations(a,b,h=5):
    M=range(h+1)
    rel={q:q for q in C(M,3)}
    def join(u,v):
        x,y=rel[u],rel[v]
        for h in rel:
            if rel[h]==y:rel[h]=x
    for t in range(0,h-1,2):
        for i,j in C(sorted(set(range(h))-{t,t+1}),2):
            join(m.tri(i,j,t),m.tri(i,j,t+1))
    for r in (a,b):
        i,j,k,l=map(int,r)
        join(m.tri(i,k,l),m.tri(j,k,l))
    def at(u,z):return tuple(sorted(z if h==-1 else h for h in u))
    def mass(L):
        return [tuple(wt.get(z,0) if z in L else int(rel[at(u,z)]==rel[at(v,z)]) for z in M)
                for _,_,wt,u,v in m.labels(L)]
    mass.anchor=0 if "4502" in (a,b) else 1 if "4512" in (a,b) else -1
    return mass

from functools import cache
from flint import fmpz_mpoly_ctx
D=fmpz_mpoly_ctx.get(('X','Y','a','b','c'))
X,Y,a0,b0,c0=D.gens()
d0=a0*b0*c0
Q=[(t*d0,d0//t) for t in [a0,-a0,b0,-b0,c0]]+[(X,Y),(-c0*d0,-(d0//c0)),(D.constant(1),d0*d0),(D.constant(-1),-d0*d0)]
def form(a,b,c,d):
    a,b,c,d=[Q[i] for i in (a,b,c,d)]
    def mul(c,d):
        x,y=c;u,v=d
        return x*u-y*v,x*v+y*u
    def sub(x,y):return x[0]-y[0],x[1]-y[1]
    def e(c):return mul(sub(c,a),sub(c,b))
    u,v=e(c);x,y=e(d)
    return u*y-x*v
def sq(a,b):
    return (a[0]-b[0])**2+(a[1]-b[1])**2
@cache
def rr(tr):
    r,s,t=[Q[i] for i in tr]
    return sq(r,s)*sq(r,t)*sq(s,t),m.area(r,s,t)**2
@cache
def ghostid(anchor,ty,u,v,k):
    def at(u):return tuple(sorted(k if q==-1 else q for q in u))
    e,f=at(u),at(v)
    if ty in ('M','H'):
        g=form(*sorted(set(e)^set(f)),*sorted(set(e)&set(f)))
    else:
        a,b=rr(e);c,d=rr(f)
        g=a*d-b*c
    if not g:return 1
    if 5 not in set(u+v) or anchor<0:return 0
    h=form(4,5,anchor,2)
    sig,=[f for f,mult in h.factor()[1] if f.degrees()[0]+f.degrees()[1]>0]
    return int(not g%sig)
def ghosts(P):
    t=[(u+v)*pow(2,-1,p)%p for u,v in P[:5]]
    a,b,c=t[0],t[2],t[4]
    return [((x+I*pow(x,-1,p))%p,(x-I*pow(x,-1,p))%p) for x in (-c,pow(a*b*c,-1,p),-pow(a*b*c,-1,p))]


def reduced(P,w,masses):
    ret=[]
    for f,wt,(ty,_,_,u,v) in zip(m.make([P[d] for d in w]),masses(w),m.labels(w)):
        if ty=="H" and sorted(set(u)^set(v)) in ([0,1],[2,3],[4,5]) and len(P)-1 not in set(u+v):continue
        if ty in ('O','M'):
            hit=[d for d in range(len(P)) if d not in w and wt[d]]
            if len(hit)+(ty=='M')>=2:continue
            if hit:
                f=m.Mark(P[hit[0]],m.Z,P[u[1]],P[u[2]])
                assert f.degrees()[1]==2
                wt=[int(r in u) for r in range(len(P))]
                ty,v='M',m.tri(hit[0],u[1],u[2])
        if masses.anchor>=0:
            wt=list(wt)+[ghostid(masses.anchor,ty,u,v,k) for k in range(6,9)]
        ret.append((f,wt))
    return list(zip(*ret))
def audit(P,a,b,dbg=False):
    N=len(P)-1
    masses=relations(a,b,N)
    B=[h+(N,) for h in C(range(N),3) if m.good([P[a] for a in h+(N,)])]
    if len(B)!=(8 if N==5 else 18):return None
    B.sort(key=lambda h: not (set((0,1))<=set(h) or set((2,3))<=set(h)))
    S=[nmod_poly([-m.proj(x),1],p) for x in P+(ghosts(P) if masses.anchor>=0 else [])]
    rows=[];inf=None
    for w in B:
        row=m.make([P[d] for d in w])
        top=m.checkrow(row)
        inf=top if inf is None else tuple(u.gcd(v) for u,v in zip(inf,top))
        rr,wt=reduced(P,w,masses)
        rows.append((rr,[sum(x) for x in zip(*wt)]))
    if any(h.degree() for h in inf):return None
    best=1000
    ALL=nmod_poly([],p)
    for L,(F,_) in enumerate(rows):
        rec=[]
        RH=nmod_poly([1],p)
        for l,(f,wt) in enumerate(zip(F,reduced(P,B[L],masses)[1])):
            H=nmod_poly([],p)
            for idx,(row,weights) in enumerate(rows):
                if idx==L:continue
                prodres=nmod_poly([1],p)
                for g in row:
                    q=m.aspoly(f.resultant(g,1))
                    if not q:
                        prodres=q
                        break
                    prodres*=q
                if not prodres:continue
                for e,u,v in zip(S,wt,weights):
                    if u*v:
                        prodres,rem=divmod(prodres,e**(u*v))
                        assert not rem
                H=H.gcd(prodres)
                if H.degree()==0:break
            if H.degree()>0:
                for h,k in H.roots():
                    if not m.fibre(f,rows,int(h)).degree():
                        H=H//nmod_poly([-int(h),1],p)**k
            if H.degree()!=0:
                RH*=H
                rec.append((l,H.degree()))
        s=sum(d for _,d in rec) if all(d>0 for _,d in rec) else 1000
        ALL=ALL.gcd(RH) if RH else ALL
        best=ALL.degree() if ALL else 1000
        if dbg:print("row",L,s,rec,best,[(int(x),d) for x,d in ALL.roots()] if ALL else [])
        if best==0: break
    return best
def onH(P,a,b):
    masses=relations(a,b)
    B=[h+(5,) for h in C(range(5),3) if m.good([P[a] for a in h+(5,)])]
    t=[(u+v)*pow(2,-1,p)%p for u,v in P[:5]]

    Z=m.s**2+I
    W=m.s**2-I
    def restrict(f):
        n=int(f.total_degree())
        return m.aspoly(sum(int(q)*(Z-m.k*W)**int(i)*W**int(j)*m.s**(n-int(i)-int(j)) for (i,j),q in f.terms()))
    G=nmod_poly([],p)
    top=low=False
    for w in B:
        if set((0,1))<=set(w) or set((2,3))<=set(w):continue
        V=nmod_poly([1],p);dt=0
        for f,wt in zip(*reduced(P,w,masses)):
            r=restrict(f)
            dt+=2*int(f.total_degree())-sum(wt[:5])
            for i,e in enumerate(wt[:5]):
                if e:
                    r,g=divmod(r,nmod_poly([-t[i],1],p)**e)
                    assert not g
            V*=r
        G=G.gcd(V)
        top|=V.degree()==dt;low|=bool(V[0])
    if not G:return None
    H=G.gcd(G(nmod_poly([0,-1],p)))
    return (G.degree(),H.degree(),top,low)

def coverage(rows):
    def normalize(r):
        return ''.join(sorted(r[:2])+sorted(r[2:]))
    def code(x,y):
        def perm(r,h):
            return normalize(''.join(str((i^((h>>(i//2))&1)^(2 if h&4 else 0)) if i<4 else i) for i in map(int,r)))
        return min(tuple(sorted([perm(x,h),perm(y,h)])) for h in range(8))
    L=[]
    for T in C(range(5),3):
        for O in C(T+(5,),2):
            i,j=O
            if (j==5 and i<4 and (i^1) not in T) or (j!=5 and i<4 and j==(i^1)):continue
            L.append(''.join(map(str,O+tuple(sorted((set(T)|{5})-set(O))))))
    raw=[(x,y) for x,y in C(L,2) if set(x)!=set(y)]
    assert len(raw)==793 and len(rows)==111
    z={code(x,y) for x,y in raw}
    assert len(z)==111 and z=={code(x,y) for x,y,_ in rows}
    assert sum(n for x,y,n in rows)==228

def run(a,b,n):
    if n==0:return (None,[],[])
    for seed in range(180):
        B=bases(seed)
        X=candidates(B,a,b)
        assert len(X)<=n
        if len(X)!=n:continue
        q=[audit(B+[x],a,b) for x in X]
        assert None not in q and max(q)<=4
        extra=[]
        for x,d in zip(X,q):
            if d:
                e,H,t,l=onH(B+[x],a,b)
                assert H==0 and t and l
                extra.append(e)
        return seed,q,extra
    raise AssertionError((a,b))
if __name__=='__main__':
    rows=jobs()
    coverage(rows)
    co=Counter()
    for a,b,n in rows:
        s,q,h=run(a,b,n)
        print(a,b,n,s,q,h,flush=True)
        co.update(q)
    print('Y capacity',co)

def complementary():
    from itertools import permutations
    rows=[(a,b,int(n)) for _,a,b,n in (line.split() for line in open('Erdos827SixComplement.txt') if line.startswith("job "))]
    L=[]
    for T in C(range(6),3):
        for i,j in C(T+(6,),2):
            if (j==6 and (i^1) not in T) or j==(i^1):continue
            L.append(''.join(map(str,(i,j)+tuple(sorted((set(T)|{6})-{i,j})))))
    raw=[(x,y) for x,y in C(L,2) if set(x)&set(y)=={'6'}]
    def code(x,y):
        def perm(r,h,g):
            L=[6 if i==6 else 2*g[i//2]+((i&1)^((h>>(i//2))&1)) for i in map(int,r)]
            return tuple(sorted(L[:2])+sorted(L[2:]))
        return min(tuple(sorted([perm(x,h,g),perm(y,h,g)])) for h in range(8) for g in permutations(range(3)))
    z={code(x,y) for x,y in raw}
    assert len(raw)==132 and len(z)==len(rows)==5 and z=={code(a,b) for a,b,_ in rows}
    for a,b,n in rows:
        for seed in range(180):
            B=bases(seed)
            B.append(tuple((-x)%p for x in B[4]))
            X=candidates(B,a,b)
            assert len(X)<=n
            if len(X)!=n:continue
            res=[audit(B+[x],a,b) for x in X]
            assert res==[0]*n
            print(a,b,n,seed,res)
            break
        else:raise AssertionError((a,b))
if __name__=='__main__':complementary()
