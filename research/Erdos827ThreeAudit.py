"""Audit the initial degrees and certify every case over 3 by joint incidence."""
from Erdos827ThreeJoint import *
from flint import fmpz
import re
from pathlib import Path
if not __debug__:raise RuntimeError("checks require Python assertions")
assert fmpz(p).is_prime()
source=Path("Erdos827TripleAttachment.cpp").read_text()
for name,used in [('single',single),('twice',twice)]:
    raw=source.split(name+'={{')[1].split('}}')[0]
    assert {tuple(map(int,j.split(','))) for j in raw.split('},{')}==used
for i in range(24):
    a,b=label(i,4)
    assert set(a+b)==set(range(5))-{i//6}
    assert rev[typ(i)]==i
assert len(rev)==24
valid=[j for j in range(24) if j not in [1,6,16,21]]
masks=[(a,b) for a,b in C(valid,2) if a//6!=b//6 and (typ(a)[0] or typ(b)[0] or typ(a)[1]!=typ(b)[1]) and (a,b) not in single]
pairlist=[q for q in itertools.combinations_with_replacement(masks,2)
                  if not any(typ(j)[0] for j in set(q[0])&set(q[1]))
                  and not (q[0]==q[1] and q[0] in twice)]
pp=reps()
assert len(pp)==2127 and {canon(q) for q in pairlist}==set(pp)
print("single labels, attachment pairs, pair choices, orbits",len(valid),len(masks),len(pairlist),len(pp))
out=Path("Erdos827ThreePair.txt").read_text().splitlines()
assert len(out)==len(pp)
counts=Counter();joint_counts=Counter()
n=0;init=0;alive=0
for r,P in enumerate(pp):
    seed,S=sample(P)
    first,second=positions(seed,P[0]),positions(seed,P[1])
    init+=len(first)*len(second) if P[0]!=P[1] else len(first)*(len(first)-1)//2
    rec=out[r].split()
    assert list(map(int,rec[:7]))==[r,*P[0],*P[1],seed,len(S)]
    assert len(rec)==7+len(S)
    if S:alive+=1
    for z,(B,tag) in enumerate(zip(S,rec[7:])):
        W,d=tag.split('=')
        q=tuple(int(x) for x in W)
        assert len(q)==4 and list(q)==sorted(set(q)) and gp([B[k] for k in q]) and good([B[k] for k in q])
        d=int(d)
        if "--verify" in sys.argv:
            RR0=rows(P,B)
            ans=runseed(B,RR0,q,False,reduced(B,RR0))
            assert ans is not None and ans[0]==d,(r,z,ans)
        counts[d]+=1
        if d>3:
            print("joint",r,z,flush=True)
            d=joint(P,B,True)
            assert d<=3
        assert 0<=d<=3
        joint_counts[d]+=1
        n+=1
print("candidate pairs",init,"remaining jobs",alive,"remaining roots",n)
print("first",sorted(counts.items()))
print("final",sorted(joint_counts.items()))

