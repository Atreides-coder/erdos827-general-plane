"""Capacity of all cliques in the special-fibre graph.
An actual set of new points determines a clique of residue orbits."""
from Erdos827PoleRatio import *
from itertools import chain
from Erdos827ThreeJoint import duplicate
@cache
def anchor(i,r):
    A,K,_,_=info0(i);ss,B=K[r]
    X,F=param(A,ss,B,s,dirs(r))
    return tuple(aspoly(q)for q in X),{j:int(aspoly(q).roots()[0][0])for j,q in F.items()}
@cache
def state(i,r,v):
    if len(v)>2:return ('e',len(v)-1)
    x=(-v[0])%p
    D,F=anchor(i,r)
    for a,w in F.items():
        if x==w:return ('a',a)
    z,w,d=(int(q(x))for q in D)
    if not d:return ('p',x)
    y=divp(z,d),divp(w,d)
    A=info0(i)[0]
    if not gp(A+[y]):return ('d',y)
    if not validate(A+[y]):return ('c',y)
    return ('n',y)
@cache
def onetime(i,y):
    return not duplicate(info0(i)[0],y)
def canopp(i,r,us):
    A,K,_,_=info0(i)
    sp0,B=K[r]
    (Z,W,D),F=anchor(i,r)
    u,v,h=dirs(r)
    a=sp0.on[0]
    # inverse of parameter by the direction from anchor a
    z=(2*B[0][0]-A[a][0])*D-Z
    w=(2*B[0][1]-A[a][1])*D-W
    num=v*z-u*w;den=w-h*z
    for f in us:
        t0=unpack(f)
        if not num%t0 and not den%t0:
            if (-F[a]%p,1) in us:return True
        else:
            for g in us:
                if len(g)!=len(f):continue
                a0=nmod_poly([],p)
                for j,b0 in enumerate(g):
                    a0+=b0*num**j*den**(len(g)-1-j)
                if not a0%t0:return True
    return False
def cap(i,r,us):
    sp0=info0(i)[1][r][0]
    if sp0.ty!='H':return 1
    n0=6-len(sp0.on)
    lim=n0*(1+int(canopp(i,r,us)))
    c=0
    for v in us:
        typ,x=state(i,r,v)
        if typ in ('c','d','n')and onetime(i,x):
            c+=1
        else:return lim
    return min(c,lim)
def group(i,U):
    by=defaultdict(set)
    for r,f in U:by[r].add(f)
    return sum(cap(i,r,B)for r,B in by.items())
def cliques(edges):
    pts=sorted(set(chain.from_iterable(edges)))
    code={P:j for j,P in enumerate(pts)}
    N=[0]*len(pts)
    for P,Q in edges:
        a,b=code[P],code[Q]
        assert a!=b
        N[a]|=1<<b;N[b]|=1<<a
    for a,b in C(range(len(pts)),2):
        if pts[a][0]==pts[b][0]:
            N[a]|=1<<b;N[b]|=1<<a
    def ids(bits):
        while bits:
            bit=bits&-bits
            bits-=bit
            yield bit.bit_length()-1
    def bk(W,P,X):
        if not P:
            if not X:yield W
            return
        v=max(ids(P|X),key=lambda j:(P&N[j]).bit_count())
        for j in ids(P&~N[v]):
            yield from bk(W+[pts[j]],P&N[j],X&N[j])
            P^=1<<j;X|=1<<j
    yield from bk([],2**len(pts)-1,0)
def filtered(i,r,h,li,mode=True):
    rr,co,F,A,ss=prepare(i,r,h)
    K=info0(i)[1]
    out=Counter()
    E=[]
    for u,v in li:
        a,b=state(i,r,u);c,d=state(i,h,v)
        x,y=(-u[0])%p,(-v[0])%p
        if a==c=='a' and tangent(M[i],ss,rr,b,d,x,y):continue
        if a==c=='p' and poleban(rr,co,A,ss,x,y):continue
        if a==c and a in ('c','d','n') and b==d and onetime(i,b):continue
        out[a+c]+=1
        E.append(((r,u),(h,v)))
    return E,out
def status(i,limit=8,verbose=0):
    A,K,seed,j=info0(i)
    E=[];c0=Counter()
    rows=read(i)
    miss=[]
    for r,h in C(range(len(K)),2):
        li=rows.get((r,h))
        if type(li)!=list:
            miss.append((r,h));continue
        q,ct=filtered(i,r,h,li)
        E+=q;c0+=ct
    groups=[]
    for U in cliques(E):
        w=group(i,U)
        groups.append((w,U))
    bad=[(w,U)for w,U in groups if w>=limit]
    print('shape',i,'miss',miss,'contacts',len(E),c0,'weights',sorted(Counter(w for w,u in groups).items()),flush=True)
    if verbose:
        print('units',' '.join(str(r)+q.ty+''.join(map(str,q.on))for r,(q,b) in enumerate(K)))
        for w,U in sorted(bad,reverse=True)[:verbose]:
            print(w,[(r,state(i,r,v)) for r,v in sorted(U)][:20])
    return bad
if __name__=='__main__':
    for i in map(int,sys.argv[1:]):status(i,8,4)

