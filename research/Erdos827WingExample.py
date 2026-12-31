from fractions import Fraction as Q
from itertools import combinations as C
class J:
 def __init__(self,x,v=(0,0,0)):self.x=Q(x); self.v=v
 def __add__(a,b):
  b=j(b); return J(a.x+b.x,tuple(u+v for u,v in zip(a.v,b.v)))
 __radd__=__add__
 def __neg__(a): return J(-a.x,tuple(-u for u in a.v))
 def __sub__(a,b):return a+-b
 def __rsub__(a,b):return b+-a
 def __mul__(a,b):
  b=j(b);return J(a.x*b.x,tuple(u*b.x+v*a.x for u,v in zip(a.v,b.v)))
 __rmul__=__mul__
 def inv(a):return J(1/a.x,tuple(-u/a.x**2 for u in a.v))
 def __truediv__(a,b):return a*j(b).inv()
 def __rtruediv__(a,b):return b*a.inv()
def j(t):return t if isinstance(t,J) else J(t)
def dot(p,q):return sum(a*b for a,b in zip(p,q))
def sub(p,q):return tuple(a-b for a,b in zip(p,q))
def det(p,q):return p[0]*q[1]-p[1]*q[0]
def inv(p):return tuple(i/dot(p,p) for i in p)
def refl(p,q):return tuple(2*i*dot(q,p)/dot(p,p)-v for i,v in zip(p,q))
def wing(t,s):
 a,b=(1-t*t)/(1+t*t),2*t/(1+t*t)
 def p(r):
  k=(1-a/l)/(a+b*r)
  return inv((1/l+k,k*r))
 u,v=p(s),p(-s)
 P,S=[i+j for i,j in zip(u,v)]
 B=(l-P)/S
 return (u,v),B,S-B*P
def gen():
 H,J0,K,I=[wing(*w[i:i+2]) for i in range(0,8,2)]
 for (p,q),B,C0 in (H,J0,K,I):
  X,Y=[(a.x+b.x)/2 for a,b in zip(p,q)]
  assert X*X-Y*Y-l.x*X+2*B.x*X*Y+C0.x*Y!=0
 _,B,C0=H
 _,D,E=J0
 X=(E-C0)/(2*(B-D)); t=B*X+C0/2
 Y=j(Q(344,145))
 Y=Y-(Y*Y-2*t*Y-X*(X-l))/(2*(Y-t))
 M=X,Y
 _,B,C0=K
 s=w[8]; X=(l-C0*s)/(1-s*s+2*B*s)
 N=X,X*s
 y,a=I[0]
 p,q,r=map(inv,[y,a,M])
 v,u=refl(p,sub(q,p)),refl(r,sub(p,r))
 k=det(sub(r,p),u)/det(v,u)
 b=inv(tuple(i+k*h for i,h in zip(p,v)))
 return dict(zip('xabcdefghyLMN',[(j(0),j(0)),a,b,*H[0],*K[0],*J0[0],y,(l,j(0)),M,N]))
w=[J(a,(1,k,k*k)) for k,a in enumerate([Q(1,7),Q(4,5),Q(4,3),Q(1,4),2,3,3,4,7,Q(1,2)],1)]
l=w[9]; A=gen()
def tr(p,q,r):
 return p[0]*det(q[1:],r[1:])+p[1]*det(q[2:]+q[:1],r[2:]+r[:1])+p[2]*det(q[:2],r[:2])
def test(T):
 a,b,c,d=[A[i] for i in T]; z=sub(b,a)
 U=[(f(z,sub(p,a))/dot(z,z)).v for p in [c,d] for f in (dot,det)]
 return any(tr(*r) for r in C(U,3))
bad4=[''.join(t) for t in C(A,4) if not test(t)]
print('rank',len(bad4),bad4[:25])
assert not bad4
A={i:tuple(t.x for t in p) for i,p in A.items()}
for i,p in A.items():print(i,*p)
def sq(p):return dot(p,p)
def R(a,b,c):
 p,q=sub(b,a),sub(c,a)
 return sq(p)*sq(q)*sq(sub(p,q))/(4*det(p,q)**2)
tab={T:R(*(A[i] for i in T)) for T in C(sorted(A),3)}
assert {''.join(T) for T,r in tab.items() if r==Q(1,4)}==set('axy bxy cdx efx ghx'.split())
for t in C(A,4):
 o,*rest=t
 a,b,c=[sub(A[i],A[o]) for i in rest]
 assert sq(a)*det(b,c)+sq(b)*det(c,a)+sq(c)*det(a,b)!=0
def pairs(t):
 return [(''.join(a),''.join(b)) for a,b in C(C(sorted(t),3),2) if tab[a]==tab[b]]
marks={frozenset(t):pairs(t) for t in C(A,4) if pairs(t)}
assert len(marks)==12 and all(len(z)==1 for z in marks.values())
print('marks',list(marks.values()))
from collections import Counter
cnt=Counter()
mix=[]
for t in C(A,5):
 z=pairs(t)
 cnt[len(z)]+=1
 if z and not any(frozenset(u) in marks for u in C(t,4)):mix.append(z)
print(cnt,mix)
assert cnt=={0:1178,1:104,2:2,3:3}
assert len(mix)==9 and all(len(z)==1 for z in mix)
assert Counter(Counter(tab.values()).values())=={1:259,2:11,5:1}
