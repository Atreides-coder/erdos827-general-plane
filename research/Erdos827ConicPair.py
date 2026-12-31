"""Couple two common supports of a generic triple-mark window."""
from Erdos827IsoAudit import *
from itertools import combinations_with_replacement as multic
Spec=namedtuple('Spec','ty obs base on lab')
@cache
def conics(m):
    R0=eqtable(tuple(zmarks(m)))
    out=[]
    for l in range(39):
        q=info(m,0,l)
        if not q:continue
        f,g=q.edge
        if (f,R0[g]) not in common(m) and not sharedH(m,q):continue
        if q.ty=='H':
            a,b=obase(q.edge)
            c,=b-{5}
            occ=tuple(sorted(a | {c} | (data(m)[0] if sharedH(m,q) else set())))
            out.append(Spec('H',tuple(sorted(a)),(c,),occ,l))
        else:
            a=tuple(sorted(set(f)-{5}))
            assert q.ty in ('M','O')
            out.append(Spec(q.ty,g,a,a,l))
    return out
def plus(P,Q):return tuple((x+y)%p for x,y in zip(P,Q))
def minus(P,Q):return tuple((x-y)%p for x,y in zip(P,Q))
def mul(A,k):return tuple((a*k)%p for a in A)
def center(x,y,z):
    # center of real Euclidean circle in isotropic coordinates
    a,b=minus(y,x);c,d=minus(z,x)
    r=pow((b*c-a*d)%p,-1,p)
    v=plus(x,((a*b*c-c*d*a)*r,(c*d*b-a*b*d)*r))
    assert sq(x,v)%p==sq(y,v)%p==sq(z,v)%p
    return v
