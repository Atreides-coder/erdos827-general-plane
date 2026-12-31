from itertools import combinations as C
from flint import nmod_mpoly_ctx,nmod_poly
import sys
p=1000003
R=nmod_mpoly_ctx.get(('s','t'),p)
s,t=R.gens()
k=1729
Z=s+k*t,t
def sub(A,B):return A[0]-B[0],A[1]-B[1]
def sq(A,B):return (A[0]-B[0])*(A[1]-B[1])
def area(A,B,D):return (A[0]-D[0])*(B[1]-D[1])-(B[0]-D[0])*(A[1]-D[1])
def RR(a,b,c):
    return sq(a,b)*sq(a,c)*sq(b,c)*pow(int(area(a,b,c)),-2,p)%p
def Mark(a,b,c,d): # obs a,b fixed base cd
    return (c[0]-a[0])*(c[0]-b[0])*(d[1]-a[1])*(d[1]-b[1])-(d[0]-a[0])*(d[0]-b[0])*(c[1]-a[1])*(c[1]-b[1])
def good(B):
    return len(set(RR(*q) for q in C(B,3)))==4
def make(B):
    L=[]
    for a,b in C(B,2):
        d,e=[x for x in B if x not in (a,b)]
        q=sq(a,b)%p*sq(a,Z)*sq(b,Z)
        for c in [d,e]:
            L.append(Mark(a,b,c,Z))
            L.append(Mark(c,Z,a,b))
        for u in (a,b):
            L.append(q-RR(u,d,e)*area(a,b,Z)**2)
        if a==B[0]:
            L.append(q*area(d,e,Z)**2-sq(d,e)%p*sq(d,Z)*sq(e,Z)*area(a,b,Z)**2)
    return L
def aspoly(f):
    dd=f.to_dict()
    return nmod_poly([int(dd.get((i,0),0)) for i in range(1+int(f.total_degree()))],p)

from functools import cache
import Erdos827FourParam as ep
def proj(a):return (a[0]-k*a[1])%p
def tri(*a):return tuple(sorted(a))
@cache
def labels(B):
    # kind, (total degree, separate degree), compulsory points, two triples. -1 = Y
    L=[]; y=-1
    for a,b in C(B,2):
        d,e=[x for x in B if x not in (a,b)]
        for c in [d,e]:
            L.append(('H',(2,2),{a:1,b:1,c:1},tri(a,c,y),tri(b,c,y)))
            L.append(('M',(2,1),{a:1,b:1},tri(a,b,y),tri(a,b,c)))
        for u in (a,b):
            L.append(('O',(4,2),{a:2,b:2},tri(a,b,y),tri(u,d,e)))
        if a==B[0]:
            L.append(('G',(6,4),{q:2 for q in B},tri(a,b,y),tri(d,e,y)))
    return L
W=tuple(range(4))
def equality(i,j):
    rel={q:q for q in C(range(6),3)}
    def join(u,v):
        a,b=rel[u],rel[v]
        for h in rel:
            if rel[h]==b:rel[h]=a
    P=sorted(ep.counts)[i]
    for (a,b),(c,d) in zip(P,ep.base(P)):
        join(tri(a,c,d),tri(b,c,d))
    def at(t,r):return tuple(sorted(r if a==-1 else a for a in t))
    _,_,_,u,v=labels(W)[j]
    join(at(u,5),at(v,5))
    def masses(B):
        return [tuple(l.get(a,0) if a in B else int(rel[at(u,a)]==rel[at(v,a)])
                  for a in range(6)) for _,_,l,u,v in labels(B)]
    return masses
def validate(A):
    if len(set(map(proj,A)))!=len(A):return False
    if any(sq(a,b)%p==0 for a,b in C(A,2)):return False
    if any(area(*q)%p==0 for q in C(A,3)):return False
    for a,b,c,d in C(A,4):
        if (sq(a,d)*area(b,c,d)-sq(b,d)*area(a,c,d)+sq(c,d)*area(a,b,d))%p==0:return False
    return True
@cache
def getbase(i,seed):
    _,h,sig,A=next(ep.branches(i,p,seed))
    assert good(A[:4]) and validate(A)
    P=sorted(ep.counts)[i]
    for (a,b),(c,d) in zip(P,ep.base(P)):
        assert Mark(A[a],A[b],A[c],A[d])%p==0
    return A,make(A[:4])
def kind(i,j):
    ty=labels(W)[j][0]
    if ty in ('M','O') and equality(i,j)(W)[j][4]:
        return 'ban' if ty=='M' else 'reflect'
    return 'plain'
def samples(i,j,seed,limit=140):
    A,F=getbase(i,seed)
    _,(d,b),_,u,v=labels(W)[j]
    f=F[j]
    if kind(i,j)=='reflect':
        f=Mark(A[4],Z,A[u[1]],A[u[2]])
        b=1
    for h in range(17,limit):
        r=aspoly(f.compose(R.constant(h)-k*s,s))
        if r.degree()!=b:continue
        roots=r.roots()
        if len(roots)!=b:continue
        X=sorted((h,int(q)) for q,n in roots)
        if all(validate(A+[x]) and not F[j](proj(x),x[1]) and
               sum(not g(proj(x),x[1]) for g in F)==1 for x in X):
            return X
    return []


