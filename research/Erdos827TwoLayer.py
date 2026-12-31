"""Exact integer checks for the 11-site two-layer lemma, standard library."""
from itertools import combinations_with_replacement, product
from math import comb

def require(p):
    if not p:
        raise ArithmeticError("failed check")

patterns=0
for a,b,d in product(range(6),range(4),range(3)):
    if 2*a+3*b+4*d>10:
        continue
    q=a+2*b+3*d
    W=comb(q,2)-b-3*d
    require(2*W<=4*q+b+2*d)
    patterns+=1
print("Path counts:",patterns)

def excess(c,p):
    t=min(c-p,c//3)
    e=3*t+(c-3*t)//2
    if p<2:
        return e
    q=min(6,c-p+1)
    return (e+comb(p,2)+comb(min(p,q),2)
            -max(0,comb(c,2)-comb(p,2)-comb(q,2)))

single=[max(excess(c,p) for p in range(min(c,4)+1)) for c in range(12)]
joint=[0]
for n in range(1,12):
    joint.append(max(single[j]+joint[n-j] for j in range(1,n+1)))
print("Single center:",single)
print("All centers:",joint)
require(joint[11]==20)

def safe(m):
    return 0 if m<3 else 2*m-m//(m-2)
print("Safety deductions:",[safe(i) for i in range(6)])
require(max(2*m-safe(m) for m in range(6))==4)
gaps=[]
for v in combinations_with_replacement(range(6),11):
    if sum(v)%2:
        continue
    M=sum(v)//2
    S=sum(map(safe,v))
    lower=231-4*M
    upper=3*comb(11,2)+joint[11]-S
    gaps.append(lower-upper)
require(min(gaps)==2)
print("Even profiles:",len(gaps),"minimum gap:",min(gaps))


# Counting hits inside every 3-, 4-, and 5-label subset of the six.
for r in (3,4,5):
    costs=[]
    w=2*(r-2)
    equality=[]
    for e in range(14-r):
        n=13-r-e
        b=n*(n-4)
        v=n+max(n-3,0)
        choices=[]
        for d in range(e+1):
            for ell in range(max(0,e-d-3), e+1):
                val=w*(e+d)+max(0,b+3*(n%2),b+v*ell)
                choices.append(val)
                if val==24:
                    equality.append((e,d,ell))
        costs.append(min(choices))
    require(min(costs)==(18 if r==3 else 24))
    if r>3:
        require(equality==[(7-r,0,0)])
    print("Nested hits r =",r,"costs:",costs)
