"""Produce compact subset certificates: all resulting constraints use the same six people."""
from Erdos827StarSearch import *
WORK=Path('Erdos827StarTables/827starproofs')
@lru_cache(maxsize=2500)
def prove6(L,P):
    P=list(P)
    if not pointsavail(P):return
    if len({fm.proj(z)for z in P})<6 or not ep.gp(P):return
    try:return runcheck(L,P)
    except (ValueError,ZeroDivisionError,AssertionError):return None
def together(Z,L,roots,l,used):
    n=min(5000,min([g[0].n for g in Z]or[0]))
    bk=0
    while roots:
        scores=[]
        for X,r in Z:
            if X.n in used or (X.n,l) in used:continue
            g=r[l]
            z=sorted(int(u)for u,v in g.roots())
            z0=mask(g,z)&roots
            if z0==roots:continue
            can={}
            for u in z:
                q=residue(X,r,L[3:],u,l)
                if q is not None and all(pointsavail(b)and len(set(b))==6 for b in q):can[u]=q
            if not can:continue
            z0=mask(g,can)&roots
            if z0!=roots:scores.append((z0.bit_count(),sum(len(w)for w in can.values()),len(can),X.n,can,g))
        if not scores:return
        _,_,_,seed,C0,g=min(scores)
        used.add((seed,l))
        bans={}
        for a,q in C0.items():
            r=[prove6(L,tuple(pt)) for pt in q]
            if None not in r:bans[a]=r
            if not mask(g,bans)&roots:break
        new=roots&mask(g,bans)
        if new!=roots:
            roots=new
            yield seed,[[a,r]for a,r in bans.items()],new
        bk+=1
        if bk==6:break
def output(i,E,n=12,B=None):
    if B is None:B=costs(i)
    L=initial(FR[i])+E
    assert len(L)==len(E)+3
    Z=[];need=[-1,-1];hist=[[],[]];weaker=[-1,-1]
    for X,r in rawsteps(i,E,n,B):
        Z.append((X,r))
        for l,g in enumerate(r):
            m=mask(g)
            if need[l]&m!=need[l]:
                need[l]&=m
                hist[l].append([X.n,[]])
            if need[l]==0:return [l,hist[l]]
            weaker[l]&=mask(g,[int(a)for a,n0 in g.roots()])
        if len(Z)>=7 and 0 in weaker and max(need[j].bit_count() for j in range(2))<=1:break
    if 0 not in weaker:return
    want=[]
    for c in (0,1):
        if weaker[c]:continue
        score=10000
        for X,r in Z:
            z=[int(a)for a,w in r[c].roots()]
            if not mask(r[c],z)&need[c]:score=min(score,len(z))
        want.append((score,c))
    for _,c in sorted(want):
        if need[c]==-1:continue
        for seed,bans,new in together(Z,L,need[c],c,set()):
            hist[c].append([seed,bans])
            if not new:return [c,hist[c]]
def verify(i,E,cert,B=None,full=True):
    if B is None:B=costs(i)
    c,H=cert
    assert c in (0,1)
    m=-1;data=Counter()
    L=initial(FR[i])+E
    for seed,bans in H:
        X=sam(i,seed)
        assert gridsafe(i,seed)
        r=rootscap(X,B,E)
        assert all(r)
        w=set()
        for a,rules in bans:
            assert a not in w and 0<=a<p and not r[c](a)
            w.add(a)
            P0=residue(X,r,E,a,c);assert P0 is not None
            for pts,rule in zip(P0,rules,strict=True):
                assert pointsavail(pts) and len({fm.proj(z)for z in pts})==6
                reason=verifyrule(L,pts,rule,full)
                data[reason]+=1
        m&=mask(r[c],w)
    assert m==0,(i,E,cert,m)
    return data
def search(i,n=12,shapes=(5,6),folder=WORK):
    folder.mkdir(exist_ok=True);p0=folder/('%02d'%i)
    keep={}
    if p0.exists():keep={j:q for j,q in map(json.loads,p0.read_text().splitlines())}
    X=seed0(i)
    B=costs(i)
    fail={}
    old=len(keep)
    with p0.open('a')as f:
        for j,E in catalog(i):
            if j in keep:continue
            r=ranks(i,E)
            if r not in shapes:continue
            # canonical uniform one-projection rejection first
            P=rootscap(X,B,E)
            if not P[0].degree():c0=[0,[[X.n,[]]]]
            elif not P[1].degree():c0=[1,[[X.n,[]]]]
            else:c0=output(i,E,n)
            if c0 is None:fail[j]=r;continue
            print(json.dumps([j,c0],separators=(',',':')),file=f)
            keep[j]=c0
            if len(keep)%100==0:f.flush()
    print('shape',i,'before',old,'total',len(keep),'failed',Counter(fail.values()),list(fail)[:18],flush=True)
if __name__=='__main__':
    for i in map(int,sys.argv[1:]):search(i)

