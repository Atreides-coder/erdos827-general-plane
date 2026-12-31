"""Replay subset certificates and account for the common H through UVab."""
from Erdos827IsoCert import *
import Erdos827Split as sp
from ast import literal_eval
import Erdos827IsoCert as ic

def sharedH(m,rec):
    if rec.ty!='H':return False
    o,b=obase(rec.edge)
    return any(o==a and d==data(m)[0] and b-{5}<=d for a,d in map(obase,zmarks(m)))
def orthobad(m,l,h):
    # a pair of forced extension hyperbolas through two different S-faces
    Ds=[]
    for t in recs(m,l,h):
        if t.ty!='H':continue
        o,b=obase(t.edge)
        for v in zmarks(m):
            if o==obase(v)[0] and b-{5}<=obase(v)[1]:
                Ds.append((through(v),o))
    for (D,o),(E,w) in C(Ds,2):
        if D!=E and not o|w<=D&E:return True
    return False
def tightening(L,B):
    rule=runcheck(L,B)
    if rule:return rule
    try:w=joint(L,B)
    except AssertionError:return None
    return 'J'+str(w) if w<=6 else None
@cache
def claims(m):
    return [(l,h) for l,h in action(m) if not any(sharedH(m,t) for t in recs(m,l,h)) and not orthobad(m,l,h)]
def jet_table():
    D={}
    for i,line in enumerate(Path('Erdos827IsoJets.txt').read_text().splitlines()):
        x,T=line.split(' ',1)
        assert i==int(x)
        for l,h,a,n in literal_eval(T):D[M[i],l,h]=(a,n)
    assert len(D)==23
    return D
JTS=None
def adjusted(m,l,h,seed,j):
    tag,u=sp.rem(m,l,h,seed,j)
    if not u:return tag,u
    if (m,l,h) in JTS:
        a,n=JTS[m,l,h]
        x0=proj(points(m,seed)[j][a])
        u,r=divmod(u,nmod_poly([-x0,1],p)**n);assert not r
    return tag,u
def change():
    global JTS
    JTS=jet_table()
    ic.rem=adjusted
    ic.runcheck=tightening
def parse(line):
    i,l,h,*rows=line.split()
    steps=[]
    for r in rows:
        w,*q=r.split(':')
        a,b=map(int,w.split('/'))
        cert=[]
        for item in q:
            z,*rules=item.split(',')
            cert.append((int(z),rules))
        steps.append((a,b,cert))
    return (int(i),int(l),int(h)),steps
def check(L,B,rule,deep):
    if rule=='forbid':
        assert not forced(L,B)
        return 'closure'
    assert forced(L,B)
    if rule.startswith('J'):
        n=int(rule[1:]);assert 0<=n<=6
        if deep:assert joint(L,B)==n
        return rule
    bs,n=rule.split('=')
    W=tuple(map(int,bs))
    assert len(W)==4 and len(set(W))==4 and tuple(sorted(W))==W and set(W)<=set(range(6))
    n=int(n)
    assert 0<=n<=6
    if deep:
        r=rows(L,B)
        assert W in r
        q=runseed(B,r,W,False,reduced(B,r))
        assert q and q[0]==n
    return str(n)
def verify(i,l,h,hist,deep):
    m=M[i];need=-1
    ct=Counter()
    for a,b,cert in hist:
        q=equation(m,l,h,a,b)
        assert q is not None
        u,rs=q
        ban=set()
        for z,ans in cert:
            assert z in rs and z not in ban
            Bset=get(m,l,h,a,b,z)
            assert Bset is not None
            L=old(m,l,h)
            for P,rule in zip(Bset,ans,strict=True):
                ct[check(L,P,rule,deep)]+=1
            ban.add(z)
        need&=mask(u,ban)
    assert need==0,(i,l,h,need)
    return ct
def pool(path='Erdos827IsoWork'):
    T={}
    for f in sorted(Path(path).iterdir()):
        if f.suffix in ('.left','.bad'):continue
        for line in f.read_text().splitlines():
            k,steps=parse(line)
            T[k]=steps
    return T
def patch(inds,ntrials=500):
    change()
    T=pool()
    for i in inds:
        m=M[i]
        fail=[]
        with open('Erdos827IsoWork/%02d.more'%i,'a') as f:
            for l,h in claims(m):
                if (i,l,h)in T:continue
                need,H=find(m,l,h,ntrials)
                if need:
                    fail.append((l,h,need))
                    print('remains',i,l,h,need,flush=True)
                else:print(encode(i,l,h,H),file=f,flush=True)
        print('fixed',i,len(claims(m)),fail,flush=True)
def build():
    T=pool()
    with open('Erdos827Isolated.txt','w') as of:
        for i,m in enumerate(M):
            for l,h in claims(m):
                print(encode(i,l,h,T[i,l,h]),file=of)
def audit(deep):
    G={}
    for row in Path('Erdos827Isolated.txt').read_text().splitlines():
        k,steps=parse(row)
        assert k not in G
        G[k]=steps
    totals=Counter()
    for i,m in enumerate(M):
        ct=Counter();seeds=0
        for l,h in claims(m):
            H=G.pop((i,l,h))
            ct+=verify(i,l,h,H,deep)
            seeds+=len(H)
        print(i,'labels',len(claims(m)),'seeds',seeds,'six-anchor tests',sorted(ct.items()),flush=True)
        totals+=ct
    assert not G
    print('total labels',sum(len(claims(m))for m in M),sorted(totals.items()),'checked' if deep else 'stored')
if __name__=='__main__':
    change()
    if '--patch'in sys.argv:patch(list(map(int,sys.argv[2:])))
    else:
        if '--build'in sys.argv:build()
        audit('--verify'in sys.argv)