def circlecenters(A,spec):
    a,b=map(A.__getitem__,spec.base)
    rr=-RR(*[A[i]for i in spec.obs])%p
    if spec.ty=='M':
        E=center(*(A[i]for i in spec.obs))
        return [minus(plus(a,b),E)]
    m=(pow(4,-1,p)-rr*pow(sq(a,b),-1,p))%p
    if not m:return []
    x0=pow(m,(p+1)//4,p)
    if x0*x0%p!=m:return []
    u,v=minus(a,b)
    cen=mul(plus(a,b),pow(2,-1,p))
    C=[plus(cen,mul((u,-v),d))for d in [x0,-x0]]
    assert all(sq(a,c)%p==sq(b,c)%p==rr for c in C)
    return C
def branch(A,spec):
    # centered equation L1*z^2+L2*z*w+L3*w^2=nonzero
    if spec.ty=='H':
        a,b=map(A.__getitem__,spec.obs)
        c=A[spec.base[0]]
        m0=mul(plus(a,b),pow(2,-1,p))
        u,v=minus(c,m0)
        x,y=minus(a,m0)
        co=((v*v-y*y)%p,0,(x*x-u*u)%p)
        if not co[0]*co[2] or not (co[0]*u*u+co[2]*v*v)%p:return []
        return [(m0,co)]
    return [(c,(0,1,0)) for c in circlecenters(A,spec)]
def param(A,spec,B,S,uv0=(23,43)):
    c,co=B
    h=spec.on[0]
    z0,w0=A[h]
    g,k0=minus(A[h],c)
    a,b,d=co
    L1,L2=(2*a*g+b*k0)%p,(b*g+2*d*k0)%p
    u,v=S+uv0[0],S*(uv0[2]if len(uv0)>2 else 1)+uv0[1]
    assert (uv0[1]-(uv0[2] if len(uv0)>2 else 1)*uv0[0])%p
    D=a*u**2+b*u*v+d*v**2
    P=L1*u+L2*v
    X=(z0*D-u*P,w0*D-v*P,D)
    F={}
    for i in spec.on:
        if i==h:r=P
        else:
            z,w=minus(A[i],A[h])
            r=z*v-w*u
        B0,B1=X[0]-A[i][0]*D,X[1]-A[i][1]*D
        assert not B0%r and not B1%r and r.total_degree()==1
        F[i]=r
    assert D.total_degree()==2
    return X,F
def form(B,E):
    def sub(i,j,k):return B[i][k]*B[j][2]-B[j][k]*B[i][2]
    a,b=obase(E)
    if len(b)==2:
        i,j=a;c,d=b
        return sub(c,i,0)*sub(c,j,0)*sub(d,i,1)*sub(d,j,1)-sub(d,i,0)*sub(d,j,0)*sub(c,i,1)*sub(c,j,1)
    def area0(t):
        i,j,k=t
        return sum(sub(a,b,0)*B[c][1] for a,b,c in [(i,j,k),(j,k,i),(k,i,j)])
    def dist(t):
        return prod(sub(i,j,k)for i,j in C(t,2)for k in (0,1))
    x,y=E
    return dist(x)*area0(y)**2*prod(B[i][2]**2 for i in set(y)-set(x))-dist(y)*area0(x)**2*prod(B[i][2]**2 for i in set(x)-set(y))
def mult0(E,i,a):
    obs,base=obase(E)
    if len(base)==2:return int({i,a}<=obs|base and {i,a}!=obs)
    return 2*int(any({i,a}<=set(q) for q in E))
@cache
def anchor_eq(m,spec,i):
    L=tuple(zmarks(m))
    if spec.ty=='H':
        for a,b in C(sorted(set(spec.on)-set(spec.obs))+[i],2):
            L+=((tri(a,b,spec.obs[0]),tri(a,b,spec.obs[1])),)
    else:L+=((tri(i,*spec.base),spec.obs),)
    return eqtable(L,n=7)
def mass(m,spec,i,E,a):
    # Specialize i to old anchor a. The other unknown remains on its forced locus
    n=mult0(E,i,a)
    if n or m is None:return n
    L=anchor_eq(m,spec,11-i)
    u,v=[tri(*(a if j==i else j for j in q))for q in E]
    if u==v or len(set(u))!=3 or len(set(v))!=3:return 0
    return int(L[u]==L[v])
def raw(A,specs,sel,uv=(23,43),m=None):
    coords=[(R.constant(a),R.constant(b),R.constant(1))for a,b in A]
    G=[]
    for spec,B,S in zip(specs,sel,[s,t]):
        X,F=param(A,spec,B,S,uv[len(G)]if type(uv[0]) is tuple else uv)
        coords.append(X)
        G.append(F)
    res={}
    @cache
    def fun(E):
        f=form(coords,E)
        if not f:return f
        obs,base=obase(E)
        for i in range(5,7):
            if i not in obs|base:continue
            if specs[i-5].ty!='H':
                d=2 if len(base)==1 else int(i in obs)
                if d:
                    f,r=divmod(f,coords[i][2]**d);assert not r
            for a,q in G[i-5].items():
                n=mass(m,specs[6-i],i,E,a)
                if n:
                    f,r=divmod(f,q**n);assert not r
        return f
    for V in C(I,3):
        r={}
        for E in C(C(V+(5,6),3),2):
            q=fun(E)
            if not q:break
            if q.total_degree():r[E]=q
            elif m is not None and type(uv[0]) is tuple:
                from Erdos827ConicProj import deg
                assert (deg(m,specs,E,5),deg(m,specs,E,6))==(0,0),(E,specs)
        else:res[V]=r
    return res,coords,G
def use(m,r,h):
    S=conics(m)
    specs=S[r],S[h]
    for seed,j,A in first(m):
        Bs=[branch(A,q)for q in specs]
        if any(not opt for opt in Bs):continue
        yield seed,j,A,specs,list(product(*Bs))
def seed(i,r,h,sel=0):
    m=M[i]
    a,b,A,ss,B=next(use(m,r,h))
    return A,ss,B[sel]
def reasons(G,F):
    out=[]
    for i,g in F.items():
        u=aspoly(g)
        n=0
        while G.degree()>=1 and not G%u:
            n+=1;G=G//u
        if n:out.append((i,n))
    return out,G
def check0(rr,base,debug=False):
    rows=[r for v,r in rr.items() if v!=base]
    rem=[]
    for E,f in rr[base].items():
        h=nmod_poly([],p)
        for row in rows:
            z=nmod_poly([1],p)
            for g in row.values():
                if f.degrees()[1]==g.degrees()[1]==0:continue
                a=aspoly(f.resultant(g,1))
                if not a:
                    z=a;break
                z=z*a if not h else z*(a%h)%h
            h=h.gcd(z)
            if h.degree()==0:break
        if h.degree()!=0:rem.append((E,h))
    return rem
def run(i,r,h,a0=0):
    A,ss,B=seed(i,r,h)
    print(ss)
    rr,coords,G=raw(A,ss,B)
    print('windows',[(v,len(row))for v,row in rr.items()])
    V=list(rr)[a0];print('pivot',V)
    R=check0(rr,V)
    for e,q in R:
        o,k0=reasons(q,G[0])
        print(''.join(map(str,e[0]))+':'+''.join(map(str,e[1])),q.degree(),o,[(x.degree(),n)for x,n in k0.factor()[1]]if k0 else '-',flush=True)
if __name__=='__main__':run(*map(int,sys.argv[1:]))

