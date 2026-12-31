import sys
from functools import cache
from itertools import permutations as perm, combinations as C, combinations_with_replacement as CR
from collections import Counter,defaultdict
mask=range(256)
def act(p):return [sum((x>>i&1)<<pi for i,pi in enumerate(p)) for x in mask]
def mv(edges,p):return tuple(sorted(tuple(sorted((p[i],p[j]))) for i,j in edges))
def chk(edges):
 c={};E=set()
 for a,b in edges:
  X=c.get(a,{a});Y=c.get(b,{b})
  if X==Y:continue
  for i in X:
   for j in Y:
    f=i|j
    if f.bit_count()==6:continue
    m=(f,) if f.bit_count()==5 else [(f|1<<l) for l in range(8) if not(f>>l&1)]
    for g in m:
     if g in E:return False
     E.add(g)
  for i in X|Y:c[i]=X|Y
 return True
leaf=tuple((15^(1<<i),1<<i|1<<j) for i in range(4) for j in range(4) if i!=j)
L=(7,9)
perms=[act(a+(4,5,6,7)) for a in perm(range(4))]
src=defaultdict(dict)
U=defaultdict(set)
W={}
for label in range(2):
 for line in open(sys.argv[1+label]):
  f,q,b,*e=line.split(); e=list(map(int,e)); q=int(q);b=int(b)
  key=tuple(sorted(tuple(sorted(x)) for x in zip(e[::2],e[1::2])))
  for p in perms:
   s,t=(p[7],p[9]),(p[b],p[q])
   if s!=L:continue
   h=mv(key,p)
   src[t,h].setdefault((p[2],label),set()).add(f)
   U[t].add(h)
print('pairs',list(map(len,U.values())))
def agree(G,H):
 for p in (2,4):
  for l in (0,1):
   a=G.get((p,l),set());b=H.get((p,l),set())
   if a and b and ('_'in a or '_'in b or not a.isdisjoint(b)):break
  else:return False
 return True
swap45=act((0,1,2,3,5,4,6,7))
sw56=act((0,1,2,3,4,6,5,7))
rot=act((0,1,2,3,5,6,4,7))
def mp(i,p):return (p[i[0]],p[i[1]])
normal={i:next(p for p in perms if mp(i,p)==L) for i in leaf}
def inverse(p):return [p.index(i) for i in mask]
@cache
def lut(i,j):
 p=normal[i];q=normal[j]
 u={mv(e,inverse(p)):src[mp(j,p),e] for e in U[mp(j,p)]}
 v={mv(mv(e,inverse(q)),swap45):src[mp(i,q),e] for e in U[mp(i,q)]}
 return {k:(u[k],v[k]) for k in u.keys()&v.keys()}
@cache
def triples(i,j,k):
 X=lut(i,j);Y=lut(i,k);Z=lut(j,k)
 W={e:set(f for f in Z if agree(Y[e][1],Z[f][1])) for e in Y}
 sol=[]
 for x in X:
  choices={z for z in Z if agree(X[x][1],Z[z][0])}
  for y in Y:
   if not agree(X[x][0],Y[y][0]):continue
   for z in choices&W[y]:
    on=x+mv(y,sw56)+mv(z,rot)
    if chk(on):sol.append((x,y,z))
 return sol
def rep(S):
 return min(tuple(sorted(mp(i,p) for i in S)) for p in perms)

# Labels are ordered pairs of bitsets (old triangle, chord).
# Each of the three chosen labels must be different.
orbits=Counter(rep(z) for z in C(leaf,3) if len(set(i[0] for i in z))>=2)
assert sum(orbits.values())==216 and len(orbits)==12
for S in sorted(orbits):
 n=len(triples(*S))
 print(S, orbits[S], n, flush=True)
 assert n==0

def embed(i,j):
 return act((0,1,2,3,4+i,4+j,*[4+k for k in range(4) if k not in [i,j]]))
pair=list(C(range(4),2)); emb=[embed(*p) for p in pair]
def agg4(T):
 R=[triples(*[T[i] for i in X]) for X in C(range(4),3)]
 if any(not r for r in R):return
 a,b,c,d=R
 F=defaultdict(list);G=defaultdict(set);D=set(d)
 for x,z,v in b:F[x].append((z,v))
 for y,z,w in c:G[y,z].add(w)
 for x,y,u in a:
  for z,v in F[x]:
   for w in G[y,z]:
    if (u,v,w) not in D:continue
    L=x,y,z,u,v,w
    on=sum([mv(t,p) for p,t in zip(emb,L)],())
    if chk(on):yield L

# Two distinct targets with two leaves on each, on one chord per target.
doubles=Counter(rep((i,i,j,j)) for i,j in C(leaf,2) if i[0]!=j[0])
assert sum(doubles.values())==54 and len(doubles)==4
for S in sorted(doubles):
 n=sum(1 for _ in agg4(S))
 print(S,doubles[S],len(triples(*S[:3])),len(triples(*S[1:])),n,flush=True)
 assert n==0
