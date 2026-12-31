from Erdos827TailDiag import *
from Erdos827StarCert import prove6,residue,together,mask,pointsavail,verifyrule
import Erdos827ThreePair as ep
def setup(i,B=None):
    S,common=rawbounds(i);H=guess(i,S)
    if B is None:B=decode(i)
    U=diagonal(i,S,H,B)
    T,V0=deficit(i,S,U)
    return U,common,V0
def clear(i):
    attempt.cache_clear();axes.cache_clear();safe.cache_clear()
def caps(X,E,B):
    rr=[]
    for l in (0,1):
        g=X.eliminate(*E,l)
        if not g:return
        for tag,n in B.get((l,E),{}).items():
            g,r=divmod(g,axes(X,l)[tag]**n)
            assert not r,(X.i,X.n,E,l,tag,n)
        rr.append(g)
    return rr
def tryseeds(i,E,B,n=14):
    for z in range(n):
        try:
            X=attempt(i,z)
            if not safe(X):continue
            g=caps(X,E,B)
        except (AssertionError,ValueError,ZeroDivisionError):continue
        if g and all(g):yield X,g
def solve1(i,E,B,n=14):
    L=frame0(FRQ[i])+E
    assert len(L)==5
    Z=[];need=[-1,-1];hist=[[],[]];weak=[-1,-1]
    for X,r in tryseeds(i,E,B,n):
        Z.append((X,r))
        for l,g in enumerate(r):
            m=mask(g)
            if need[l]&m!=need[l]:
                need[l]&=m;hist[l].append([X.n,[]])
            if not need[l]:return [l,hist[l]]
            weak[l]&=mask(g,[int(a)for a,n0 in g.roots()])
        if len(Z)>=6 and 0 in weak and max(q.bit_count()for q in need)<=1:break
    if 0 not in weak:return
    cand=[]
    for c in (0,1):
        if weak[c]:continue
        score=10000
        for X,r in Z:
            z=[int(a)for a,w in r[c].roots()]
            if not mask(r[c],z)&need[c]:score=min(score,len(z))
        cand.append((score,c))
    for _,c in sorted(cand):
        if need[c]==-1:continue
        for seed,bans,new in together(Z,L,need[c],c,set()):
            hist[c].append([seed,bans])
            if not new:return [c,hist[c]]
def verify(i,E,cert,B,full=True):
    c,H=cert
    assert c in (0,1)
    m=-1;data=Counter();L=frame0(FRQ[i])+E
    for seed,bans in H:
        X=attempt(i,seed)
        assert safe(X)
        r=caps(X,E,B)
        assert r and all(r)
        w=set()
        for a,rules in bans:
            assert a not in w and 0<=a<p and not r[c](a)
            w.add(a)
            Q=residue(X,r,E,a,c)
            assert Q is not None
            for pts,rule in zip(Q,rules,strict=True):
                assert pointsavail(pts) and len({fm.proj(x)for x in pts})==6 and ep.gp(pts)
                data[verifyrule(L,pts,rule,full)]+=1
        m&=mask(r[c],w)
    assert m==0,(i,E,cert,m)
    return data
SOL=Path('/tmp/827ts')
def read(i,root=SOL):
    q=root/('%02d'%i)
    return {j:c0 for j,c0 in map(json.loads,q.read_text().splitlines())}if q.exists()else {}
def left(i,root=SOL):
    d=read(i,root)
    return [(j,E)for j,E in items(i)if j not in d]
def solve(i,n=14,root=SOL):
    root.mkdir(exist_ok=True)
    q=root/('%02d'%i)
    tm=perf_counter()
    B,common,pairs=setup(i)
    print('begin',i,FRQ[i],'common',common,'counts',len(items(i)),'want',pairs,flush=True)
    fail=[];cc=Counter()
    with q.open('a')as w:
        for t0,(j,E) in enumerate(left(i,root)):
            g=caps(base(i),E,B)
            if g and not g[0].degree():opt=[0,[[base(i).n,[]]]]
            elif g and not g[1].degree():opt=[1,[[base(i).n,[]]]]
            else:opt=solve1(i,E,B,n)
            if not opt:
                fail.append(j);cc[tuple(len(through(e))for e in E)]+=1
            else:print(json.dumps([j,opt],separators=(',',':')),file=w)
            if t0%100==99:
                w.flush()
                print('done',i,t0+1,len(fail),round(perf_counter()-tm,2),flush=True)
    print('left',i,len(fail),cc,fail[:18],round(perf_counter()-tm,2),flush=True)
if __name__=='__main__':
    for i in map(int,sys.argv[1:]):solve(i)
