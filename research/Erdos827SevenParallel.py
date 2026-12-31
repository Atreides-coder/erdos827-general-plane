"""Front end for the four fully marked corner pentads.  Retain high multiplicity.
The five-point saturation test must be run by the accompanying shell driver.
"""
from Erdos827AllMarkedRank import *
import Erdos827SixOverlap as so
from collections import defaultdict
import sys
from collections import Counter
def fopts():
 pts=list(orbit_list())
 left=set(product(*[[e for e in EDGES if i not in e] for i in V]))
 while left:
  f=min(left)
  orb = {relabel(f,p) for p in PERMS}
  left -= orb
  groups={e:{e} for e in EDGES}
  for i,(c,d) in enumerate(f):
   a,b=so.pair(i,c),so.pair(i,d)
   U=groups[a]|groups[b]
   for e in U:groups[e]=U
  if any(any(sum(i in e for e in edges)>2 for i in V) or (len(edges) in [3,5] and len(set().union(*edges))==len(edges)) for edges in groups.values()): continue
  t=tuple(tuple(sorted(set(range(5))-{i}-set(e))) for i,e in enumerate(f))
  if not any(not so.forbidden(n,v,5) for n,v in so.branches({(i,):e for i,e in enumerate(t)},5)): continue
  if f in pts and pts.index(f) in [3,6,9,10,16]: continue
  for x in {relabel(t,p) for p in PERMS}: yield x
def data():
   opt=list(fopts())
   assert len(opt)==1194


   def extend(i, t):
      B = sorted(set(range(6)) - {i})
      return {
         so.pair(i, j): so.pair(B[a], B[b]) for j, (a, b) in zip(B, t, strict=True)
      }

   H = [p for p in permutations(range(6)) if max(p[:2]) < 2]
   H0 = [p for p in H if p[0] == 0]

   def orbit(table, group):
      return min(
         tuple(
            sorted(
               (so.pair(p[i], p[j]), so.pair(p[a], p[b]))
               for (i, j), (a, b) in table.items()
            )
         )
         for p in group
      )

   by_side = defaultdict(list)
   for t in opt:
      y = extend(1, t)
      by_side[y[0, 1]].append(y)
   seen = set()
   for v in opt:
      x = extend(0, v)
      if orbit(x, H0) != tuple(sorted(x.items())):
         continue
      for y in by_side[x[0, 1]]:
         assert len(x | y) == 9
         seen.add(orbit(x | y, H))
   assert len(seen)==5068
   return sorted(seen)


def alls():
 p=(4,5,0,1,2,3)
 count=0
 for i,T in enumerate(data()):
  t = {so.pair(p[i], p[j]): so.pair(p[a], p[b]) for (i, j), (a, b) in T}
  for n,v in so.branches(t,6):
   count+=1
   if so.forbidden(n,v,6): continue
   _, h = v.pop((4, 5))
   j = next(i for i, t in enumerate(h) if t)
   assert abs(h[j]) == 1 and all(not x[j] for _, x in v.values())
   v = so.shorten({ij: (b, a[:j] + a[j + 1 :]) for ij, (b, a) in v.items()})
   if len({v[0,1],v[2,3]})+len({v[0,2],v[1,3]})+len({v[0,3],v[1,2]})<=4: continue
   yield i,t,n,v
 assert count==12332
 print('five 1194 six-orbits 5068 phase branches',count)
dat=list(alls())
assert len(dat)==3542

data = {}
M = defaultdict(set)
def e(a,b):
 return (a,b) if a<b else (b,a)
def proj(P,i,j):
 V=[0,1,2,i,j]
 return tuple(combos[h].index(e(V.index(a),V.index(b))) for h in range(5) for a,b in (P[tuple(sorted(set(V)-{V[h]}))],))
combos = [list(combinations(sorted(set(range(5))-{i}),2)) for i in range(5)]
def rev(t):
 p=[0,1,2,4,3]
 return tuple(combos[i].index(e(p[a],p[b])) for i,j in enumerate(p) for a,b in [combos[j][t[j]]])
for k,(t,T,n,v) in enumerate(dat):
 if t in data: continue
 data[t]=True
 for h in permutations(range(4)):
  p=(*h,4,5)
  P={tuple(sorted(set(p)-{p[i],p[j]})):e(p[a],p[b]) for (i,j),(a,b) in T.items()}
  A,B=proj(P,3,4),proj(P,3,5)
  M[A].add(B);M[B].add(A)
print(len(M),sum(map(len,M.values())),len(data))
# center 3, neighbors 4,5, target 6. R=(3,4), S=(3,5), T=(6,4), U=(6,5) with quadruple labels.
print('gather',flush=True)
N=defaultdict(list)
for A in M:
 for B in M[A]:
  if A<=B:
   N[A,B].append(A)
R={A:rev(A) for A in M}
Z={A:[rev(t) for t in M[R[A]]] for A in M if R[A] in M}
print(len(Z))
H=[(*p,3,4) for p in permutations(range(3))]
def act(t,p):
 s=[None]*5
 for i,j in enumerate(p):
  a,b=combos[i][t[i]]
  s[j]=combos[j].index(e(p[a],p[b]))
 return tuple(s)
base=[]
for A,B in N:
 if A in Z and B in Z and not any(tuple(sorted([act(A,p),act(B,p)])) < (A,B) for p in H):
  base.append((A,B))
print('base',len(base),flush=True)
print('quad',sum(sum(Counter(x[4] for x in Z[A])[i]*Counter(x[4] for x in Z[B])[i] for i in range(6)) for A,B in base))
assert (len(M),sum(map(len,M.values())),len(data),len(base))==(1194,111654,2366,9345)
def E(x): return ''.join(map(str,x))
with open(sys.argv[1],'w') as fout:
 for A in sorted(Z): print(0,E(A),len(Z[A]),*(E(x) for x in Z[A]),file=fout)
 for A,B in base: print(1,E(A),E(B),file=fout)
