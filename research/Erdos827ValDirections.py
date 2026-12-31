"""Rank-three marked frame. Check eight forced directions without numerical tolerances."""
from fractions import Fraction
from itertools import product
from math import gcd
from flint import fmpz_mpoly_ctx
assert __debug__
R=fmpz_mpoly_ctx.get(('b','e','f'))
B,E,F=R.gens()
class Rat:
    def __init__(self,x,y=1):
        self.p=x if not isinstance(x,int) else R.constant(x)
        self.q=y if not isinstance(y,int) else R.constant(y)
        assert self.q
    def __neg__(self):return Rat(-self.p,self.q)
    def __add__(self,h):
        if isinstance(h,int):h=Rat(h)
        return Rat(self.p*h.q+self.q*h.p,self.q*h.q)
    __radd__=__add__
    def __sub__(self,h):return self+(-h)
    def __rsub__(self,h):return -self+h
    def __mul__(self,h):
        if isinstance(h,int):h=Rat(h)
        return Rat(self.p*h.p,self.q*h.q)
    __rmul__=__mul__
    def __truediv__(self,h):
        if isinstance(h,int):h=Rat(h)
        return Rat(self.p*h.q,self.q*h.p)
    def __rtruediv__(self,h):return Rat(h)/self
    def __eq__(self,h):return not (self-h).p
    def sample(self):
        return Fraction(int(self.p(7,11,13)),int(self.q(7,11,13)))
b,e,f=map(Rat,(B,E,F))
d=1+e-b
ds=1+1/e-1/b
r=(f-d)/(1-ds*f)
L=[-1-b,b-e,1+e]
Lb=[-1-1/b,1/b-1/e,1+1/e]
def support(a):return set(a.p.to_dict())
for a in [d,ds]:
    assert [len(support(x*a)) for x in L]==[4,5,5]
    P=support(L[0]*a)
    for shift in [(1,-1,0),(0,1,0)]:
        assert sum(tuple(x+y for x,y in zip(k,shift)) in P for k in P)==1
patterns=[(1,1,1),(1,0,0),(0,1,0),(0,0,1)]
def corners(m,n):
    data={}
    for i in range(3):
        data.setdefault((m[i],n[i]),[]).append((0,i))
        data.setdefault((sum(m)-m[i],sum(n)-n[i]),[]).append((1,i))
    return {(i-min(x for x,y in data),j-min(y for x,y in data)):v for (i,j),v in data.items()}
possible=set()
for a,h,pm,pn in product(patterns,patterns,(1,-1),(1,-1)):
    if a==h:continue
    m=tuple(pm*x for x in a);n=tuple(pn*x for x in h)
    C=corners(m,n)
    assert set(C)==set(product(range(2),repeat=2))
    singles=[k for k,v in C.items() if len(v)==1]
    assert len(singles)==2
    unique=sorted(C[k][0] for k in singles)
    assert unique[0][0]==0 and unique[1][0]==1 and unique[0][1]==unique[1][1]
    if (0,0) in singles or unique[0][1]!=0:continue
    possible.add((m,n))
assert len(possible)==8
rows=[
( (1,1,1), (1,0,0), (1,b,-1)),
( (1,0,0), (1,1,1), (1,-b,1)),
( (-1,-1,-1), (-1,0,0), (-b*e*e,e,b*b*e)),
( (-1,0,0), (-1,-1,-1), (-b*e*e,-e,-b*b*e)),
( (0,1,0), (0,0,-1), (b*b*e,b,-b*b*e)),
( (0,-1,0), (0,0,1), (-e/b,e,1)),
( (0,0,-1), (0,1,0), (b*b*e,-b,b*b*e)),
( (0,0,1), (0,-1,0), (-e/b,-e,-1))]
assert {(x,y) for x,y,v in rows}==possible
def pw(u,k):return u if k==1 else (Rat(1) if k==0 else 1/u)
def outsider(q):
    # primes not among {2,5,7,11,13,109} occurring in b,e,f,r at the sample
    s=abs(q.numerator*q.denominator)
    assert s
    P=7*11*13*2*5*109
    while gcd(s,P)>1:s//=gcd(s,P)
    return s
assert outsider(r.sample())==1
for j,(m,n,mu) in enumerate(rows,1):
    u=[pw(f,p)*pw(r,k)*t for p,k,t in zip(m,n,mu)]
    h0,h2,h3=u
    assert sum(L[i]*u[i]+Lb[i]*u[(i+1)%3]*u[(i+2)%3] for i in range(3))==0
    w=(1+b-h3*(1+1/b))/(h2-h3)
    z=h2*w
    assert z-1-e==h0*(w-1-1/e)
    if j==1:
        assert z==b+f and w==1/b+1/f
        print(j,"old 1")
        continue
    h1=(z-b-f)/(w-1/b-1/f)
    if j in (2,5,8):
        a={2:0,5:1,8:2}[j]
        assert h1==u[a]
        print(j,"collinear, 1 and",(0,2,3)[a])
    else:
        q=h1.sample()
        assert outsider(q)>1
        print(j,"h_1x at (7,11,13)",q,"outside support",outsider(q))

