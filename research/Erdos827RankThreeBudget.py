"""Check the scalar and 4-triangle support interfaces for the rank-three proof.
The geometry and specialization arguments are in the accompanying note.
"""
from itertools import combinations
from fractions import Fraction as F
from pathlib import Path

if not __debug__:
    raise RuntimeError("Run with assertions enabled")

lines=Path(__file__).with_name("Erdos827RankThreeWeights.txt").read_text().splitlines()
row,=[r for r in lines if r.startswith("a 4 b 0 minimum ")]
m=int(row.split()[5])
L=F(1716*m,7*120*504*10**10)
assert 733<L<734
print("lower bound for 4J+q", L, "rounds up to 734")
for d in range(11):
    capacity=F(3,2)*(d-2)*(d-3)
    charge=0 if d<4 else 3*(d//3)
    assert charge<=capacity
for u in range(1,4):
    for j in range(u):
        z=0 if j==2 else u*(u-1)//2-j
        assert 6*j+2*z<=4*u
for J in range(191):
    for z0 in range(287):
        upper=410+z0
        assert 3*(429-upper)+9*z0>=57>J//4
    lower=429-J//12
    assert lower>=414 and lower-2*J>=34
    assert 734+lower>=1148
print("H8: n4 >= 57, n4 <= 47")
print("H6: B >= 414, q >= 34, 6J+2q >= 1148")
# Label four triangles. Each nonzero 4-bit column is a point incident to
# the subset of triangles given by the bits. Equal columns are allowed.
# A connected support can be built by appending one intersecting triangle.
gen={(1,1,1)}
for k in range(1,4):
    nxt=set()
    for v in gen:
        for h in range(1,4):
            for A in combinations(range(len(v)),h):
                w=tuple(sorted([x+(1<<k) if i in A else x for i,x in enumerate(v)]+[1<<k]*(3-h)))
                if any(sum((x>>i)&(x>>k)&1 for x in w)==3 for i in range(k)):
                    continue
                nxt.add(w)
    gen=nxt
count=0
for v in gen:
    if len(v)<7:continue
    T=[frozenset(j for j,m in enumerate(v) if m>>i&1) for i in range(4)]
    if any(len(a&b&c)>=2 for a,b,c in combinations(T,3)):continue  # fixed chord
    J={a|b for a,b in combinations(T,2) if len(a&b)==2}
    Q={a|b for a,b in combinations(T,2) if len(a&b)==1 and not any(c<=a|b for c in J)}
    assert len(J)<=2 and 2*len(J)+len(Q)<=8
    if 6*len(J)+2*len(Q)>16:
        count+=1
        assert len(v)==7 and 15 in v and len(J)==2
assert count
print("four-triangle positive supports:",count,"ordered connected incidence patterns, all on seven points with a common vertex")
assert 3*414 > 4*286+8*12
