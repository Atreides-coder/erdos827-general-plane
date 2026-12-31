"""Exact symbolic identities and counting checks.  These do not run the full q-table search."""
from itertools import combinations as subsets
from math import comb
from flint import fmpz_mpoly_ctx

if not __debug__:
    raise RuntimeError("assertions must be enabled")

def link(d):
    # Center labels 0..d-1, 3*d..11 are all potential isolated vertices.
    ts=[frozenset((a,b,c)) for a,b in subsets(range(d),2) for c in range(3*d,12)]
    best=0
    for mask in range(1<<len(ts)):
        part=[t for j,t in enumerate(ts) if mask>>j&1]
        if any(len(a|b|c)<=5 for a,b,c in subsets(part,3)):
            continue
        best=max(best,len(part))
    return best

counts = [link(i) for i in range(5)]
assert counts == [0,0,2,3,0]
print("clean link maxima d=0..4",counts)
assert (comb(13,2),comb(13,3),comb(13,4),comb(13,5))==(78,286,715,1287)
assert all(j*j>=7*j-12 for j in range(5))
assert all(j*(j-1)<=11*(j-1) for j in range(1,12,2))
out=[]
forced=[]
for m in range(66):
    f=286-4*m
    for p in range(715-m+1):
        s=max(0,3003-35*m-2*p)
        if s<=min(4*p,10*f) and 6*s-12*p+10*f<=43*f-858:
            assert 24*p>=9438-78*m
            out.append((p,m,s))
            break
    else:
        raise AssertionError(m)
    g4=715-m-(861+2*m)//4
    J=2*g4+4*(282-4*m)-(1287-9*m)
    forced.append((J,m))
    assert J>2*m
assert min(out)==(212,56,619)
assert min(forced)==(192,65)
print("before parity: all ranks lower bound, M, minimum s at this row",min(out))
print("rank four lower bound, M",min(forced),"upper bound",2*65)

# Independent check on exact integer polynomial identities in the two-sextic argument.
ctx=fmpz_mpoly_ctx.get(tuple("abcdABCDzw"))
a,b,c,d,A,B,C,D,z,w=ctx.gens()
def G(a,b,c,d,A,B,C,D):
    u=(z-a)*(B-A)-(w-A)*(b-a)
    v=(z-c)*(D-C)-(w-C)*(d-c)
    ab=(b-a)*(B-A)
    cd=(d-c)*(D-C)
    return (z-a)*(w-A)*(z-b)*(w-B)*v*v*ab-(z-c)*(w-C)*(z-d)*(w-D)*u*u*cd
f=G(a,b,c,d,A,B,C,D)
g=G(a,c,b,d,A,C,B,D)
def ev(f,u,v):
    return f.compose(*ctx.gens()[:8],u,v)
def slope(f,a,b,c,d,A,B,C,D):
    assert ev(f,a,D)==0
    dz,dw=(ev(f.derivative(j),a,D) for j in (8,9))
    n=-(a-d)*(D-B)*(A-B)
    q=(D-A)*(a-c)*(c-d)
    assert dz!=0 and dw!=0 and -dz*q==dw*n
    return n,q
n,q=slope(f,a,b,c,d,A,B,C,D)
m,r=slope(g,a,c,b,d,A,C,B,D)
diff=(a-b)*(A-B)*(d-b)*(D-B)-(a-c)*(A-C)*(d-c)*(D-C)
assert (n*r-m*q)**2==((a-d)*(D-A)*diff)**2
assert ev(f,a,w)==-(a-c)*(w-C)*(a-d)*(w-D)*(w-A)**2*(b-a)**2*(d-c)*(D-C)
assert ev(g,a,w)==-(a-b)*(w-B)*(a-d)*(w-D)*(w-A)**2*(c-a)**2*(d-b)*(D-B)
print("sextic restrictions, gradients and tangency identity over Z: passed")

# Degrees for W of dimension at most 3, followed by 3 linear q-ratios of degree <= 6.
for k,b,d,h,expected in [(0,21760,8,100,42354081792000),(1,7424,4,16,144502161408)]:
    costs=[b*b,b*(250*d+54*h),10*b]
    costs.extend(b*(10*d**m+22*h*d**(m-1)) for m in range(1,5))
    costs.append(22*b*h*d**4)
    assert max(costs)*6**3==expected
    print("k",k,"degrees",costs,"max shapes per fixed label and input",expected)
print("four-mark window, normalized measurements",9*10*10)

# Localize the excess to EVERY pair.  d=2 gives at most one target for fixed c,
# d=3 up to two.  Check the whole range of mark counts and triangle recurrence.
mins=[]
for m in range(6):
    mins.append(min(165-2*(i+j)-11*m-2*(i-m)//3-2*(j-m)//3
                    for i in range(m,21) for j in range(m,21)))
assert mins==[59,50,39,30,21,10]
t=[0]
rows=[]
for l in range(1,56):
    t.append(max(t[l-d]+min(comb(d,2),l-d) for d in range(1,min(l,10)+1)))
    if l==1:
        continue
    n=max(4*l,3*l+10)
    D=max((n+2)//3,n-comb(l,2),(n-t[l]+1)//2)
    if l==6:
        D=max(D,min(n-comb(l,2)+1,(n+1)//2))
    rows.append(D)
assert t[6:11]==[4,4,5,7,10] and min(rows)==14
print("per pair excess",mins,"distinct five-sets per pair >=",min(rows),
      "outside single pair table >=",min(rows)-comb(5,3))

# Restoring the slack on the 78 edges when P<=213 leaves exactly ten
# degree-11 edges. The two non-extreme values force all twelve at a vertex.
from itertools import combinations_with_replacement
possible=[]
for m in range(66):
    if 143+5*m>2*213:
        continue
    budget=24*213-9438+78*m
    for size in range(budget//16+1):
        for mid in combinations_with_replacement([3,5,7,9],size):
            if sum((n-1)*(11-n) for n in mid)>budget:
                continue
            h,extra=divmod(3*(286-4*m)-78-sum(n-1 for n in mid),10)
            if not extra and 0<=h<=78-size:
                possible.append((m,h,mid))
assert possible and all(m==56 and h==10 and h+len(mid)<=12 and max(mid)<h
                        for m,h,mid in possible)
assert 2*10>13
print("P<=213 edge counts before incident-edge check",possible,"after: none, P>=214")
