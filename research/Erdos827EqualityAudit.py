"""Small independent checks of the incidence and score arithmetic in EqualityJoint."""
from itertools import combinations, product
from math import comb

if not __debug__:
    raise RuntimeError("assertions required")

def score(names):
    tri=list(map(set,names.split()))
    n=len(tri)
    j=sum(len(a&b)==2 for a,b in combinations(tri,2))
    z=sum(len(a&b)==1 for a,b in combinations(tri,2))
    e=0
    for a in tri:
        if any(len(a&b)==2 for b in tri): continue
        e+=len(set.union(*(b for b in tri if a&b)))<=11
    return (n,j,z,e,6*j+2*z+e-5*n)

F="xya xyb xcd xef xgh"
for name,ts,expected in [
    ("F",F,(5,1,9,3,2)),
    ("Fx",F+" xij",(6,1,14,0,4)),
    ("Fy",F+" yij",(6,1,11,4,2)),
    ("obs","xya xyb acd aef agh aij",(6,1,10,4,0)),
    ("a",F+" aij",(6,1,10,4,0)),
    ("c",F+" cij",(6,1,10,3,-1)),
    ("ce",F+" cij eik",(7,1,12,3,-2))]:
    assert score(ts)==expected
    print(name,*expected)

# Units below are thirds. Each wing can benefit at most once in this bound.
for lost in range(15):
    for s in range(min(4,lost)+1):
        bound=4-2*lost+s-(4-s)-(s==lost)
        assert bound<=-1
print("Fx: strict for all loss counts")

def values(active):
    for d in range(int(active),5 if active else 4):
        for b in range(comb(d-int(active),2)+1):
            yield (d,b,2*b-3*(d-2)**2)

active=list(values(True))
wing=list(values(False))
states=0
for t,v in product(active, repeat=2):
    for a,b,c in product(wing, repeat=3):
        w=[a,b,c]
        # If at least two are positive, all three have two extensions
        # and an active triangle has an additional extension, we have the target.
        if sum(x[2]>0 for x in w)>=2 and min(x[0] for x in w)>=2 and max(t[0],v[0])>1:
            continue
        states+=1
        bare=-3+sum(x[2] for x in (a,b,c,t,v))
        assert bare<=0
        # With the extra triangle yij, one of the two active losses is >=1.
        if t[0]==1 or v[0]==1:
            assert bare<=0
        if bare==0 and sum(x[2]==3 for x in w)<2:
            assert sorted(w)==[(2,0,0),(2,0,0),(3,3,3)] and t==v==(2,0,0)
print("full selection without target:",states,"upper-bound profiles checked")

for A in range(9,16):
    for f in range(1,4*A+1):
        for r in range(0,A+1):
            if 4*r+f!=4*A: continue
            for p in range(72):
                b=(286-6*r-5*f-4*p)//4
                if b<0 or 4*(p+b)+6*r+5*f!=286 or 3*p+2*b+r+f!=143+A: continue
                assert p==3*A+f and 2*b==143-9*A-15*(f//4) and A<=14
                if A==12: assert (r,f)==(11,4)
                print("A p b r f:",A,p,b,r,f)
# Check the bound for A=10 and absence of h>=9 for A=12 independently.
from itertools import combinations_with_replacement
for A in (10,12):
    for h in combinations_with_replacement(range(0,A+1,3),13):
        if sum(h)!=6*A: continue
        Dmax=3*comb(A,2)-sum(comb(v,2) for v in h)
        k=sum(5<=v<=A-4 for v in h)
        if not k: continue
        q,s=divmod(2*A,k)
        if k*comb(q,2)+q*s<=Dmax:
            assert A==12 and max(h)==6
            print("degrees not excluded by convexity:",*h)