def checkrow(row):
    # Binary highest part, plus two isotropic charts in original z,w
    top=zinf=winf=nmod_poly([1],p)
    for f,(_, (d,b),*_) in zip(row,labels(W),strict=True):
        assert f.total_degree()==d and f.degrees()[1]==d
        h=f.compose(s-k*t,t).to_dict()
        def poly(terms):return nmod_poly([int(h.get(a,0)) for a in terms],p)
        u=poly((j,d-j) for j in range(d-b,b+1))
        assert u[0] and u[b*2-d]
        top*=u
        zinf*=poly((b,j) for j in range(d-b+1))
        winf*=poly((j,b) for j in range(d-b+1))
    return top,zinf,winf
def fibre(f,rows,h):
    def spec(q):
        return aspoly(q.compose(R.constant(h),s))
    D=spec(f)
    for row,_ in rows:
        U=nmod_poly([1],p)
        for g in row:U=U*spec(g)%D
        D=D.gcd(U)
        if D.degree()==0:break
    return D
def check(i,j,A,x,F,debug=False):
    P=A+[x]
    B=[h+(5,) for h in C(range(5),3) if good([P[a] for a in h+(5,)])]
    masses=equality(i,j)
    fweights=masses(W)
    S=[nmod_poly([-proj(a),1],p) for a in P]
    rows=[]; inf=checkrow(F)
    for b in reversed(B):
        rr=make([P[a] for a in b])
        inf=tuple(u.gcd(v) for u,v in zip(inf,checkrow(rr)))
        rows.append((rr,[sum(q) for q in zip(*masses(b))]))
    if any(h.degree() for h in inf):return ('inf',str(inf))
    rec=[]
    for l,f in enumerate(F):
        wt=fweights[l]
        ty,_,_,u,_=labels(W)[l]
        if ty in ('O','M'):
            hit=[d for d in (4,5) if wt[d]]
            if len(hit)+(ty=='M')>=2:continue
            if hit:
                f=Mark(P[hit[0]],Z,P[u[1]],P[u[2]])
                assert f.degrees()[1]==2
                wt=[int(r in u) for r in range(6)]
        H=nmod_poly([],p)
        for row,weights in rows:
            prodres=nmod_poly([1],p)
            for g in row:
                q=aspoly(f.resultant(g,1))
                if not q:
                    prodres=q
                    break
                prodres*=q
            if not prodres:continue
            for e,u,v in zip(S,wt,weights):
                if u*v:
                    prodres,rem=divmod(prodres,e**(u*v))
                    assert not rem,(i,j,l,e,u,v)
            H=H.gcd(prodres)
            if H.degree()==0:break
        if H.degree()>0:
            for h,m in H.roots():
                if not fibre(f,rows,int(h)).degree():
                    H=H//nmod_poly([-int(h),1],p)**m
        if i in (21,24) and j==21 and H.degree()!=0:
            y=tuple((a+b-c)%p for c,a,b in zip(*A[:3]))
            assert H.degree()==1 and not H(proj(y))
            D=fibre(f,rows,proj(y))
            assert D.degree()==1 and not D(y[1])
            for a,b in ((1,3),(2,4)):
                q=[A[0],A[a],A[b],x]
                assert good(q)
                assert [ix for ix,g in enumerate(make(q)) if not g(proj(y),y[1])]==[28]
                assert labels((0,a,b,5))[28][3:]==(tri(a,5,-1),tri(0,a,5))
        if H.degree()!=0:
            rec.append((l,H.degree()))
            if debug:print(l,H.degree(),[(next((b for b,a in enumerate(P) if proj(a)==int(r)),int(r)),m) for r,m in H.roots()])
    if any(d<0 for l,d in rec):return ('zero',rec)
    return sum(d for l,d in rec),rec


def expected(i,j):
    if i in (21,24) and j==21:return [13,21,22,33]
    if i in (21,24) and j==38:return [13,16,23]
    if i==21 and j==11:return [7,16]
    if labels(W)[j][0]=='H' and equality(i,j)(W)[j][4]:return [j]
    return []
def audit(i,j):
    if kind(i,j)=='ban':
        print(i,j,'ban',flush=True)
        return True
    last=None
    for seed in range(24):
        xx=samples(i,j,seed)
        if not xx:continue
        A,F=getbase(i,seed)
        rec=[check(i,j,A,x,F) for x in xx]
        if all(isinstance(q,int) and d==[(l,1) for l in expected(i,j)] for q,d in rec):
            if expected(i,j)==[j]:
                _,_,m,v,w=labels(W)[j]
                a,b=sorted(set(v)^set(w))
                c,=set(m)-{a,b}
                assert (sq(A[c],A[a])-sq(A[c],A[b]))%p
                for x in xx:
                    y=tuple((u+v-r)%p for u,v,r in zip(A[a],A[b],x))
                    Q=A+[x,y]
                    assert validate(Q)
                    assert all(len({RR(*t) for t in C(q,3)})<10 for q in C(Q,5))
            print(i,j,seed,xx[0][0],','.join(str(x[1]) for x in xx),','.join(str(q) for q,d in rec),';'.join(str(d).replace(' ','') for q,d in rec),flush=True)
            return True
        last=rec
    print('FAIL',i,j,last,flush=True)
    return False
if __name__=='__main__':
    types=[i for i,P in enumerate(sorted(ep.counts)) if ep.good(P)=='ok' and i!=23]
    assert len(types)==19
    if len(sys.argv)>1:types=list(map(int,sys.argv[1:]))
    L=[audit(i,j) for i in types for j in range(39)]
    assert all(L)

