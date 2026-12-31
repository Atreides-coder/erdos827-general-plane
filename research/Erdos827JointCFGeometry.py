"""Six-anchor table for a repeated pair of wings with three common singletons.
Run with epsilon=+1 and -1. Needs python-flint, and Erdos827SingularCenters.py.
"""
from flint import fmpz_mpoly_ctx
import sys
from functools import reduce
ctx=fmpz_mpoly_ctx.get(('k','j','p','q'))
k,j,p,q=ctx.gens()
eps=int(sys.argv[1])
assert __debug__ and eps in (1,-1)
zero=k*0;one=zero+1
def data(t,J):
    a=t+J-k
    V=t*(1+t*(J-k))
    b=t+J*(1+t*t)+k*(t*t-1)
    B=b-2*k*(t*t-1)
    f=k*t*(t+J*(1+t*t))
    r=b*b-4*a*f
    return a,V,b,B,r,f
a,V,b,B,r,f=data(p,j)
a1,V1,b1,B1,s,f1=data(q,j*eps)
def cr(t,J):
    return t*t*(k+J),k-J-t,t**3*(1-t*(k-J))
A,B0,C=cr(p,j)
D,E0,F=cr(q,j*eps)
d=B0*F-C*E0
m=C*D-A*F
n=A*E0-B0*D
t=d*d+4*m*n
units=[k,j,p,q,p*p-1,q*q-1,p-q,p-eps*q,a,V,a1,V1,r,s,d,m,n,k*k-j*j,f,f1]
def strip(pol):
    assert pol
    for u in units:
        while not (h:=pol.gcd(u)).is_constant():pol=pol//h
    return pol
def algcd(terms):
    return reduce(lambda a,b:a.gcd(b) if not a.is_one() else a,terms)
