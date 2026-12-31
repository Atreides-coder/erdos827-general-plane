"""Finite triples, four-sum order ideals, and candidate witness comparisons for seven logs."""
from itertools import combinations as C

from functools import cache

N=7;I=tuple(range(N)); TR=list(C(I,3)); T={t:i for i,t in enumerate(TR)}; Q=list(C(I,4));QI={q:i for i,q in enumerate(Q)}; FIVE=list(C(I,5))
def ti(a,b,c):return T[tuple(sorted((a,b,c)))]
up=[sum(1<<j for j,b in enumerate(Q) if all(x<=y for x,y in zip(a,b))) for a in Q]
@cache
def ideals(i,prev):
 if i==len(Q):return (0,)
 if prev>>i&1:return tuple(x|1<<i for x in ideals(i+1,prev^(1<<i)))
 return ideals(i+1,prev)+tuple(x|1<<i for x in ideals(i+1,(prev|up[i])^(1<<i)))
@cache
def choices(f):
 choices=[]
 for t in f:
  a,b,c,d=(j for j in f if j!=t)
  for p,q in [((a,b),(c,d)),((a,c),(b,d)),((a,d),(b,c))]:
   for sign in ((-1,) if p[1]<q[1] else (-1,1)):
    pair=(ti(t,*p),ti(t,*q));ex=[]
    for j in I:
     if j==t or j in (*p,*q):continue
     l,r=ti(j,*p),ti(j,*q)
     ex.append((l,r) if (j>t)^(sign>0) else (r,l))
    choices.append((pair,tuple(ex),p,q,sign))
 return choices
CAND=[choices(f) for f in FIVE]
E=[]
for q in Q:
 edges=[]
 for a,b in C(q,2):
  u,v=(k for k in q if k not in (a,b)); edges.append((ti(a,b,u),ti(a,b,v)))
 E.append(edges)
def closure(ed,eq=()):
 parents=list(range(len(TR)))
 def root(a):
  while parents[a]!=a:a=parents[a]
  return a
 for i,j in eq:parents[root(i)]=root(j)
 roots=[root(i) for i in parents];rset=tuple(set(roots));r=[0]*len(TR);bit=[1<<i for i in range(len(TR))]
 for aa,bb in ed:
  a,b=roots[aa],roots[bb]
  if a==b:return
  r[a]|=bit[b]
 for b in rset:
  rb=r[b];bb=bit[b]
  if rb&bb:return
  if rb:
   for a in rset:
    if r[a]&bb:r[a]|=rb
 if any(r[i]&bit[i] for i in rset):return
 return roots,r

def filtered(mask):
    result = []
    for five, options in zip(FIVE, CAND):
        signs = {bool(mask & (1 << QI[q])) for q in C(five, 4)}
        if len(signs) == 1:
            sign = -1 if True in signs else 1
            options = [w for w in options if w[2][1] > w[3][1] and w[4] == sign]
        result.append(options)
    return result
