"""Two matched passive radii, remaining window. Run with Python 3 and python-flint.
The variables (i,j,p,q) are four directions, independent as formal variables.
The previous script calls its first two variables (x,y) instead.
"""
from Erdos827JointCross import x,y,p,q,combinations,Random,nmod_poly,P,make,inv,o,l,rad
assert __debug__
import sys
i,j=x,y
x=i*(1-j);y=1-j;s0=i-j
def ks(t):
 return (t*t-j)*(t*t+i),-(t*t-i)*(t*t+j),t*(t*t-i*j)
def params(eps):
 A,B,C=ks(p);E,F,G=ks(q)
 F*=eps
 K=C*F-B*G;J=A*G-C*E;D=A*F-B*E
 g=K.gcd(J).gcd(D)
 return g,K//g,J//g,D//g

eps=int(sys.argv[1]);assert eps in (1,-1);g,K,J,D=params(eps)
def desc(a):return (a.total_degree(),len(a))
def end(t,J):
 h=J-K
 a=D*t+h
 A=t*(D+h*t)
 b=D*t+J*(1+t*t)+K*(t*t-1)
 B=D*t+J*(1+t*t)-K*(t*t-1)
 c=K*t*(D*t+J*(1+t*t))
 S=D*b*b-4*a*c
 m=K*s0*(t*t-1)+h*(y*t*t-x)-D*(x-y)*t
 return a,A,b,B,S,m,D*s0*(t*t-1)