R=[one,r,s,r*s,t,t*r,t*s,t*r*s]
def info(X):return X.total_degree(),len(X)
class Q:
    def __init__(self,L,den=one):
        if not isinstance(L,list):L=[L]
        self.x=[zero+l for l in L]+[zero]*(8-len(L));self.den=one*den
        h=algcd([self.den]+self.x)
        if not h.is_one():self.den=self.den//h;self.x=[l//h for l in self.x]
    def __add__(a,b):
        if not isinstance(b,Q):b=Q(b)
        h=a.den.gcd(b.den)
        f=a.den//h;g=b.den//h
        return Q([x*g+y*f for x,y in zip(a.x,b.x)],f*b.den)
    __radd__=__add__
    def __neg__(a):return Q([-v for v in a.x],a.den)
    def __sub__(a,b):return a+(-b)
    def __rsub__(a,b):return (-a)+b
    def __mul__(a,b):
        if not isinstance(b,Q):b=Q(b)
        L=[zero]*8
        for i,x in enumerate(a.x):
            if x:
                for j,y in enumerate(b.x):
                    if y:L[i^j]=L[i^j]+x*y*R[i&j]
        return Q(L,a.den*b.den)
    __rmul__=__mul__
    def conj(a,h):
        return Q([(-x if (h&i).bit_count()%2 else x) for i,x in enumerate(a.x)],a.den)
    def prim(a):
        h=algcd(a.x)
        h=h//strip(h)
        return Q([x//h for x in a.x])
c=Q([b,1],2*a);Cw=Q([B,-1],2*V)
g=c.conj(1);G=Cw.conj(1)
e=Q([b1,0,1],2*a1);Ew=Q([B1,0,-1],2*V1)
h=e.conj(2);H=Ew.conj(2)
u=Q([d+2*m,0,0,0,1],2*d)
v=Q([d-2*n,0,0,0,-1],2*d)
def xcc():
    Z=(c-e)*(Cw-Ew)
    gc=(c-k*p)*Q(p,k)
    ge=(e-k*q)*Q(q,k)
    W=2-gc*(Ew-Q(k,q))*Q(1,q*k)-ge*(Cw-Q(k,p))*Q(1,p*k)
    return Z*W.conj(3)-W*Z.conj(3)
def xleq():
    gc=(c-k*p)*Q(p,k)
    ge=(e-k*q)*Q(q,k)
    return gc*(c-1)*(Ew-1)-ge*(e-1)*(Cw-1)
def norm(obj,order=(1,2,4)):
    for k0 in order:
        if not any(z and (i&k0) for i,z in enumerate(obj.x)):continue
        if not any(z and not (i&k0) for i,z in enumerate(obj.x)):
            assert k0 in (1,2)
            obj=Q([obj.x[i^k0]for i in range(8)])
            continue
        obj=obj.prim()
        obj=obj*obj.conj(k0)
    assert not any(obj.x[1:])
    pol=strip(obj.x[0])
    return pol.factor()[1]
from Erdos827SingularCenters import P,inv,sq,make,o,l,rad
from itertools import combinations
from random import Random
from flint import nmod_poly
def sample(F,eps,right=False):
    rng=Random(174)
    for _ in range(90):
        t0,w0,r0=[rng.randrange(2,P-1)for _ in range(3)]
        H=F.subs({'j':t0,'p':w0,'q':r0})
        co=[0]*(F.degrees()[0]+1)
        for ix,vv in H.terms():co[ix[0]]=int(vv%P)
        for K0,mul in nmod_poly(co,P).roots():
            z=int(K0),t0,w0,r0
            ev=lambda f:int(f(*z)%P)
            assert ev(F)==0
            if any(ev(f)==0 for f in units):continue
            try:
                if right:
                    root=(ev(m)+ev(n))%P
                    assert root and (root*root-ev(t))%P==0
                else:root=sq(ev(t))
                _c,_d=make(w0,int(K0),t0)
                _e,_f=make(r0,int(K0),eps*t0)
                scores=[]
                for _r in ([root] if right else [root,-root]):
                    M=(((ev(d)+2*ev(m)+_r)*inv(2*ev(d)))%P,((ev(d)-2*ev(n)-_r)*inv(2*ev(d)))%P)
                    pts=[o,l,M,_c,_d,_e,_f]
                    assert min(rad(*t1) for t1 in combinations(pts,3))
                    for P1,P2 in combinations(pts[:3],2):
                        assert rad(P1,P2,_c)==rad(P1,P2,_d) and rad(P1,P2,_e)==rad(P1,P2,_f)
                    counts=[len({rad(*t1)for t1 in combinations(w,3)})for w in [pts[2:]]+[pts[:3]+[y,z1]for y in pts[3:5]for z1 in pts[5:]]]
                    scores.append(counts)
            except (ValueError,AssertionError):
                continue
            return z,scores
    raise ValueError('No sample found')
def classes():
    return [('axes',Q(B0*F+C*E0)),('CC',xcc()),('XL',xleq())]
def markdiff(index):
    def active(K0,J0,p0):
        rM=K0+((J0-K0)*(v*p0*p0-u)-(u-v)*p0)*Q(1,p0*p0-1)
        a0=K0 if not index else J0
        X=u-index;Y=v-index
        return rM*a0*p0, X*Y*p0+(rM-a0)*(X+Y*p0*p0)
    p1,q1=active(k,j,p)
    p2,q2=active(k,eps*j,q)
    return p1*q2-p2*q1
def six():
    Y=(c-e)*(Cw-Ew)
    gc=(c-k*p)*Q(p,k);ge=(e-k*q)*Q(q,k)
    W=2-gc*(Ew-Q(k,q))*Q(1,q*k)-ge*(Cw-Q(k,p))*Q(1,p*k)
    gl=(c-1-j*p)*Q(p,j);hm=(e-1-eps*j*q)*Q(q,eps*j)
    W2=2-gl*(Ew-1-Q(eps*j,q))*Q(1,q*eps*j)-hm*(Cw-1-Q(j,p))*Q(1,p*j)
    rxl=Q(k*j*p,p+(j-k)*(1+p*p))
    rxlm=Q(-m*n,d*d)
    alpha=Q(-V,a)
    L=h-g-alpha*(H-G)
    other=(h-c)*(h-g)*(H-Cw)*(H-G)
    alpha1=Q(-V1,a1)
    L1=g-h-alpha1*(G-H)
    other1=(g-e)*(g-h)*(G-Ew)*(G-H)
    return [('TI',rxlm*L*L+alpha*other),('XLH',Y-rxl*W),('IH',Y-rxlm*W),('AA',rxl*L*L+alpha*other),('AB',rxl*L1*L1+alpha1*other1),
      ('MF',Y*L*L+W*alpha*other),('MX1',Y*W2.conj(2)-W*Y.conj(2)),('MX2',Y*W2.conj(3)-W*Y.conj(3))]


def quad(a,b,sw):
    arr=[b*b.conj(sw),-a*b.conj(sw)-b*a.conj(sw),a*a.conj(sw)]
    for z in arr:assert not any(z.x[1:])
    den=reduce(lambda x,y:x*(y//x.gcd(y)),(z.den for z in arr))
    co=[z.x[0]*(den//z.den) for z in arr]
    h=algcd(co)
    assert not ((d+m-n)**2 % strip(h))
    return [t0//h for t0 in co]
def qqcls():
    rM=k*(p*p-1)-a*u+V*v
    bot=-a*u+V*p*p*v-p*p*(k+j)*(u-v)
    top=rM*k*p*u*v
    alpha=Q(-V,a)
    L=h-g-alpha*(H-G)
    other=(h-c)*(h-g)*(H-Cw)*(H-G)
    alpha1=Q(-V1,a1)
    L1=g-h-alpha1*(G-H)
    other1=(g-e)*(g-h)*(G-Ew)*(G-H)
    return [quad(top,bot,4),quad(-alpha*other,L*L,2),quad(-alpha1*other1,L1*L1,1)]
def qrest(arr,bb):
    x0,x1,x2=arr
    y0,y1,y2=bb
    return (x0*y2-x2*y0)**2-(x0*y1-x1*y0)*(x1*y2-x2*y1)



def residual():
    for f0,num in strip(d+m-n).factor()[1]:
        tup,rows=sample(f0,eps,True)
        assert rows[0][0]==10
        print('right',*info(f0),num,tup,rows)
    aa,*bb=qqcls()
    for index,cc in enumerate(bb):
        pol=strip(qrest(aa,cc))
        for f0,num in pol.factor()[1]:
            tup,rows=sample(f0,eps)
            assert [row[0]for row in rows]==[10,10]
            print(('CD','EF')[index],*info(f0),num,tup,rows)

def excluded(h):
    extra=[k*(p*p+1)-p,k*(q*q+1)-q,
           p*(q+(eps*j-k)*(1+q*q))-eps*q*(p+(j-k)*(1+p*p))]
    return next((idx for idx,z in enumerate(extra) if not (z%h)),None)

def mark_sample(tup):
    ev=lambda poly:int(poly(*tup)%P)
    z=markdiff(0)
    assert ev(z.den)!=0
    eta=sq(ev(t))
    return [(ev(z.x[0])+rr*ev(z.x[4]))%P for rr in (eta,-eta)]

def run():
    mark=markdiff(0)
    assert not any(mark.x[i] for i in (1,2,3,5,6,7))
    prod=mark.x[0]**2-t*mark.x[4]**2
    print('sign',eps)
    for tag,ob in classes()+six():
        for h,count in sorted(norm(ob),key=lambda item:info(item[0])):
            key=(tag,*info(h),count)
            idx=excluded(h)
            if idx is not None:
                print(*key,'forbidden',idx)
                continue
            tup,rows=sample(h,eps)
            if tag=='CC':
                assert not (prod%h)
                z=mark_sample(tup)
                assert z.count(0)==1 and rows[z.index(0)][0]<10
                assert rows[1-z.index(0)][0]==10
                print(*key,tup,rows,'opposite active difference numerator',z)
            else:
                assert [row[0]for row in rows]==[10,10]
                print(*key,tup,rows)
if __name__=='__main__':
    run()
    residual()
