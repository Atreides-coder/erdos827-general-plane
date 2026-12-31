from Erdos827ConicAnti import *
from functools import lru_cache
@cache
def antipoly(i,r):
    A,K,_,_=info0(i)
    q,B=K[r];assert q.ty=='H'
    if len(q.on)==4:return nmod_poly([],p)
    m=M[i]
    row=antirows(i,r)
    zz,F=anchor(i,r)
    G=nmod_poly([],p)
    for V,U in row.items():
        g=prod(U.values())
        for a in q.obs:
            b,=set(q.obs)-{a}
            n=sum(vanish(m,(q,q),E,a,b)+sum(mass(m,q,j,E,h) for j,h in [(5,a),(6,b)]if j in through(E))for E in U)
            g,v=divmod(g,nmod_poly([-F[a],1],p)**n)
            assert not v
        G=G.gcd(g)
    assert G
    return G
@cache
def selfrows(i,r):
    m=M[i]
    A,K,seed,j=info0(i)
    q,B=K[r]
    assert q.ty=='H'
    rr,co,F=raw(A,(q,q),(B,B),(dirs(r),dirs(r)),m)
    out={}
    for V,row in rr.items():
        out[V]={}
        for E,f in row.items():
            n=mult0(E,5,6)
            if n:
                f,v=divmod(f,(s-t)**n);assert not v
            out[V][E]=f
    return out
@cache
def singlecap(i,r,u):
    q=unpack(u)
    typ,b=state(i,r,u)
    if typ in ('n','d','c')and onetime(i,b):return 1
    for V,row in selfrows(i,r).items():
        if not any(not aspoly(f.compose(s,s))%q for f in row.values()):
            return q.degree()
    return 20
def cntanti(i,r,u):
    G=antipoly(i,r)
    if not G:return 20
    n=0;H=unpack(u)
    while not G%H:n+=H.degree();G=G//H
    return n
@cache
def opposite(i,r,u):
    A,K,_,_=info0(i)
    sp0,B=K[r]
    (Z,W,D),F=anchor(i,r)
    a=sp0.on[0]
    # Modulo u, solve for the parameter having the opposite homogeneous point.
    z=(2*B[0][0]-A[a][0])*D-Z
    w=(2*B[0][1]-A[a][1])*D-W
    beta,gamma,h=dirs(r)
    num=gamma*z-beta*w;den=w-h*z
    t0=unpack(u)
    if not num%t0 and not den%t0:return (-F[a]%p,1)
    if not den%t0:return None
    if t0.degree()==1:
        x=(-u[0])%p
        return (-divp(num(x),den(x))%p,1)
    ns=poly(num%t0,False);ds=poly(den%t0,False)
    q=aspoly((poly(t0,True)).resultant(s*ds.compose(t,s)-ns.compose(t,s),1))
    return key(sf(q))
@cache
def newcap(i,r,us):
    sp0=info0(i)[1][r][0]
    if sp0.ty!='H':return 1
    n0=6-len(sp0.on)
    cnt=0;pair=0
    for v in us:
        a=singlecap(i,r,v);cnt+=a
        if opposite(i,r,v) in us:pair+=min(a,cntanti(i,r,v))
    return min(cnt,n0+min(n0,pair//2))
def refined(i,U):
    groups=defaultdict(set)
    for r,f in U:groups[r].add(f)
    return sum(newcap(i,r,frozenset(L))for r,L in groups.items())
def record_edges(i):
    ed=[]
    for (r,h),li in read(i).items():
        if isinstance(li,str):continue
        q,_=filtered(i,r,h,li)
        ed+=q
    out=Path('Erdos827FibreWork/G%02d'%i)
    out.write_text(json.dumps(ed,separators=(',',':')))
    return ed
def load_edges(i):
    out=Path('Erdos827FibreWork/G%02d'%i)
    if not out.exists():return record_edges(i)
    return [((r,tuple(u)),(h,tuple(v)))for (r,u),(h,v) in json.loads(out.read_text())]
def newstat(i,debug=1,extra=None):
    E=load_edges(i)
    if extra:E=extra(i,E)
    cl=[(refined(i,U),U)for U in cliques(E)]
    bad=[(v,U)for v,U in cl if v>=8]
    print(i,'all',len(cl),'max',max(v for v,U in cl),'survive',len(bad),flush=True)
    for w,U in sorted(bad,reverse=True)[:debug]:
        by=defaultdict(set)
        for r,f in U:by[r].add(f)
        print(w,[(r,newcap(i,r,frozenset(L)),[(state(i,r,v)[0],singlecap(i,r,v),cntanti(i,r,v) if opposite(i,r,v)in L else '-')for v in L]if info0(i)[1][r][0].ty=='H'else list(map(lambda v:state(i,r,v)[0],L)))for r,L in sorted(by.items())],flush=True)
    return bad
if __name__=='__main__':
    for i in list(map(int,sys.argv[1:]))or range(len(M)):newstat(i,3)

