from Erdos827TailChart import *
from time import perf_counter
def rawbounds(i):
    X=base(i)
    grids=[axes(X,l)for l in (0,1)]
    S={};common=[]
    for j,E in items(i):
        r=[]
        for c in (0,1):
            F=X.eliminate(*E,c)
            if not F:continue
            d={}
            for name,g in grids[c].items():
                num=order(F,g)
                if num:d[name]=num
            S[c,E]=d
        if (0,E) not in S or (1,E) not in S:common.append(j)
    return S,common
def guess(i,S):
    X=base(i)
    D=[{q:tuple(sorted(int(a)for a,n in f.roots()))for q,f in axes(X,l).items()if f.degree()==len(f.roots())}for l in (0,1)]
    H=defaultdict(dict)
    @cache
    def low0(f,key):
        return [low(X.fn(f),a,b)for a,b in product(D[0][key[0]],D[1][key[1]])]
    @cache
    def approx(e,key):
        g=X.fn(e)
        ax=[mkpoly(axes(X,l)[nm],l)for l,nm in enumerate(key)]
        for n in range(5):
            for j in range(n+1):
                d=g
                for k in range(n):d=d.derivative(int(k>=j))
                if not (d%ax[0])%ax[1]:continue
                return n
        return 5
    for j,E in items(i):
        for a in S.get((0,E),{}):
            for b in S.get((1,E),{}):
                if a in D[0]and b in D[1]:
                    g,w=[low0(e,(a,b))for e in E]
                    m=min(f[0]for f in g);n=min(f[0]for f in w)
                    if not m*n:continue
                    h=min(tg(z,w0)if z[0]==m and w0[0]==n else 0 for z,w0 in zip(g,w))
                    H[E][a,b]=(m,n,h)
                else:
                    m=approx(E[0],(a,b))
                    if not m:continue
                    n=approx(E[1],(a,b))
                    if n:H[E][a,b]=(m,n,0)
    return H
def bounds(i,H):
    B=defaultdict(Counter)
    for E,row in H.items():
        for (a,b),z in row.items():
            q=z[3]if len(z)==4 else z[0]*z[1]+z[2]
            B[0,E][a]+=q*degq(i,1,b)
            B[1,E][b]+=q*degq(i,0,a)
    return B
def auditW(i,H):
    J=Fixed(i)
    for e in use(i):assert J.equation(e)
    K=defaultdict(dict)
    for E,d in H.items():
        for ab,r0 in d.items():
            m0=J.cert(E,ab,r0)
            assert m0==r0,(i,E,ab,r0,m0)
            a=wt(J,E,ab,m0)
            K[E][ab]=(*m0,a)
    return K
def isotail(e,l,r,k):
    a=4+l;b=5-l;X={a,k};Y={a,b}
    obs,base0=obase(e)
    if len(base0)==1:return all(X<=set(t)or Y<=set(t)for t in e)
    i,j=base0
    return all(any({x,z}==(X if r==w else Y)for x,w in ((u,0),(v,1))for z in obs)for u,v in ((i,j),(j,i)))
def cross0(i,S,B,strict=True):
    X=base(i)
    U0={k:Counter(b)for k,b in B.items()}
    for l in (0,1):
        a=4+l;b=5-l
        k=FRQ[i][l]//6
        for d,nm in enumerate(('z'+str(k),'w'+str(k))):
            if nm not in axes(X,l):continue
            g=axes(X,l)[nm]
            assert g.degree()==len(g.roots())==degq(i,l,nm)
            P,Y=X.B[a],X.B[b]
            dr=1 if circle(X.f[1-l])else 2
            good=True
            for t0,n in g.roots():
                w=int(t0);z0,z1,d0=[int(f(w,w))for f in P]
                if not d0:good=False;break
                h0=poly1(Y[1-d]*d0-Y[2]*(z0,z1)[1-d],1-l)
                h0=h0//h0.gcd(X.den[1-l])
                if h0.degree()!=dr or h0.gcd(h0.derivative()).degree()!=0:good=False;break
                if any(h0.gcd(w0).degree()for w0 in axes(X,1-l).values()):good=False;break
            if not good:continue
            for j,E in items(i):
                if (l,E) not in S:continue
                if all(isotail(e,l,d,k)for e in E):
                    U0.setdefault((l,E),Counter())[nm]+=dr
    return U0
def deficit(i,S,B):
    hist=Counter();pairs=Counter();ind=set()
    for k,row in S.items():
        z=B.get(k,{})
        for key,n in z.items():assert n<=row.get(key,0),(i,k,key,n,row.get(key,0))
        D=Counter(row)-Counter(z)
        for tag,n in D.items():hist[tag,n]+=1
        if D:ind.add(k)
    for j,E in items(i):
        if (0,E)in ind and (1,E)in ind:pairs['both']+=1
        elif (0,E)in ind or (1,E)in ind:pairs['one']+=1
    return hist,pairs
DIR=Path('/tmp/827tw')
def encode(i,B):
    return [[l,[label(e)for e in E],dict(z)]for (l,E),z in sorted(B.items())if z]
def decode(i,root=DIR):
    return {(l,tuple(tuple(tuple(map(int,t0))for t0 in z.split(':'))for z in E)):Counter(q)for l,E,q in json.loads((root/str(i)).read_text())}
def run(i,put=False,trace=True):
    tm=perf_counter()
    S,common=rawbounds(i)
    H=guess(i,S)
    if trace:print('grid',i,FRQ[i],base(i).n,'rows',len(items(i)),len(H),'positions',sum(len(k0)for k0 in H.values()),'common',common[:10],round(perf_counter()-tm,2),flush=True)
    K=auditW(i,H)
    b=bounds(i,K)
    U=cross0(i,S,b)
    ha,pa=deficit(i,S,U)
    if trace:print('checked',i,'short',sum(ha.values()),dict(pa),ha.most_common(5),round(perf_counter()-tm,2),flush=True)
    if put:
        DIR.mkdir(exist_ok=True)
        (DIR/str(i)).write_text(json.dumps(encode(i,U),separators=(',',':'),default=int))
    return S,K,U
if __name__=='__main__':
    for i in map(int,sys.argv[1:]):run(i,True)
