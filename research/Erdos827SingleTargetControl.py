"""Combinatorial control only. Pass the two arguments used by Erdos827SingleTarget.py."""
from collections import Counter
from contextlib import redirect_stdout
from itertools import combinations as C
import sys
if not __debug__:
    raise RuntimeError("enable assertions")
with redirect_stdout(sys.stderr):
    from Erdos827OrdinaryChord import act, triples, mv

def mask(s):
    return sum(1<<int(k) for k in s)
groups = [[mask(s) for s in line.split()] for line in (
    '012 034 035 136 246 237 157 067',
    '014 456 457',
    '124 245 047 167',
    '134 147',
    '345 236 156 257',
    '056 256')]
t=[x for g in groups for x in g]
assert len(t)==len(set(t)) and all(x.bit_count()==3 for x in t)
pairs=[tuple(sorted(p)) for g in groups for p in C(g,2) if (p[0]|p[1]).bit_count()<6]
marks=[a|b for a,b in pairs if (a|b).bit_count()==4]
def sets(k):
    return [u for u in range(256) if u.bit_count()==k]
def pairs_on(w):
    return tuple(sorted((a,b) for a,b in pairs if (a|b)&~w==0))
assert all(len(pairs_on(w))==1 for w in sets(5))
def rank(w):
    seq=list(range(256))
    r=0
    for a,b in pairs_on(w):
        x,y=seq[a],seq[b]
        if x!=y:
            seq=[x if i==y else i for i in seq]
            r+=1
    return r
ranks=Counter(rank(w) for w in sets(6))
print('ranks of the 28 six-sets',ranks)
assert max(ranks)<=4
print('marks on the seven-sets omitting 0 through 7',
      [sum(1 for u in marks if not (u>>i&1)) for i in range(8)])
def two(i,j):
    other=[k for k in range(4,8) if k!=i and k!=j]
    p=act((0,1,2,3,i,j,*other))
    return mv(pairs_on(p[63]),[p.index(k) for k in range(256)])
lab={4:(7,9),5:(7,9),6:(7,10),7:(7,12)}
for i,j,k in C(range(4,8),3):
    assert (two(i,j),two(i,k),two(j,k)) in triples(lab[i],lab[j],lab[k])
print('all four three-leaf comparisons pass the local projection filter')
