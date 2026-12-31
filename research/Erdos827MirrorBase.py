"""Tests on the five mirror circles of either exceptional old chart."""
from Erdos827RayCenters import *
from Erdos827PoleMasks import brows, at
def norm(p0):
    a,b=p0
    assert b
    if not a:return O-1,O
    k=a.gcd(b)
    return a//k,b//k
class Rat:
    __slots__=('n','d')
    def __init__(self,x,y=None):
        if y is not None:self.n,self.d=norm((x,y))
        elif isinstance(x,Rat):self.n,self.d=x.n,x.d
        else:self.n,self.d=O*x,O
    def __neg__(self):return Rat(-self.n,self.d)
    def __add__(a,b):
        b=Rat(b)
        return Rat(a.n*b.d+a.d*b.n,a.d*b.d)
    def __sub__(a,b):return a+(-b)
    def __rsub__(a,b):return Rat(b)-a
    def __mul__(a,b):
        b=Rat(b)
        return Rat(a.n*b.n,a.d*b.d)
    def __truediv__(a,b):
        b=Rat(b)
        return Rat(a.n*b.d,a.d*b.n)
    def __rtruediv__(a,b):return Rat(b)/a
    __rmul__=__mul__
    __radd__=__add__
    def __pow__(a,n):return Rat(a.n**n,a.d**n)if n>=0 else Rat(a.d**(-n),a.n**(-n))
@cache
def pts(n):return tuple((Rat(z,d),Rat(w,d)) for z,w,d in coords(n))
def mirrorlabels(n):
    E=table(n)
    return [(i,j,next(k for k in a if k not in ch))for ch,r in tracks(n)[1] for i,j in [ch] for a in at(brows(n,(ch,r)))]
def dist(P,Q):return (P[0]-Q[0])*(P[1]-Q[1])
def hh(P,Q):return (P[0]-Q[0])/(P[1]-Q[1])
def rr(P,Q,S):
    a=hh(P,S)/hh(Q,S)
    return -dist(P,Q)*a/(a-1)**2
def mirror(A,B,C):
    z,w=A
    b,v=B[0]-z,B[1]-w
    c,k=C[0]-z,C[1]-w
    d=v*c-k*b
    Z=b*c*(v-k)/d
    W=k*v*(c-b)/d
    return (z+b-Z,w+v-W),Z*W
@cache
def circ(n,m0):
    i,j,k=m0;Q=pts(n)
    return mirror(Q[i],Q[j],Q[k])
def iso(C0,P,d=0):
    B,r=C0
    return (P[0],B[1]+r/(P[0]-B[0])) if not d else (B[0]+r/(P[1]-B[1]),P[1])
@cache
def zi(n,m0,k,d=0):
    assert k not in m0[:2]
    return iso(circ(n,m0),pts(n)[k],d)
def cases(n):
    Q=pts(n)
    for e,f in C(edges,2):
        yield ('length',e,f),dist(*(Q[i]for i in e))-dist(*(Q[i]for i in f))
    for m0 in mirrorlabels(n):
        B,r=circ(n,m0)
        out=V-set(m0[:2])
        for i,j in C(sorted(out),2):
            yield ('fiber',m0,i,j),2*r-(Q[i][0]-B[0])*(Q[j][1]-B[1])-(Q[j][0]-B[0])*(Q[i][1]-B[1])
        for k in sorted(out):
            for i,j in C(sorted(V-{k}),2):
                if (i,j)==m0[:2]:continue
                P,U=Q[i],Q[j]
                # equal values of a_ij on two different isotropic limits: ratios equal or inverse.
                W=[hh(P,zi(n,m0,k,d))/hh(U,zi(n,m0,k,d))for d in (0,1)]
                yield ('z1',m0,i,j,k),W[0]-W[1]
                yield ('z2',m0,i,j,k),W[0]*W[1]-1
def mkpool(n,F,extra=()):
    f,units,*_=abc(n)
    dones={str(g)for g,a in factors(n,'eb')}|set(extra)
    use={};forced=[]
    for r,y in F(n):
        a=str(r)
        if isinstance(y,Rat):y=y.n
        if not y or not y%f:forced.append(a);continue
        for g,l in y.factor()[1]:
            if str(g)in units or str(g)in dones or not any(g.degrees()[2:]):continue
            use.setdefault(str(g),(g,[]))[1].append(a)
    return forced,sorted(use.values(),key=lambda p0:str(p0[0]))
@cache
def poolMir(n):return mkpool(n,cases)
def driver(fn):
    yr.pool=fn;rp.pool=fn
    N=list(map(int,[a for a in sys.argv[1:]if not a.startswith('--')]))or [13,32]
    if '--check'in sys.argv:
        for n in N:
            a,b=fn(n)
            print(n,len(b),'forced',a,flush=True)
    else:rp.replay(N,minus=True,dynamic=True)
if __name__=='__main__':driver(poolMir)
