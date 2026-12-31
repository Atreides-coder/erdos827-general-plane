"""Exact checks for the two families of six-point products. Standard library only."""
from itertools import combinations,product
from math import prod
if not __debug__:raise RuntimeError('run without -O')
V=range(6)
T=list(combinations(V,3))
E=list(combinations(V,2))
PLUS=[
'012 013 024 035 045 125 134 145 234 235',
'014 015 023 024 035 123 125 134 245 345',
'013 015 024 025 034 123 124 145 235 345',
'012 014 025 034 035 123 135 145 234 245',
'012 015 023 034 045 124 134 135 235 245',
'013 014 023 025 045 124 125 135 234 345']
R=[[1 if ''.join(map(str,t)) in w.split() else -1 for t in T] for w in PLUS]
def parts(S):
 if not S:yield ();return
 for x in S[1:]:
  for h in parts(tuple(y for y in S[1:] if y!=x)):
   yield ((S[0],x),)+h
M=list(parts(tuple(V)))
def rows(m):
 a=[0]*len(T);b=a.copy()
 for signs in product((0,1),repeat=3):
  t=tuple(sorted(e[x] for e,x in zip(m,signs)))
  a[T.index(t)]=(-1)**sum(signs)
 for e,f in zip(m,m[1:]+m[:1]):
  for x in f:b[T.index(tuple(sorted((*e,x))))]=1
  for x in e:b[T.index(tuple(sorted((*f,x))))]=-1
 return a,b
