"""Simultaneous specializations for the two missing outer triangles.
Run the additional common-observer test in Erdos827BridgeH.py as well.
"""
from Erdos827ThreePair import *
from itertools import permutations,product
from flint import fmpz
assert __debug__ and fmpz(p).is_prime()
I=tuple(range(5))
M=[(12,18),(3,12),(3,13),(0,20),(0,18),(0,14)]
def zmarks(m):
    return [((0,2,3),(1,2,3)),*(label(h,4) for h in m)]
def canonical(z):
    return min(tuple(sorted(tuple(sorted(tuple(sorted(f[i]for i in t)) for t in e)) for e in z)) for f in permutations(I))
def data(m):
    z=zmarks(m)
    L=[set(x)|set(y) for x,y in z];ab=set.intersection(*L)
    T=[x for x in C(I,3) if not any(x in e for e in z) and len(ab.intersection(x))==1]
    return ab,T
@cache
def eqtable(edges,n=6):
    eq={q:q for q in C(range(n),3)}
    for x,y in edges:
        a,b=eq[x],eq[y]
        for h in eq:
            if eq[h]==b:eq[h]=a
    return eq
def samples(m):
    for seed in range(600):
        pp=positions(seed,m)
        if not pp:continue
        As=[base(seed)+[x] for x in pp]
        if not all(validate(A) and len({RR(*a) for a in C(A,3)})==7 for A in As):continue
        yield seed,As
def circle(A,T,c):
    a,b=[i for i in T if i!=c]
    h=Mark(A[c],(s,t),A[a],A[b]).to_dict()
    assert all(max(x)<=1 for x in h)
    N,D=[nmod_poly([(-1 if j==0 else 1)*int(h.get((i,j),0)) for i in (0,1)],p) for j in (0,1)]
    assert D.degree()==1 and not N.gcd(D).degree()
    return N,D
def win(m,T):
    u,=data(m)[0].intersection(T)
    return tuple(i for i in I if i!=u)
@cache
def start(W,A):
    return [f.compose(s-k*t,t).to_dict() for f in make(list(A))]
def prep(m,T,c,j):
    u,=data(m)[0].intersection(T)
    W=win(m,T)
    kind,(_,bideg),mult,ts,us=labels(W)[j]
    eq=eqtable(tuple(zmarks(m)))
    if kind in ('O','M'):
        hit=[i for i in I if i not in ts and eq[tri(*ts[1:],i)]==eq[us]]
        assert len(hit)>=int(kind=='M')
        if len(hit)>=2:return 'two',None
        if hit:
            # The known old observer can be outside the window.
            h,=hit
            bideg=1
            us=tri(*ts[1:],h)
            mult={i:1 for i in ts[1:]}
            kind='M'
    if kind=='M' and set(ts)^set(us)=={-1,c} and len(set(us)|set(T))==4:
        return 'common',None
    wt=mult.copy()
    # Old observer u may turn a mixed equality into an identity by transitivity.
    if u not in wt and -1 in set(ts)|set(us) and u not in ts and u not in us:
        l,r=(tri(*(u if i==-1 else i for i in q))for q in (ts,us))
        if eq[l]==eq[r]:wt[u]=1
    if kind=='H':
        obs=set(ts)^set(us)
        if c in obs and obs<=set(T):
            o,=obs-{c}
            b,=(set(ts)&set(us))-{-1}
            if eq[tri(u,b,c)]==eq[tri(u,b,o)]:
                assert wt[o]==1
                wt[o]=2
    return 'use',(kind,bideg,wt,ts,us)
def pull(A,m,T,c,j,ND=None):
    tag,rec=prep(m,T,c,j)
    if tag!='use':return tag,None
    kind,bideg,mult,ts,us=rec
    if kind=='M':
        h,=set(us)-set(ts)
        g=Mark(A[h],(s,t),A[ts[1]],A[ts[2]]).to_dict()
    else:
        W=win(m,T)
        g=start(W,tuple(A[i]for i in W))[j]
    assert all(max(e,f)<=bideg for e,f in g)
    N,D=circle(A,T,c) if ND is None else ND
    f0=nmod_poly([0,1],p)
    F=sum((int(v)*f0**e*N**f*D**(bideg-f)for (e,f),v in g.items()),nmod_poly([],p))
    if F.degree()!=2*bideg or F.gcd(D).degree():return 'drop',None
    for i in T:
        if i!=c and i in mult:
            F,r=divmod(F,(f0-A[i][0])**mult[i])
            assert not r
    # Forced fourth point of the parallelogram 0,3,1,X lies on (124).
    if m in [(0,20),(0,18)] and (T,c,j)==((0,1,3),3,14):
        assert set(ts)^set(us)=={0,4} and set(ts)&set(us)=={-1,2}
        F,r=divmod(F,f0-((A[0][0]+A[1][0]-A[3][0])%p))
        assert not r
    return 'use',F
def calc(A,m,T,c):
    out=[]
    ND=circle(A,T,c)
    for j in range(39):
        tag,F=pull(A,m,T,c,j,ND)
        assert tag!='drop',(m,T,c,j)
        if tag=='use' and F.degree():out.append((j,F))
    return out

def poly(g,y):
    return R.from_dict({((0,i) if y else (i,0)):int(a)for i,a in enumerate(g)if a})
def lift(A,T,c,y):
    a,b=circle(A,T,c)
    return (t if y else s,poly(a,y),poly(b,y))
