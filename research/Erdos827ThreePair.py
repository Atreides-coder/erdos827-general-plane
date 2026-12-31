"""Take a generic marked 4-set D and two off-axis k=3 extensions.
Compute all residual sixth points and then the common seventh-person constraints.
"""
from Erdos827FourMotion import (p, R, s,t,k,Z,sq,area,Mark,make,good,RR,aspoly,labels,
    proj,checkrow,tri,validate,fibre,nmod_poly,cache,C)
import itertools,sys
from math import prod
from collections import Counter
D4=tuple(range(4))
def typ(j):
    off=j//6
    a,b,c=((off+1+(j+l)%3)%4 for l in range(3))
    return (j%6<3,tuple(sorted((a,b))),c)
rev={typ(i):i for i in range(24)}
def perm(j,sigma):
    mirror,ab,c=typ(j)
    return rev[mirror,tuple(sorted(sigma[q] for q in ab)),sigma[c]]
sym=[(a,1-a,b+2,3-b) for a in range(2) for b in range(2)]
def canon(P):
    return min(tuple(sorted(tuple(sorted(perm(j,g) for j in m)) for m in P)) for g in sym)
single={(4,15),(9,17),(17,22),(15,23),(4,23),(5,10),(9,22),(3,11)}
twice={(5,19),(9,20),(17,23),(5,11),(3,14),(13,22),(3,10),(15,22),(17,18),(5,23),(4,19),(11,12),(15,18),(10,20),(4,14),(9,12),(13,23),(10,22),(3,15),(11,17)}
def reps():
    valid=[j for j in range(24) if j not in [1,6,16,21]]
    choices=[(a,b) for a,b in C(valid,2) if a//6!=b//6 and (typ(a)[0] or typ(b)[0] or typ(a)[1]!=typ(b)[1])]
    return sorted({canon(q) for q in itertools.combinations_with_replacement(choices,2)
                   if not any(typ(j)[0] for j in set(q[0])&set(q[1]))
                   and not (single & set(q)) and not(q[0]==q[1] and q[0] in twice)})
@cache
def base(seed):
    from random import Random
    ran=Random(1729+seed)
    def unit():
        x=ran.randrange(1,p)
        return x,pow(x,-1,p)
    A=(1,1)
    B,E,F=unit(),unit(),unit()
    def add(x,y):return tuple((a+b)%p for a,b in zip(x,y))
    D=[add(A,E),add(B,F),(0,0),add(A,B)]
    if not validate(D) or len({RR(*a) for a in C(D,3)})!=3:return None
    return D

def iden(j,h):
    mirror,ab,c=typ(j)
    if h in ab:return True
    if h==c:return not mirror
    return (set((h,c)) if mirror else set(ab))=={0,1}
def label(j,x):
    mirror,(a,b),c=typ(j)
    if mirror:return tri(a,b,c),tri(a,b,x)
    return tri(c,x,a),tri(c,x,b)
@cache
def curve(seed,j):
    B=base(seed)
    mirror,(a,b),c=typ(j)
    f=Mark(B[c],Z,B[a],B[b]) if mirror else Mark(B[a],B[b],B[c],Z)
    h=f.to_dict()
    u=int(h.get((0,2),0))
    v,w=[nmod_poly([int(h.get((i,l),0)) for i in range(3-l)],p) for l in (1,0)]
    return u,v,w
@cache
def positions(seed,m):
    D=base(seed)
    if D is None:return None
    j,l=m
    a,b,c=curve(seed,j)
    e,f,g=curve(seed,l)
    if not a*e:return None
    V=b*e-f*a;H=c*e-g*a
    P=H*H*a-b*H*V+c*V*V
    if P.degree()!=(2 if typ(j)[0] and typ(l)[0] else 4):return None
    if V.gcd(P).degree()!=0:return None
    for h in range(4):
        if iden(j,h) and iden(l,h):
            r=2 if (m,h) in [((14,19),1),((12,20),0)] else 1
            P,rest=divmod(P,nmod_poly([-proj(D[h]),1],p)**r)
            assert not rest
    for c0 in (2,3):
        y=tuple((x+y-z)%p for x,y,z in zip(D[0],D[1],D[c0]))
        # the second antipodal pair forces exactly these extra marks alongside H
        if set(m)<=(set([2,7,18]) if c0==2 else set([0,8,13])):
            P,rest=divmod(P,nmod_poly([-proj(y),1],p))
            assert not rest
    roots=P.roots()
    if P.degree()!=len(roots):return None
    out=[]
    for u,_ in roots:
        w=int(-H(u)/V(u))
        x=(int(u)+k*w)%p,w
        if x in D:return None
        for h in m:
            isM,(a,b),c=typ(h)
            assert not (Mark(D[c],x,D[a],D[b]) if isM else Mark(D[a],D[b],D[c],x))%p
        out.append(x)
    return out
def gp(A):
    if any(sq(a,b)%p==0 for a,b in C(A,2)):return False
    if any(area(*q)%p==0 for q in C(A,3)):return False
    return True
def compatible(P):
    # require a comparison among all actual triangles using their radius residue.
    # For a shared side require mark too; a common circle alone does not suffice.
    if not gp(P):return True
    eq={}
    for tri0 in C(range(6),3):
        r=RR(*[P[a] for a in tri0])
        eq.setdefault(r,[]).append(set(tri0))
    fail=set()
    for row in eq.values():
        for a,b in C(row,2):
            if len(a&b)==2:
                c,d=[P[i] for i in a&b]
                u,v=[P[i] for i in a^b]
                if Mark(u,v,c,d)%p:continue
            fail.update(set(range(6))-(a|b))
    return len(fail)==6
def sample(P):
    for seed in range(300):
        L=positions(seed,P[0])
        if L is None:continue
        U=positions(seed,P[1])
        if U is None:continue
        B=base(seed)
        pairs=[(x,y) for x in L for y in U if P[0]!=P[1] or x<y]
        if any(not gp(B+[x,y]) for x,y in pairs) and P!=((0,22),(2,17)): continue
        return seed,[B+[x,y] for x,y in pairs if compatible(B+[x,y]) and forced(P,B+[x,y])]
    return None,[]


@cache
def relation(P):
    rel={q:q for q in C(range(6),3)}
    def join(u,v):
        a,b=rel[u],rel[v]
        for h in rel:
            if rel[h]==b:rel[h]=a
    join((0,2,3),(1,2,3))
    for x,m in enumerate(P,4):
        for j in m:join(*label(j,x))
    return rel
def forced(P,A):
    rel=relation(P)
    for l,r in C(rel,2):
        if rel[l]!=rel[r]:continue
        u,v=set(l),set(r)
        if len(u&v)==2:
            a,b=(A[i] for i in u^v)
            c,d=(A[i] for i in u&v)
            if Mark(a,b,c,d)%p:return False
    return True
def masses(P):
    rel=relation(P)
    def at(t,r):return tuple(sorted(r if a==-1 else a for a in t))
    def wt(B):
        return [tuple(l.get(a,0) if a in B else int(rel[at(u,a)]==rel[at(v,a)])
                  for a in range(6)) for _,_,l,u,v in labels(B)]
    return wt
def rows(P,A):
    wt=masses(P)
    out={}
    inf=None
    for b in C(range(6),4):
        a=[A[i] for i in b]
        if not gp(a) or not good(a):continue
        rr=make(a)
        M=wt(b)
        if any(g.degrees()[1]!=lab[1][0] for g,lab in zip(rr,labels(b))):continue
        try: inf0=checkrow(rr)
        except AssertionError:continue
        if inf is None:inf=inf0
        else:inf=[u.gcd(v) for u,v in zip(inf,inf0)]
        out[b]=(rr,[sum(q) for q in zip(*M)],M)
    if not inf or any(h.degree() for h in inf):return {}
    return out
def runseed(A,allrows,W,trace=False,red=None,record=None):
    row,_,fwt=allrows[W]
    others=sorted([u for u in allrows if u!=W],key=lambda b:len(set(b)&set(W)))
    rows=[(allrows if red is None else red)[b][:2] for b in others]
    S=[nmod_poly([-proj(a),1],p) for a in A]
    rec=[]
    for l,f in enumerate(row):
        wt=fwt[l]
        ty,_,_,u,_=labels(W)[l]
        if ty in ('O','M'):
            hit=[d for d in set(range(6))-set(W) if wt[d]]
            if len(hit)+(ty=='M')>=2:continue
            if hit:
                f=Mark(A[hit[0]],Z,A[u[1]],A[u[2]])
                if f.degrees()[1]!=2:return None
                wt=[int(r in u) for r in range(6)]
        H=nmod_poly([],p)
        for rr,weights in rows:
            prodres=nmod_poly([1],p)
            for g in rr:
                q=aspoly(f.resultant(g,1))
                if not q:
                    prodres=q
                    break
                prodres*=q
            if not prodres:continue
            for e,u,v in zip(S,wt,weights):
                if u*v:
                    prodres,rem=divmod(prodres,e**(u*v))
                    assert not rem,(e,u,v)
            H=H.gcd(prodres)
            if H.degree()==0:break
        if H.degree()>0:
            for h,m in H.roots():
                if not fibre(f,rows,int(h)).degree():
                    H=H//nmod_poly([-int(h),1],p)**m
        if H.degree()!=0:
            if record is not None:record.append((l,H))
            rec.append((l,H.degree()))
            if trace:print(W,l,H.degree(),[(next((b for b,a in enumerate(A) if proj(a)==int(r)),int(r)),m) for r,m in H.roots()])
    if any(d<0 for l,d in rec):return None
    return sum(d for l,d in rec),rec
def reduced(A,allrows):
    out={}
    for W,(rr,_,ms) in allrows.items():
        q=[]
        weights=[]
        for l,f in enumerate(rr):
            ty,_,_,u,_=labels(W)[l]
            wt=ms[l]
            if ty in ('O','M'):
                hit=[d for d in set(range(6))-set(W) if wt[d]]
                if len(hit)+(ty=='M')>=2:continue
                if hit:
                    f=Mark(A[hit[0]],Z,A[u[1]],A[u[2]])
                    assert f.degrees()[1]==2
                    wt=[int(r in u) for r in range(6)]
            q.append(f)
            weights.append(wt)
        out[W]=q,[sum(w) for w in zip(*weights)]
    return out


def check6(P,A,bound=4):
    rr=rows(P,A)
    by=lambda b:sum(len(set(b)&set(u)) for u in rr)
    best=None
    rd=reduced(A,rr)
    for b in sorted(rr,key=by):
        w=runseed(A,rr,b,False,rd)
        if w is None:continue
        if best is None or w[0]<best[0]:best=(w[0],b,w[1])
        if best[0]<=bound:return best
    return best
def audit(start=0,end=20000):
    pp=reps()
    for r in range(start,min(end,len(pp))):
        P=pp[r]
        seed,S=sample(P)
        assert seed!=None
        D=[]
        for z,A in enumerate(S):
            ans=check6(P,A)
            if not ans:
                print('FAIL',r,P,seed,z,ans,flush=True)
            D.append('?' if not ans else ''.join(str(j) for j in ans[1])+'='+str(ans[0]))
        print(r,*P[0],*P[1],seed,len(S),*D,flush=True)
if __name__=='__main__':audit(*map(int,sys.argv[1:]))