def check_rows():
 for w in R:
  assert sum(w)==0
  for e in E:assert sum(z for t,z in zip(T,w) if set(e)<=set(t))==0
 assert not any(map(sum,zip(*R)))
 lookup={}
 for i,j in E:
  u=[(x+y)//2 for x,y in zip(R[i],R[j])];v=[(x-y)//2 for x,y in zip(R[i],R[j])]
  h=[m for m in M if all(f==g or f==[-k for k in g] for f,g in zip(rows(m),(u,v)))]
  assert len(h)==1 and h[0] not in lookup
  lookup[h[0]]=(i,j)
 assert len(lookup)==15
 for (m,e),(n,f) in combinations(lookup.items(),2):
  assert bool(set(m)&set(n)) == set(e).isdisjoint(f)
 assert [M.index(k) for k in lookup]==[0,12,10,8,4,7,5,9,13,1,3,11,14,6,2]
 print('matching indices by order of pair', [M.index(k) for k in lookup])
# Sparse polynomials in a,b,c,d
class Poly:
 def __init__(self,x):
  if isinstance(x,int):self.p={(0,0,0,0):x} if x else {}
  elif isinstance(x,Poly):self.p=x.p
  else:self.p={e:k for e,k in x.items() if k}
 def __neg__(self):return Poly({e:-k for e,k in self.p.items()})
 def __add__(self,y):
  d=self.p.copy()
  for e,c in Poly(y).p.items():d[e]=d.get(e,0)+c
  return Poly(d)
 __radd__=__add__
 def __sub__(self,y):return self+-Poly(y)
 def __rsub__(self,y):return Poly(y)+-self
 def __eq__(self,y):return self.p==Poly(y).p
 def __mul__(self,y):
  d={}
  for e,c in self.p.items():
   for f,b in Poly(y).p.items():
    g=tuple(i+j for i,j in zip(e,f));d[g]=d.get(g,0)+c*b
  return Poly(d)
 __rmul__=__mul__
def cross(x,y):return [x[i-2]*y[i-1]-x[i-1]*y[i-2] for i in range(3)]
def det(x,y,z):return sum(a*b for a,b in zip(x,cross(y,z)))
def frame(a,b,c,d):
 return [[1,0,0],[0,1,0],[0,0,1],[1,1,1],[a,b,1],[c,d,1]]
def calc(v,F):
 return prod(f for f,w in zip(F,v) if w==1),prod(f for f,w in zip(F,v) if w==-1)
def algebra():
 a,b,c,d=[Poly({tuple(int(i==j) for j in range(4)):1}) for i in range(4)]
 P=frame(a,b,c,d);F=[det(*(P[i] for i in t)) for t in T]
 D=det(*[[x*y,x*z,y*z] for x,y,z in P[3:]])
 assert D!=0
 signs=[]
 for m in M:
  u,v=rows(m);x,y=calc(u,F);p,q=calc(v,F)
  assert (x-y)==D or (x-y)==-D
  signs.append(1 if x-y==D else -1)
  L=det(*(cross(P[i],P[j]) for i,j in m))
  assert L!=0 and (p-q==L*D or p-q==-L*D)
 assert set(signs)=={-1}
 print('signed first product differences, sign vs determinant',signs[0])
 assert sum(x-y for x,y in (calc(w,F) for w in R))==0
 for h,t in enumerate(T):
  gradient=sum(x if w[h]>0 else -y for w,(x,y) in ((w,calc(w,F)) for w in R))
  complement=T.index(tuple(i for i in V if i not in t))
  assert gradient==(-1)**sum(t)*F[h]*F[complement]*D*D
 print('ten-factor identity and 20 derivatives verified')
# Exact projective examples in Q[sqrt(N)].
class Q:
 def __init__(self,a,b=0):
  if isinstance(a,Q):self.x,self.y=a.x,a.y
  else:self.x,self.y=a,b
 def __add__(self,o):
  o=Q(o);return Q(self.x+o.x,self.y+o.y)
 __radd__=__add__
 def __neg__(self):return Q(-self.x,-self.y)
 def __sub__(self,o):return self+-Q(o)
 def __rsub__(self,o):return Q(o)+-self
 def __mul__(self,o):
  o=Q(o);return Q(self.x*o.x+N*self.y*o.y,self.x*o.y+self.y*o.x)
 __rmul__=__mul__
 def __eq__(self,o):return (self.x,self.y)==(Q(o).x,Q(o).y)
def examples():
 global N
 for N,target in [(5,(0,10,10)),(2,(4,6,6))]:
  if N==5:P=frame(Q(1,1),Q(-1,1),Q(3,1),Q(1,1))
  else:P=frame(Q(2,2),Q(6,4),Q(0,1),Q(2,2))
  P[4][2]=P[5][2]=2
  H=[(x+2*z,2*y-z,x+3*y+7*z) for x,y,z in P]
  assert all(z!=0 for x,y,z in H)
  F=[det(*(H[i] for i in t)) for t in T]
  assert all(x!=0 for x in F)
  def det4(W):
   return sum((-1)**i*p[0]*det(*(t[1:] for j,t in enumerate(W) if i!=j)) for i,p in enumerate(W))
  for w in combinations(H,4):
   assert det4([(z*z,x*z,y*z,x*x+y*y) for x,y,z in w])!=0
  A=B=C=0
  for m in M:
   u,v=rows(m);x,y=calc(u,F);p,q=calc(v,F)
   assert x!=y
   A+=int(x==-y);B+=int(p==q or p==-q)
   C+=int(det(*(cross(H[i],H[j]) for i,j in m))==0)
  assert (A,B,C)==target
  def rad(t):
   e=prod((H[i][0]*H[j][2]-H[j][0]*H[i][2])*(H[i][0]*H[j][2]-H[j][0]*H[i][2])+(H[i][1]*H[j][2]-H[j][1]*H[i][2])*(H[i][1]*H[j][2]-H[j][1]*H[i][2]) for i,j in combinations(t,2))
   q=F[T.index(t)]*prod(H[i][2] for i in t)
   return e,q*q
  def good(w):
   return all(a*d!=b*c for (a,b),(c,d) in combinations(map(rad,combinations(w,3)),2))
  count=sum(good(w) for w in combinations(V,5))
  assert count==6
  print(N,(A,B,C),'good windows of 6',count)
if __name__=='__main__':
 check_rows();algebra();examples()
