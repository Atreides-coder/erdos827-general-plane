"""Four unit parameters for a six-cycle with an external marked vertex. Two forced decompositions."""
from flint import fmpz_mpoly_ctx
from itertools import combinations as C
from time import perf_counter
from functools import cache
import sys
K=fmpz_mpoly_ctx.get(('a','b','r','g','c','f'))
a,b,r,g,c,f=K.gens();one=K.constant(1);zero=K.constant(0)
U=1+r+g; V=r+g+r*g
A=U-a;B=U-b;D=a*V-r*g;E=b*V-r*g
L=a*b*c*f*r*g
P=(one,a,1+a-b,a-b+c,a+c+f-r-g,f,1-b+r)
def bar(z):
    return K.from_dict({tuple(1-j for j in ex):u for ex,u in z.terms()})
Q=tuple(bar(z)for z in P)
WINDOWS=((0,1,3,4,6),(1,2,4,5,6))
def records(w):
    return [(t,u)for t,u in C(C(w,3),2) if {1,4,6}<=set(t+u)]
def names(e):return '='.join(''.join(map(str,T))for T in e)
def sq(i,j):return (P[i]-P[j])*(Q[i]-Q[j])
def area(i,j,k):return (P[i]-P[k])*(Q[j]-Q[k])-(Q[i]-Q[k])*(P[j]-P[k])
def cc(i,j,k,l):return sq(i,l)*area(j,k,l)-sq(j,l)*area(i,k,l)+sq(k,l)*area(i,j,l)
def d(T):
    i,j,k=T
    return sq(i,j)*sq(i,k)*sq(j,k)
def form0(t,u):
    if len(set(t)&set(u))==1:return d(t)*area(*u)**2-d(u)*area(*t)**2
    x,y=set(t)^set(u);i,j=set(t)&set(u)
    def pr(i,j):return (P[i]-P[x])*(P[i]-P[y])*(Q[j]-Q[x])*(Q[j]-Q[y])
    return pr(i,j)-pr(j,i)
def prim(H):
    assert H
    return H//H.term_content()
def split(H,k):
    out=[{}for j in range(H.degrees()[k]+1)]
    for ex,v in H.terms():out[ex[k]][ex[:k]+(0,)+ex[k+1:]]=v
    return [K.from_dict(w)for w in out]
def strip(H):
    H=prim(H)
    for t in (A,B,D,E):
        while not H%t:H=H//t
    return H
def norm0(H,k):
    W=split(H,k);m=len(W)-1
    U,T,J=(A,D,a*r*g*A)if k==4 else (B,E,b*r*g*B)
    if not m:return H
    # H(root)*T^(m-1) = Z + Y*root, exact over the old field
    Y=W[-1];Z=W[-2];h=one
    for i in range(m-2,-1,-1):
        h*=T
        Z,Y=W[i]*h-J*Y,T*(Z+U*Y)
    return strip(T*Z*(Z+U*Y)+J*Y*Y)
def build(H,trace=False):
    tm=perf_counter()
    for k in (4,5):
        H=strip(H)
        if trace:print('raw',len(H),H.degrees(),round(perf_counter()-tm,3),flush=True)
        H=norm0(H,k)
    if trace:print('out',len(H),H.degrees(),round(perf_counter()-tm,3),flush=True)
    return H
def test(i):
    e=records(WINDOWS[0])[i]
    print(i,names(e),flush=True)
    H=build(form0(*e),True)
    print('factoring',flush=True)
    for F,n in H.factor()[1]:print(n,len(F),F.degrees()[:4],str(F)[:70],flush=True)
if __name__=='__main__':
    for i in map(int,sys.argv[1:]):test(i)