one=R.constant(1)
def witnesses(A,P,Q,U):
    B=[(R.constant(x),R.constant(y),one)for x,y in (A[i]for i in U)]+[P,Q]
    def ax(i,j):return B[i][0]-B[j][0]
    def by(i,j):return B[i][1]*B[j][2]-B[j][1]*B[i][2]
    def md(i,j):return ax(i,j)*by(i,j)
    def det(i,j,h):return ax(i,h)*by(j,h)*B[i][2]-ax(j,h)*by(i,h)*B[j][2]
    out=[]
    for a,b in C(C(I,3),2):
        x=set(a)&set(b)
        if len(x)==2:
            c,d=x;i,j=set(a)^set(b)
            out.append(ax(c,i)*ax(c,j)*by(d,i)*by(d,j)*B[c][2]**2-ax(d,i)*ax(d,j)*by(c,i)*by(c,j)*B[d][2]**2)
        else:
            i,=x;j,h=set(a)-x;l,r=set(b)-x
            out.append(md(i,j)*md(i,h)*md(j,h)*det(*b)**2-md(i,l)*md(i,r)*md(l,r)*det(*a)**2)
    assert len(out)==45
    return out
def picked(m):
    uv,T=data(m)
    return next((x,y)for x,y in C(T,2) if uv.intersection(x)==uv.intersection(y))


def trial(m,A,T,c,U,d,debug=False,record=None):
    P,Q=lift(A,T,c,False),lift(A,U,d,True)
    def opts(T,c):
        q=calc(A,m,T,c)
        assert q is not None
        return [(j,g)for j,g in q ]
    xopts,yopts=opts(T,c),opts(U,d)
    F=prod(g for j,g in xopts)
    assert all(F(a[0]) for a in A)
    F=F//F.gcd(F.derivative())
    unions={}
    for j,g in yopts:
        assert all(g(a[0])for a in A)
        for h,e in g.factor()[1]:
            unions.setdefault(tuple(map(int,h)),[]).append(j)
    Y=prod(g for j,g in yopts)
    Mx=F.gcd(Y)
    n,e=circle(A,T,c)
    nn,ee=circle(A,U,d)
    diag=Mx.gcd(n*ee-nn*e)
    assert not diag.degree(),(m,T,c,U,d,diag)
    cur={h:F for h in unions}
    uv=data(m)[0]
    order=sorted(C(I,3),key=lambda V:(V==T or V==U,len(uv&set(V))))
    if record is not None:record.append((F.degree(),sum(len(h)-1 for h in unions)))
    for V in order:
        wit=witnesses(A,P,Q,V)
        for h,G in list(cur.items()):
            y=poly(nmod_poly(list(h),p),True)
            H=nmod_poly([1],p)
            for f in wit:
                u=aspoly(f.resultant(y,1))
                H=H*u%G
                if not H:break
            G=G.gcd(H)
            if G.degree()<=0:del cur[h]
            else:cur[h]=G
        if record is not None:record.append(sum((len(h)-1)*G.degree() for h,G in cur.items()))
        if debug:print(V,len(cur),sum(z.degree()for z in cur.values()))
        if not cur:break
    if debug:
        for h,G in cur.items():
            print('resid',h,unions[h],G,[i for i,g in xopts if g.gcd(G).degree()])
    return cur


def check_cover():
    sig={canonical(zmarks(m)):m for m in M}
    assert len(sig)==6
    cnt=Counter()
    for bases in product(*(C(set(I)-{i},2) for i in (2,3,4))):
        # observer pair and base each distinct across the three faces
        obs=[set(I)-{i}-set(a) for i,a in enumerate(bases,2)]
        if len(set(bases))<3 or len({tuple(sorted(a))for a in obs})<3:continue
        z=[tuple(tri(*a,h) for h in o)for a,o in zip(bases,obs)]
        if not all(any((0,1,h) in e for e in z)for h in (2,3,4)):continue
        m=sig[canonical(z)];cnt[m]+=1
    assert set(cnt)==set(M)
    print('nonrepeating labels and all three internal triangles covered:',[(m,cnt[m])for m in M])
def plaincheck(A,Q,W):
    # Independently check the numerical correspondence of labels at a test point.
    for l,(ty,_,_,x,y) in enumerate(labels(W)):
        def a(i):return Q if i==-1 else A[i]
        h=make([A[i]for i in W])[l]
        f=int(h(proj(Q),Q[1]))
        if ty in ('H','M'):
            if ty=='H':
                aa,bb=sorted(set(x)^set(y));cc,=set(x)&set(y)-{-1}
                r=Mark(a(aa),a(bb),a(cc),Q)
            else:r=Mark(a(next(iter(set(y)-set(x)))),Q,a(x[1]),a(x[2]))
        else:
            aa=[a(i)for i in x];bb=[a(i)for i in y]
            r=(RR(*aa)-RR(*bb))*area(*aa)**2
            if ty=='G':r*=area(*bb)**2
        assert (f-r)%p==0
def audit():
    check_cover()
    cases=0
    for m in M:
        seed,As=next(samples(m))
        uv,unused=data(m)
        pairs=[(T,U) for T,U in C(unused,2) if win(m,T)==win(m,U)]
        assert pairs
        print('mark labels, seed, branches, passive T, pairs',m,seed,len(As),unused,len(pairs))
        for i,A in enumerate(As):
            for u in sorted(uv):plaincheck(A,(97,101),tuple(v for v in I if v!=u))
            for T,U in pairs:
                cap=[0]*11
                for c,d in product(T,U):
                    rec=[]
                    assert not trial(m,A,T,c,U,d,record=rec),(m,i,T,c,U,d)
                    assert not rec[-1]
                    cap[0]+=prod(rec[0])
                    for j,n in enumerate(rec[1:],1):cap[j]+=n
                    cases+=1
                print(' ',i,T,U,cap[:cap.index(0)+1],flush=True)
    print('joint tests',cases,'all empty')
if __name__=='__main__':audit()

