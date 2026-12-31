"""Check a generic two-rank triangle has no two algebraic extensions with monomial directions."""
from itertools import combinations
from fractions import Fraction as F
from Erdos827RationalDirections import S
assert __debug__ and len(S)==12
def minus3(x,y):
    return (x[0]-y[0],x[1]-y[1],(x[2]-y[2])%1)
def speval(x,y,c):
    assert c*2 in (0,1) and int(x*2)==x*2 and int(y*2)==y*2
    return F(7)**int(x*2)*F(11)**int(y*2)*(-1)**int(c*2)
P=[]
for row in sorted(S):
    a,b,d=map(lambda v:speval(*v),row)
    w=(1-b)/(a-b)
    P.append((a*w,w))
gp=mon=survive=0
for (i,R),(j,Q) in combinations(enumerate(sorted(S)),2):
    ok=not any(x==y for x,y in zip(R,Q)) and not any(minus3(R[x],R[y])==minus3(Q[x],Q[y]) for x,y in combinations(range(3),2))
    z,w=P[i]
    x,y=P[j]
    r=(z-x)/(w-y)
    assert r
    a,b=abs(r.numerator),r.denominator
    for p in [7,11]:
        while a%p==0:a//=p
        while b%p==0:b//=p
    mono=a*b==1
    print(i,j,int(ok),r,int(mono))
    gp+=ok
    mon+=mono
    survive+=ok and mono
print(len(S),gp,mon,survive)
assert survive==0
from itertools import permutations
from Erdos827RationalDirections import add,sub
def det(u,v,w):
    a,b,_=sub(v,u)
    c,d,_=sub(w,u)
    return a*d-b*c
for i,(U,V,W) in enumerate(sorted(S)):
    h=dict(zip(combinations(range(4),2),[(0,0,0),(1,0,0),U,(0,1,0),V,W]))
    def H(a,b): return h[tuple(sorted((a,b)))]
    def zero(x): return x[:2]==(0,0) and x[2]%1==0
    low=[]
    for a,b,c in combinations(range(4),3):
        if not det(H(a,b),H(a,c),H(b,c)):
            assert len({H(a,b)[:2],H(a,c)[:2],H(b,c)[:2]})>=2
            low.append((a,b,c))
    marks=[]
    for a,b in combinations(range(4),2):
        c,d=[s for s in range(4) if s not in (a,b)]
        if zero(sub(add(H(a,c),H(a,d)),add(H(b,c),H(b,d)))):
            marks.append((a,b))
            if len(low)==2:
                assert all(zero(sub(add(H(x,c),H(x,d)),add(H(a,b),H(a,b)))) for x in (a,b))
                assert zero(sub(sub(H(a,b),H(c,d)),(0,0,F(1,2))))
                assert all(c in T and d in T for T in low)
    if not low: assert len(marks) in (0,6)
    elif len(low)==2: assert len(marks)==1
    else:
        assert len(low)==3 and not marks and 3 in set.intersection(*map(set,low))
        for a,b in combinations(range(3),2):
            assert zero(sub(add(H(a,3),H(b,3)),add(H(a,b),H(a,b))))
    print('chart',i,low,marks)
