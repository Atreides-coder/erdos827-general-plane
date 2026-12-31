"""Certificate replay for the 012 + 345 star. Requires python-flint 0.9.0, assertions ON."""
from Erdos827StarTight import *
from Erdos827StarLow import countmap,samplelist
import sys
from functools import cache
if not __debug__:raise RuntimeError('enable Python assertions')
SPLIT={(3,298):1,(7,1):0,(7,1328):0,(9,377):0,(10,34):0,(10,424):0,(0,121):0}
STRICT={(0,0),(0,58),(0,1087),(11,31)}
def table(i,base):
    fp=base/('%02d'%i)
    D=keepers(i,base)
    assert len(D)==len(fp.read_text().splitlines())
    return D
def audit(i,full=True):
    V0=trials(i)
    D=table(i,WORK)
    G=table(i,EXTRA)
    M=dict(catalog(i));assert D.keys().isdisjoint(G)
    if full:
        print('char0',i,'cuts',testcorr(i),flush=True)
        B0,C0=exactcost(i)
        assert dumpcost(i,B0)==dumpcost(i,costs(i))
    A=costs(i);X=seed0(i)
    assert gridsafe(i,X.n)
    # check every single unconditional parameter division over char. 0
    if full:
        SJ=Jets(i)
        for u0 in set(z for E in V0 for z in E):
            f=SJ.equation(u0)
            assert f
    B,xs=extra0(i)
    seen=Counter();steps=0
    for d,L in [(D,A),(G,B)]:
        for j,z in d.items():
            E=M[j]
            assert ranks(i,E)>=5
            data=verify(i,E,z,L,full)
            seen.update(data)
            steps+=len(z[1])
    for k,j in sorted(STRICT):
        if i!=k:continue
        E=M[j]
        q=END/('%02d.%04d'%(i,j))
        z=json.loads(q.read_text())
        seen.update(deep(i,j,extraB(i,j,B),z,full))
        steps+=len(z[1])
    for (k,j),c in sorted(SPLIT.items()):
        if k!=i:continue
        E=M[j]
        Z=shiftplus(i,j,c,B)
        _,g=shift(i,E,c,Z,4)
        assert g.degree()==0
    print('frame',i,'labels',FR[i],'catalog',len(M),'observer',len(V0)-len(M),'first',len(D),'second',len(G),'shifts',sum(h0==i for h0,j in SPLIT),'direct',sum(h0==i for h0,j in STRICT),'embeddings',steps,'six-anchor',sum(seen.values()),sorted(seen.items()),flush=True)
def check_discrete():
    assert len(FR)==12
    assert {i for i in range(12) if samplelist(i)}=={0,1,3,4,5,11}
    D=set();S=set();reds=Counter();extras=0
    for i in range(12):
        files=set(keepers(i,WORK))|set(keepers(i,EXTRA))
        for j,E in enumerate(trials(i)):
            s0=(i,j)
            if ranks(i,E)==4:
                assert i==11 and j==181
                a=eqtable(initial(FR[i])+E)
                assert a[T]==a[U]
                S.add(s0)
            else:assert ranks(i,E)in (5,6)
            if extra(E):
                assert j not in files
                D.add(s0);extras+=1
            if j in files:D.add(s0)
    assert S=={(11,181)}
    assert not D&(S|STRICT|SPLIT.keys())
    D|=STRICT
    for (i,j),c in SPLIT.items():
        assert alter(i,trials(i)[j])[1+c]in D
    D|=SPLIT.keys()
    for i in range(12):
        for j,E in enumerate(trials(i)):
            if (i,j)in S or (i,j)in D:continue
            # Any two of 3,4,5 form a rank-three pentad with T.
            # At most one of the three may have rank two with T.
            q=alter(i,E)
            assert sum(z in D for z in q)>=2,(i,j,q)
            reds[i]+=1
    print('discrete',len(D)-extras,'two banned pivots',sum(reds.values()),'observer',extras,'exception',S,'low-T tests',sum(len(samplelist(i))for i in range(12)),flush=True)
if __name__=='__main__':
    if sys.argv[1:]and sys.argv[1]=='cover':check_discrete()
    else:
        for h0 in sys.argv[1:]:audit(int(h0))
