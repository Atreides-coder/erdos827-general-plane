"""Exact check for three equal passive radii. Requires Python 3 and python-flint 0.9."""
from flint import fmpz_mpoly_ctx, nmod_poly, fmpz
from itertools import combinations, product
assert __debug__
R=fmpz_mpoly_ctx.get(('P','u','v','w','b'))
P,u,v,w,b=R.gens()
s=u*v*w
s1=s*(u+v+w)-1
s3=s*s-u*v-u*w-v*w
d=(w-u)*(w-v)
h=2*(P*w*w+1)
A=P*d-h
B=d-u*v*h
C=h*(u+v)
J=(4+b*b)*s*C + (2*s1+b*s3)*A+(b*s1-2*s3)*B
K=(P*P+1)*(A*A-B*B+b*A*B)**2-P*P*d*d*(4+b*b)*(A*A+B*B)
res=J.resultant(K,'b')
base=(P*w*w+1)*(P*u*v+1)*(v-w)**2*(u-w)**2*(A*A+B*B)**2
F=res//(4*base)
assert res==4*base*F and F.degrees()==(8,7,7,10,0) and len(F)==534
# Irreducibility by total-degree preserving specialization, no multivariate factoring.
p0=1009
assert fmpz(p0).is_prime()
t=nmod_poly([0,1],p0)
line=(t+25,2*t+625,3*t+126,4*t+325)
phi=sum(int(h)*line[0]**e[0]*line[1]**e[1]*line[2]**e[2]*line[3]**e[3] for e,h in F.to_dict().items())
assert F.total_degree()==phi.degree()==28
x=t
for i in range(1,29):
    x=pow(x,p0,phi)
    if i in (4,14): assert (x-t).gcd(phi).degree()==0
assert x==t
print('resultant',len(res),res.degrees())
print('irreducible',len(F),F.degrees(),phi)
prime=1000003
assert fmpz(prime).is_prime() and any(int(c)%prime for c in F.coeffs())
def inv(v):
    return pow(int(v),-1,prime)
def sqrt(v):
    assert prime%4==3
    z=pow(v,(prime+1)//4,prime)
    assert z*z%prime==v%prime and z
    return z
def radius2(x,y,z):
    X,Y,Z=[((a[0]-b[0])**2+(a[1]-b[1])**2)%prime for a,b in [(x,y),(y,z),(z,x)]]
    H=((x[0]-z[0])*(y[1]-z[1])-(x[1]-z[1])*(y[0]-z[0]))%prime
    return X*Y*Z*inv(4*H*H)%prime
a,U,V,W=182860,2,11,13
def ub(q):
    r=q.subs({'P':a,'u':U,'v':V,'w':W})
    return nmod_poly([int(r[(0,0,0,0,i)]) for i in range(3)],prime)
j,k=ub(J),ub(K)
assert int(F(a,U,V,W,0))%prime==0
assert j.degree()==k.degree()==2
l=j[2]*k-k[2]*j
assert l.degree()==1
beta=(-int(l[0])*inv(l[1]))%prime
assert beta==815253 and not j(beta) and not k(beta)
print('sample',a,U,V,W,beta,'J,K,linear',j,k,l)
def ev(q):return int(q(a,U,V,W,beta))%prime
aa,bb,ss,tt=map(ev,(A,B,s1,s3))
assert ev(base)%prime!=0
cx=(2*ss+beta*tt)*inv((4+beta*beta)*U*V*W)%prime
cy=(beta*ss-2*tt)*inv((4+beta*beta)*U*V*W)%prime
assert (aa*cx+bb*cy+ev(C))%prime==0
def Q(x,y):return (x*x-y*y+beta*x*y)%prime
lam2=Q(U-cx,inv(U)-cy)*inv(Q(aa,bb))%prime
assert lam2==695897
I=[(r,inv(r)) for r in (U,V,W)]
c,d=[(i*sqrt(a)%prime,i*inv(sqrt(a))%prime) for i in (1,-1)]
e,f=[((cx+i*aa*sqrt(lam2))%prime,(cy+i*bb*sqrt(lam2))%prime) for i in (1,-1)]
print('I',I,'c,d,e,f',c,d,e,f)
assert len({Q(x-cx,y-cy) for x,y in I+[e,f]})==1
for X in I:assert radius2(X,c,d)==radius2(X,e,f)
for C1,E1 in product((c,d),(e,f)):
    T=[radius2(*t) for t in combinations(I+[C1,E1],3)]
    assert len(set(T))==10 and min(T)>0
    print(C1,E1,*T)
print('PASS 4 x 10')
