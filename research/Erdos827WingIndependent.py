"""Read the rational example as printed, without importing its generator.
Verify by integer determinants, and check the window counts and the bookkeeping
of the 206-window corollary independently. Needs Python 3.10+ only."""
from pathlib import Path
from fractions import Fraction
from math import lcm
from itertools import combinations
from collections import Counter
import re
base=Path(__file__).resolve().parent
coords={}
for a,b,c in re.findall(r'^\| \$([a-zA-Z])\$ \| \$(-?[0-9/]+)\$ \| \$(-?[0-9/]+)\$ \|$',(base/'Erdos827WingSplit.md').read_text(),re.M):
    coords[a]=(Fraction(b),Fraction(c))
assert set(coords)==set('xabcdefghyLMN')
scale=lcm(*(v.denominator for point in coords.values() for v in point))
A={i:tuple(int(scale*v) for v in point) for i,point in coords.items()}
def det(M):
    if len(M)==1: return M[0][0]
    return sum((-1)**i*v*det([row[:i]+row[i+1:] for row in M[1:]]) for i,v in enumerate(M[0]))
def rows(T):
    return [[x,y,1,-x*x-y*y] for x,y in map(A.get,T)]
for W in combinations(A,4):
    assert det(rows(W))
rad={}
for T in combinations(A,3):
    m=rows(T)
    D,E,F,G=[det([r[:i]+r[i+1:] for r in m]) for i in range(4)]
    assert G
    # Equation of a circle through T: x²+y²+(D/G)x−(E/G)y+F/G = 0.
    rad[frozenset(T)]=Fraction(D*D+E*E-4*F*G,4*G*G*scale*scale)
F=list(map(frozenset,('xya','xyb','xcd','xef','xgh')))
assert set(T for T,r in rad.items() if r==Fraction(1,4))==set(F)
def vals(W):
    return Counter(rad[frozenset(T)] for T in combinations(W,3))
bad={frozenset(W) for W in combinations(A,4) if len(vals(W))<4}
assert len(bad)==12
mix=set()
cnt=Counter()
for W in map(frozenset,combinations(A,5)):
    n=sum(v*(v-1)//2 for v in vals(W).values())
    cnt[n]+=1
    if n and not any(B<=W for B in bad):
        assert n==1 and vals(W)[Fraction(1,4)]==2
        mix.add(W)
assert mix=={a|b for a,b in combinations(F,2) if len(a|b)==5}
assert cnt=={0:1178,1:104,2:2,3:3}
print("Integer check: 286 noncollinear, 715 nonconcyclic, 1287 windows",dict(cnt),"unique mixed",len(mix))
D=set.union(*(set(T) for T in F))
Z=set(A)-D
# Examine both complete components. For one F triangle plus U from D
# select xUz using an external z and check that T+xUz is a mixed window.
for extra in ([],[frozenset("yLM")]):
    full=F+extra
    assert {tuple((i,j)) for i,j in combinations(range(len(full)),2)
            if len(full[i]&full[j])==2}=={(0,1)}
    counts=Counter()
    for W in map(frozenset,combinations(A,5)):
        inside=[T for T in F if T<=W]
        if not inside:continue
        if len(inside)==2:
            counts["repeated edge" if set("xyab")<=W else "mixed"]+=1
            continue
        T,=inside
        UV=W-T
        if UV & D:
            U=next(iter(UV&D))
            assert any(U in S and len(S-W)==1 and (S|T) in mix for S in F)
            counts["one; external equal-radius circle"]+=1
        else:
            assert UV<=Z
            assert all(UV&set(pair) for pair in combinations(Z,2))
            assert any(not (S&(W-{"x"})) for S in F[2:])
            counts["one; shared marker"]+=1
    assert counts=={"one; external equal-radius circle":174,"one; shared marker":15,
                    "mixed":9,"repeated edge":9}
    print("component size",len(full),"labels",dict(counts))
