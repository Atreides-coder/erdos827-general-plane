"""Exact local sums in the rank-three three-marked-window bound."""
from itertools import combinations
net={}
from math import comb as C
assert __debug__
# lists of points on one rectangular hyperbola. Pairs share first label.
def types(p,m):
    A=[(i,j) for i in range(p+m) for j in range(1+(i<p))]
    def pairs(B):return len(B)-len({x for x,y in B})
    j={B for B in combinations(A,4) if pairs(B)}
    W=[B for B in combinations(A,5) if pairs(B)]
    j5={f for B in W if pairs(B)==2 for f in combinations(B,4)}
    a=sum(pairs(B)==1 for B in W)
    b=len(W)-a
    n=2*p+m
    assert len(j)==C(p,2)+p*(C(n-2,2)-(p-1))
    assert len(j5)==len(j)-p*C(m,2)
    assert b==C(p,2)*(n-4)
    assert a==p*sum(C(p-1,i)*2**i*C(m,3-i) for i in range(4))
    triples=[q for q in combinations(A,3) if pairs(q)]
    assert len(triples)==p*(n-2)
    energy3=3*len(triples)*(n-5)**2
    numerator=2*(len(j)+len(j5)+11*C(p,2)+20*C(p,3)-3*a-16*b)+energy3
    assert numerator%2==0
    score=numerator//2
    assert score>=0 if (p,m)!=(2,2) else score==-1
    cost=(24*score-16*len(j5)-18*(2*C(p,2)+8*C(p,3)-4*b)
          -5*p*(n-2)*(n-5)+30*(n==6)*p*m)
    net[p,m]=cost
    assert cost>=0
    print(p,m,len(j),len(j5),a,b,energy3//2,score,cost)
print("pairs singles marked in-full three five energy score net24")
for p in range(1,6):
    for m in range(6-p):
        if 2*p+m>=5:types(p,m)
for d in range(13):
    assert 2*C(d,2)+d*(d-2)*(d-3)//2==d+3*C(d,3)
    assert d*(d-2)*(d-3)>=8*(d//4)
# If several curves use one triple, the added points overlap in at most its orthocenter.
from itertools import combinations_with_replacement as Cwr
for j in range(1,4):
    for sizes in Cwr(range(5,11),j):
        assert (sum(n-4 for n in sizes)-1)**2>=sum((n-5)**2 for n in sizes)
assert list(net.values())==[0,100,76,20,184,0,222,1566,2064,5656,14560]
# Check (7), treating even non-geometric size combinations as possibilities.
# 0/1 for whether the unique orthocenter of this triple is in the set.
tests=0
for k in range(4):
    for sizes in Cwr(range(5,11),k):
        s=sum(n-5 for n in sizes)
        for orth in [0,1]:
            low=sum(n-3 for n in sizes)-orth*max(k-1,0)
            for d in range(low,11):
                t=d-2
                R=t*t-sum((n-5)**2 for n in sizes)
                assert R>=0
                for r in range(1+sizes.count(6)):
                    cap=d-orth
                    if not k or s>t-1:cap=0
                    if k==1:cap=min(cap,d-(sizes[0]-3))
                    for a in range(max(0,cap)+1):
                        tests+=1
                        rho24=36*R-5*(t-s)-24*a
                        if d==3 and r:
                            assert sizes==(6,) and r==1 and a==0 and rho24==0
                            # g=0 or an extra comparison. Allow 1/4 of E* or O.
                            assert min(42,228//4)>=42
                            continue
                        assert rho24+17*orth>=30*r
                        if not orth:assert rho24>=42*r
print("local fee checks",tests)
assert 9*52*3<2*715
assert 27*53-2*715==1
for cycles in range(14):
    if 53>=4*cycles:assert (53-4*cycles)%2==1
assert 24*9*54//2-8*715==112
assert net[1,4]+48>112
assert net[2,2]+48==68 and net[2,1]==76
assert 2*68>112 and 112-68<2*36 and 112<4*36
assert all(h>112 for (p,m),h in net.items() if 2*p+m>6)
print("All checks passed. L >= 54. At equality at most two vertices can miss old radii.")

