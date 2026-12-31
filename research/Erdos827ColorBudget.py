# additive observation types (d,g,cost)
"""Three-dimensional branch, at most four triangles per intersecting
component, one all-marked pentad. Run with a standard Python >= 3.10.
See sections 4-6 of the companion Markdown file for the proof.
"""
from itertools import combinations_with_replacement as comb
assert __debug__
from collections import Counter
def values(cost,ds):
 return [(d,g,3*(d-2)**2-(d-2)+[4,0,2][g]-cost) for d,g in ds]
normal=values(0,[(1,1),(1,0),(2,0),(2,2)])
Avals=values(2,[(2,0),(3,0),(3,1),(4,0)])
Bvals=values(6,[(3,0),(4,0),(4,1)])
tr=values(2,[(2,2),(3,2),(4,2)])
def codes(r):
 if r==0:return [()]
 return [p for p in comb(normal,r) if sum(v[2] for v in p)<=10]
def generate():
 # j,k count H(1,3),H(1,4). N omits ordinary (2,1) rows.
 # Supplementary rows of cost at most 10 over-approximate all incidences.
 for j in range(5):
  for k in range(2):
   if 3*j+8*k>12:continue
   for sizecost in (12,18):
    for i in range(6):
     for N in codes(i):
      for S in comb(Avals,2+3*j):
       for T in comb(Bvals,4*k):
        for U in comb(tr,4):
         group=N+S+T+U
         total=sizecost+sum(z for d,g,z in group)
         if total>22 or (22-total)%6: continue
         if 4+sum(d-2*g for d,g,z in group):continue
         if sum(d-2 for d,g,z in group)%4:continue
         yield (j,k,sizecost,total,Counter((d,g) for d,g,z in group), tuple(sorted(d for d,g,z in S)), tuple(sorted(d for d,g,z in U)),tuple(sorted(d for d,g,z in T)))
from itertools import combinations,permutations
from functools import reduce,lru_cache
from operator import xor
from collections import defaultdict
V=range(13)
def mask(v):
 return sum(1<<i for i in v)
def tri(a,b,c):
 return mask((a,b,c))
TA=[tri(0,1,4),tri(2,3,4)]
TC=[tri(a,b,4) for a in [0,1] for b in [2,3]]
forbidden={mask(t) for t in combinations(range(5),3)}
tt={mask(t):sum(1<<(13*i+j) for i,j in combinations(t,2)) for t in combinations(V,3)}
def parity(T):
 return reduce(xor,(tt[t] for t in T),0)
def union(T):
 return reduce(int.__or__,T,0)
# Each H(1,3) is represented by three triples with a common pair.
# Two distinct curves may share at most three points in this case.
allstar={}
byedge=defaultdict(list)
for a,b in combinations(V,2):
 for xyz in combinations(set(V)-{a,b},3):
  S=tuple(tri(a,b,x) for x in xyz)
  if (union(S)&31).bit_count()>3:continue
  allstar[S]=union(S)
  byedge[parity(S)].append(S)
# Every d=1 triple avoids being fully contained in the all-marked pentad.
neg=[defaultdict(list) for _ in range(3)]
for j in range(3):
 for F in combinations(tt.keys()-forbidden,j):neg[j][parity(F)].append(F)
@lru_cache(None)
def extend(mx):
 L=[]
 for S,m in allstar.items():
  # unused exterior labels are interchangeable, put new centres first
  new=m>>mx
  if new&(new+1):continue
  t=reduce(int.__and__,S)>>mx
  if t&(t+1):continue
  L.append((S,m,max(mx,m.bit_length())))
 return L
def ok(T,N):
 return all((sum(t>>v&1 for t in T)-sum(t>>v&1 for t in N))%3==0 for v in V)
def search(h,sp,tr,n):
 assert set(sp)<={2,3}
 k=sp.count(3)
 for u in set(permutations(tr)):
  T0=tuple(t for t,d in zip(TC,u) for _ in range(d-2))
  for i in range(max(0,k-3*h),min(k,2)+1):
   for extra in combinations(TA,i):
    T=T0+extra
    yield from trees(T,5,(),h,k-i,n)
def trees(T,mx,cur,h,k,n):
 if h==0:
  for N in neg[n].get(parity(T),()):
   if ok(T,N):yield T,N,cur
  return
 if h==1 and k==3 and n==0:
  for S in byedge.get(parity(T),()):
   if any((allstar[S]&allstar[C]).bit_count()>3 for C in cur):continue
   if ok(T+S,()):yield T+S,(),cur+(S,)
  return
 for S,m,nextmx in extend(mx):
  if any((m&allstar[C]).bit_count()>3 for C in cur):continue
  for j in range(max(0,k-3*h+3),min(k,3)+1):
   for A in combinations(S,j):
    yield from trees(T+A,nextmx,cur+(S,),h-1,k-j,n)
if __name__=='__main__':
 R=list(generate())
 S=sorted(set((h,k,s,t,w,g[1,0]+g[1,1]) for h,k,c,u,g,s,t,w in R))
 print(len(R),len(S))
 for h,k,s,t,w,n in S:
  assert k==0
  ans=list(search(h,s,t,n))
  assert n<=2
  print(h,s,t,n,len(ans),ans[:1],flush=True)
  if ans:
   assert ans==[((),(),())]
 assert (len(R),len(S))==(34,17)
 survivors={(c,u,g[2,0],g[2,2]) for h,k,c,u,g,s,t,w in R
            if all(d==2 for d,v in g)}
 assert survivors=={(12,16,2,4),(18,22,2,4),(12,22,3,5)}
 print('Remaining (size cost, total, g0, g2):', sorted(survivors))