a,A,b,B,S,m,w=end(p,J)
u,U,v,V,T,n,z=end(q,eps*J)
from functools import reduce
un=[K,J,g,D,s0,i,j,i-1,j-1,i-p*p,j-p*p,i-q*q,j-q*q,p,q,p*p-1,q*q-1,m,n,a,A,u,U,S,T]
def debug(*args):pass
zero=0*x;one=1+zero
class E:
 def __init__(self,L,d=one):
    if not isinstance(L,(tuple,list)):L=[L]
    self.L=[zero+l for l in L]+[zero]*(4-len(L))
    self.d=d+zero
    assert self.d
    h=reduce(lambda a,b:a.gcd(b) if not a.is_one() else a,self.L,self.d)
    if not h.is_one():self.L=[l//h for l in self.L];self.d=self.d//h
 def __add__(s,t):
    if not isinstance(t,E):t=E(t)
    h=s.d.gcd(t.d)
    return E([a*(t.d//h)+b*(s.d//h) for a,b in zip(s.L,t.L)],(s.d//h)*t.d)
 __radd__=__add__
 def __neg__(s):return E([-a for a in s.L],s.d)
 def __sub__(s,t):return s+(-t)
 def __rsub__(s,t):return (-s)+t
 def __mul__(s,t):
    if not isinstance(t,E):t=E(t)
    k=max([(i&j).bit_count() for i,a0 in enumerate(s.L) for j,b0 in enumerate(t.L) if a0 and b0]+[0])
    out=[zero]*4
    for i,a0 in enumerate(s.L):
     if a0:
      for j,b0 in enumerate(t.L):
       if b0:
        l=i&j
        out[i^j]=out[i^j]+(a0*b0)*D**(k-l.bit_count())*(S if l&1 else 1)*(T if l&2 else 1)
    return E(out,s.d*t.d*D**k)
 __rmul__=__mul__
 def flip(s,i):
    return E([(-a if (i&j).bit_count()%2 else a)for j,a in enumerate(s.L)],s.d)
 def ds(s):return [desc(r)for r in s.L+[s.d]]
 def prim(s):
    if sum(bool(l) for l in s.L)==1:return s
    h=reduce(lambda a,b:a.gcd(b),s.L)
    if len(h)>10000:return s
    test=strip(h)
    h=h//test
    return E([l//h for l in s.L])
def strip(pol):
 assert pol
 for r in un:
  while not (v0:=pol.gcd(r)).is_constant():pol=pol//v0
 return pol
def norm(s):
 debug('initial',s.ds())
 l,h,r,t=s.prim().L
 if (r or t) and not (h or t):return strip(D*l*l-T*r*r)
 if r or t:
    l,h=D*l*l+h*h*S-r*r*T,2*(D*l*h-T*r*t)
    if t:l,h=l*D-S*T*t*t,h*D
    debug('first norm',desc(l),desc(h))
    if h:l,h=E([l,h]).prim().L[:2]
    debug('reduced',desc(l),desc(h))
 if h:l=D*l*l-S*h*h
 debug('norm',desc(l))
 return strip(l)
def collision(num):
 x=E(i*(1-j),s0);y=E(1-j,s0)
 c=E([b,1],2*a)-x;C=E([B,-1],2*A)-y;e=E([v,0,1],2*u)-x;F=E([V,0,-1],2*U)-y
 d=c.flip(1);H=C.flip(1)
 r=E(m,w);s=E(n,z)
 r1=r*p;r2=r*E(1,p);s1=s*q;s2=s*E(1,q)
 if num=='AE':
    h1=c+d-r1;h2=C+H-r2
    return (e-h1)*(F-h2)-r*r
 if num=='AC':return (s2+r2)*e+(s1+r1)*F-e*C-c*F
 gc=(c-r1)*E(w*p,m)
 ge=(e-s1)*E(z*q,n)
 if num=='CE':return gc*E(-A,a)*(F-H)-ge*(e-d)
 if num=='AG':
    k=E(K,D)
    f=(r2-s2)*c+(r1-s1)*C
    fp=k*((c+x)*E(q-p,p*q)+(C+y)*(p-q))
    L=(k*q-s1-x)*(k*E(1,q)-s2-y)
    return (s*s-r*r)*fp*fp+(L-k*k-s*s+2*r*r)*f*fp+(k*k-r*r)*f*f
 if num=='CC':
    Y=(c-e)*(C-F)
    z0=Y
    w0=2-gc*(F-s2)*E(z,q*n)-ge*(C-r2)*E(w,p*m)
    return z0*w0.flip(3)-z0.flip(3)*w0
def exclusions():
    # M not an endpoint, distinct passive radii at x and L, active values across the same edge distinct
    t1=K*q*(D*q+eps*J*(1+q*q))
    yield D*u*x*x-D*v*x*s0+t1*s0*s0
    yield K*K-J*J
    for r0 in [0,1]:
        X=x-s0*r0;Y=y-s0*r0
        def obs(h,j,r,w):
            return j*r*h, X*Y*h*D*w+s0*(D*r-w*j)*(X+Y*h*h)
        n0,d0=obs(p,K if not r0 else J,m,w)
        n1,d1=obs(q,K if not r0 else eps*J,n,z)
        yield n0*d1-n1*d0
def extra_remove(f):
    for r0,pol in enumerate(exclusions()):
        assert pol
        if not pol%f:return r0
    return None

def split(F,eps):
    g,K,J,D=params(eps)
    rng=Random(3815)
    for t in range(45):
        y0,p0,q0=[rng.randrange(2,P-1) for _ in range(3)]
        fs=F.subs({'y':y0,'p':p0,'q':q0})
        coeff=[0]*(F.degrees()[0]+1)
        for m,c in fs.terms():coeff[m[0]]=int(c%P)
        for x0,_ in sorted(nmod_poly(coeff,P).roots(), key=lambda w:int(w[0])):
            sample=int(x0),y0,p0,q0
            val=lambda a:int(a(*sample)%P)
            assert val(F)==0
            if not val(g)*val(D) or int(x0)==y0:continue
            k=val(K)*inv(val(D))%P
            j=val(J)*inv(val(D))%P
            if not k*j:continue
            try:
                c,d=make(p0,k,j)
                e,f=make(q0,k,eps*j)
                M=(int(x0)*(1-y0)*inv(int(x0)-y0)%P,(1-y0)*inv(int(x0)-y0)%P)
                points=[o,l,M,c,d,e,f]
                squares=[rad(*t) for t in combinations(points,3)]
                if min(squares)==0:continue
                for a,b in combinations(points[:3],2):
                    assert rad(a,b,c)==rad(a,b,d) and rad(a,b,e)==rad(a,b,f)
            except (AssertionError,ValueError):
                continue
            assert rad(o,c,d)==rad(o,e,f)==k*k%P
            assert rad(l,c,d)==rad(l,e,f)==j*j%P
            counts=[len({rad(*t) for t in combinations(window,3)})
                    for window in [[M,c,d,e,f]]+[[o,l,M,u,v] for u in [c,d] for v in [e,f]]]
            return sample,counts
    raise RuntimeError('No split point')
def main(tag):
 pol=norm(collision(tag))
 fac=pol.factor()[1]
 assert fac
 for f,i in sorted(fac,key=lambda t: (t[0].total_degree(),len(t[0]),t[0].leading_coefficient())):
    key=(eps,tag,f.total_degree(),len(f),i)
    drop=extra_remove(f) if f.total_degree()<40 else None
    if drop is not None:
        print(*key,'forbidden',('M_endpoint','K^2=J^2','same_xM','same_LM')[drop],flush=True)
        continue
    sample,counts=split(f,eps)
    assert counts[1:]==[10]*4
    print(*key,'test',sample,counts,flush=True)
if __name__=='__main__':
    for name in sys.argv[2:] or ['AE','AC','CC','CE','AG']:
        main(name)
