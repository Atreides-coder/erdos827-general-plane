"""Five anchors on one antipodal rectangular hyperbola inside a six-cycle with a seventh marked point."""
from flint import fmpz_mpoly_ctx
from time import perf_counter
import sys
K=fmpz_mpoly_ctx.get(('a','b','r','q','d','v'))
a,b,r,q,d,v=K.gens()
def polys():
    V=a*b*r;W=q*q-V
    L=V-b*r+a*r-a*b-q*(1-a+b-r)
    S=(a-b)*W-q*L
    T=(b-a)*W-a*b*L
    C=1-b+r;D=b*r-r+b
    A=T*W*d*d-S*T*d+S*a*b*W
    B=W*v*v-q*L*v+q*W
    G=b*r*((d+v-C)*(d+v)-d*v)-D*d*v*(d+v-C)
    return W,L,S,T,A,B,G
def norm():
    W,L,S,T,A,B,G=polys()
    a0=S*a*b*W;a1=-S*T;a2=T*W
    C=1-b+r;D=b*r-r+b
    g0=(v-C)*v*b*r;g1=(v-C)*(b*r-D*v);g2=b*r-D*v
    assert G==g0+d*g1+d*d*g2
    z=(a2*g0-a0*g2)**2-(a2*g1-a1*g2)*(a1*g0-a0*g1)
    # Coefficients in the remaining variable, degree four.
    g2,g1,g0=W,-q*L,q*W
    X,Y=K.constant(0),K.constant(0)
    def coeff(i):
        return K.from_dict({ex[:5]+(0,):m for ex,m in z.terms()if ex[5]==i})
    assert z.degrees()[5]==4
    X=coeff(4)
    for j in (3,2,1,0):
        X,Y=g2**(4-j)*coeff(j)-g0*Y,g2*X-g1*Y
    # X+Y*v is g2^4 z mod B
    J=X**2*g2-X*Y*g1+Y**2*g0
    n,rem=divmod(J,g2**5)
    assert not rem
    return n
if __name__=='__main__':
    tm=perf_counter()
    N=norm()
    print('norm',len(N),N.degrees(),perf_counter()-tm,flush=True)
    W,L,S,T,*_=polys()
    for f in (a,b,r,q,W,L,S,T,a-1,b-1,r-1,a-b,a-r,b-r):
        m=0
        while not N%f:N=N//f;m+=1
        print(str(f)[:60],m,len(N),N.degrees(),flush=True)
    print('start factor',perf_counter()-tm,flush=True)
    for f,n in N.factor()[1]:print(len(f),f.degrees(),n,str(f)[:200],flush=True)

