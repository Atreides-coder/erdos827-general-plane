"""One-row upper bounds allowing equal reductions, no pairwise-distinctness assumption."""
from Erdos827TailSearch import *
from Erdos827ThreeJoint import duplicate,pairbad
def shortcap(B,rr,rd,poly):
    if not poly:return None
    if poly.degree()<=6:return int(poly.degree())
    pool=[];total=0
    for z0,ex in poly.roots():
        ex=int(ex);z0=int(z0)
        if ex<=1:continue
        D=ur([])
        for W in rr:
            V=ur([1])
            for f in rd[W][0]:
                w=aspoly(f.compose(xx(z0),s))
                if not D:V*=w
                else:V=V*w%D
                if not V:break
            D=D.gcd(V)
            if D.degree()==0:break
        if not D:continue
        if D.degree()==0:total+=ex;continue
        rs=D.roots()
        if sum(int(n)for w,n in rs)!=D.degree():continue
        p0=[]
        for w,n in rs:
            h=int(w)
            Q=((z0+fm.k*h)%p,h)
            if duplicate(B,Q):break
            p0.append(Q)
        else:total+=max(0,ex-len(p0))
    return poly.degree()-total
def strict(P,A,bmax=3,labels0=None):
    if not ep.forced(P,A):return 'forbid'
    rr=ep.rows(P,A)
    rank0=lambda W:sum(len(set(W)&set(R))for R in rr)
    rd=ep.reduced(A,rr)
    if any(g.degrees()[1]!=g.total_degree()for G,_ in rd.values()for g in G):return
    W0=sorted(rr,key=rank0)[:bmax]if labels0 is None else labels0
    V=ur([]);used=[]
    for W in W0:
        rec=[]
        h=ep.runseed(A,rr,W,False,rd,rec)
        if h is None:continue
        q=prod((g for j,g in rec),start=ur([1]))
        if not q:continue
        V=V.gcd(q)
        used.append(''.join(map(str,W)))
        r=shortcap(A,rr,rd,V)
        if r is not None and r<=6:return '+'.join(used)+'='+str(r)
def audit(P,A,rule):
    assert ep.gp(A)and len(set(map(fm.proj,A)))==6
    if rule=='forbid':
        assert not ep.forced(P,A);return 'f'
    L,a=rule.split('=')
    W0=[tuple(map(int,u))for u in L.split('+')]
    assert set(W0)<=set(ep.rows(P,A))and len(set(W0))==len(W0)
    assert strict(P,A,labels0=W0)==rule
    return int(a)
@lru_cache(maxsize=3200)
def testpt(L,A):
    if not pointsavail(A)or len(set(map(fm.proj,A)))!=6 or not ep.gp(A):return
    try:return strict(L,list(A))
    except (ValueError,AssertionError,ZeroDivisionError):return
def adv(i,E,B,n=20):
    L=frame0(FRQ[i])+E
    Z=[];need=[-1,-1];hist=[[],[]]
    for X,r in tryseeds(i,E,B,n):
        Z.append((X,r))
        for l,g in enumerate(r):
            m=mask(g)
            if need[l]&m!=need[l]:
                need[l]&=m;hist[l].append([X.n,[]])
            if not need[l]:return [l,hist[l]]
        if len(Z)>=7 and max(m.bit_count()for m in need)==1 and any(
                not mask(w[l],[int(u)for u,v in w[l].roots()])&need[l] for l in (0,1)for _,w in Z):break
    if not Z:return
    cand=[]
    for c in (0,1):
        m=need[c];opts=[]
        for X,r in Z:
            g=r[c];z=[int(a)for a,w in g.roots()]
            if mask(g,z)&need[c]==need[c]:continue
            D={}
            for a in sorted(z):
                P0=residue(X,r,E,a,c)
                if P0 is None:continue
                if any(not pointsavail(A)or len(set(map(fm.proj,A)))!=6 or not ep.gp(A) for A in P0):continue
                D[a]=P0
            k=mask(g,D);m&=k
            if k&need[c]==need[c]:continue
            opts.append((k,X.n,D,g))
        if m:continue
        q=need[c];plan=[]
        while q:
            score,npaths,nroots,z0=min(((k&q).bit_count(),sum(map(len,D.values())),len(D),j)for j,(k,nn,D,g)in enumerate(opts))
            k,nn,D,g=opts.pop(z0)
            plan.append((nn,D,g))
            q&=k
        cand.append((sum(sum(map(len,D.values()))for nn,D,g in plan),c,plan,opts))
    for _,c,plan,opts in sorted(cand):
        q=need[c]
        for nn,D,g in plan+[(nn,D,g)for k,nn,D,g in opts][:3]:
            if q&mask(g,D)==q:continue
            bans=[]
            for a,v in D.items():
                rs=[testpt(L,tuple(A))for A in v]
                if None not in rs:bans.append((a,rs))
                if not q&mask(g,[t0 for t0,w in bans]):break
            k=q&mask(g,[t0 for t0,w in bans])
            if k!=q:
                q=k;hist[c].append([nn,bans])
                if not q:return [c,hist[c]]
def check(i,E,cert,B,full=True):
    c,H=cert;assert c in (0,1)
    m=-1;L=frame0(FRQ[i])+E;data=Counter()
    for n,Q in H:
        X=attempt(i,n)
        assert safe(X)
        r=caps(X,E,B)
        assert r and all(r)
        D=set()
        for a,rules in Q:
            assert a not in D and 0<=a<p and not r[c](a)
            D.add(a)
            P0=residue(X,r,E,a,c)
            assert P0 is not None
            for pts,rule in zip(P0,rules,strict=True):
                assert pointsavail(pts)
                if full:data[audit(L,pts,rule)]+=1
        m&=mask(r[c],D)
    assert m==0
    return data
FAST=Path('/tmp/827tf')
def runfast(i,n=20,rem=True,folder=FAST):
    B,common,pairs=setup(i)
    tm=perf_counter()
    done=read(i,folder)
    folder.mkdir(exist_ok=True)
    q=folder/('%02d'%i)
    L=[(j,E)for j,E in (left(i)if rem else items(i))if j not in done]
    print('begin',i,'count',len(L),'common',common,'pairs',pairs,flush=True)
    fail=[];ct=Counter()
    with q.open('a')as f:
        for z,(j,E) in enumerate(L):
            g=caps(base(i),E,B)
            if g and not g[0].degree():h0=[0,[[base(i).n,[]]]]
            elif g and not g[1].degree():h0=[1,[[base(i).n,[]]]]
            else:h0=adv(i,E,B,n)
            if not h0:
                fail.append(j);ct[tuple(len(through(e))for e in E)]+=1
            else:print(json.dumps([j,h0],separators=(',',':')),file=f)
            if z%100==99:
                f.flush()
                print('done',i,z+1,len(fail),round(perf_counter()-tm,2),flush=True)
    print('left',i,len(fail),ct,fail[:20],round(perf_counter()-tm,2),flush=True)
if __name__=='__main__':
    for i in map(int,sys.argv[1:]):runfast(i)
