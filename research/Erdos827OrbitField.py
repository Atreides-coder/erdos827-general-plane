"""Exact extensions, fixed embeddings and necessary scalar tests for cross-window compatibility."""
from flint import fq_default_ctx,fq_default_poly_ctx,nmod_mat,nmod_poly,fmpz
from functools import cache
from itertools import combinations as C,product
from collections import Counter,defaultdict
from math import gcd
from Erdos827FourMotion import p,k
import Erdos827FourMotion as fm
assert __debug__ and fmpz(p).is_prime()
def ints(f):return tuple(map(int,f))
@cache
def K(d):
    H=fq_default_ctx(p,d,'u')
    assert H.degree()==d
    return H
@cache
def pol(d):return fq_default_poly_ctx(K(d))
def key(q):return ints(q.to_list())
@cache
def root(h):
    d=len(h)-1;H=K(d)
    if d==1:return H(-h[0])
    f=pol(d)(list(h))
    rr=f.roots()
    assert len(rr)==d
    return min((a for a,e in rr),key=key)
def evalst(q,F,x):
    r=[]
    for (i,j),coeff in F.to_dict().items():
        if len(r)<=j:r.extend([0]*(1+j-len(r)))
        r[j]+=int(coeff)*x**i
    return q(r)
def roots(h,F):
    d=len(h)-1
    a=root(h)
    q=pol(d)
    g=q.zero()
    for f in F:
        g=g.gcd(evalst(q,f,a))
        if not g.degree():return []
    assert not g.is_zero()
    B=g.roots()
    assert sum(n for x,n in B)==g.degree(),(h,g)
    return [(a+k*t,t)for t,n in sorted(B,key=lambda z:key(z[0]))]
def rr(a,b,c):
    E=fm.area(a,b,c)
    return (fm.sq(a,b)*fm.sq(a,c)*fm.sq(b,c))/(E*E)
def vec(a):return tuple(x.to_list() for x in a)
def matrix(L):
    a=[list(map(int,x))for x in L]
    assert a
    return nmod_mat(a,p)
def power(x,g):
    return [x**i for i in range(g)]
@cache
def Fro(g):
    a=K(g).gen()
    return [matrix(vec(power(a.frobenius(n),g)))for n in range(g)]
@cache
def project(d,g,num=0):
    assert d%g==0
    H=K(d);x=H.gen()
    if d==g:alpha=x
    elif g==1:alpha=H.zero()
    else:
        f=pol(d)(list(ints(K(g).modulus())))
        L=f.roots()
        assert len(L)==g
        alpha=min((a for a,e in L),key=key)
    def tr(y):
        return sum(y.frobenius(i)for i in range(0,d,g))
    beta=1+(23+num*103)*x+(313+num*1719)*x**2+(1729+num*689)*x**3
    if tr(beta).is_zero():beta=H.one()
    den=tr(beta).inverse()
    T=matrix(vec([tr(beta*y)*den for y in power(x,d)]))
    a0=matrix(vec(power(alpha,g)))
    for loc in C(range(d),g):
        b=matrix([row[j] for j in loc]for row in a0.tolist())
        if b.det():break
    assert b.det()
    V=matrix([row[j]for j in loc]for row in T.tolist())*b.inv()
    assert V*a0==T and a0*V==matrix(powerrows(g))
    # Verify module linearity on the basis.
    if g>1:
        R=matrix(vec([y*alpha for y in power(x,d)]))
        W=matrix(vec([y*K(g).gen() for y in power(K(g).gen(),g)]))
        assert R*V==V*W
    return V
def powerrows(g):return [[int(i==j) for j in range(g)]for i in range(g)]
@cache
def bilinear(g,num=0):
    a=K(g).gen()
    v=power(a,g)
    c=1+(1951+17*num)*a+(8191+113*num)*a**2
    if not c.trace():c=K(g).one()
    return matrix([[int((c*x*y).trace())for x in v]for y in v])
def crossdata(A,Y):
    """Entries needed on either side. Fields labelled via degree d."""
    L=range(len(A))
    base=list(C(L,2))
    one=Y[0]**0
    gd={}
    vec0=[one]
    for a in A:
        u,v=fm.sub(Y,a)
        vec0.extend([u*u,v*v,u*v,u**2*v,u*v**2,u**2*v**2])
    for i,j in base:
        u,v=fm.sub(Y,A[i])
        x,y=fm.sub(Y,A[j])
        h=fm.area(Y,A[i],A[j])
        if not (h*u*v*x*y).is_zero():gd[i,j]=r=rr(Y,A[i],A[j])
        else:r=one*0
        vec0.extend([u*x,v*y,r])
        for a in A:
            s,t=fm.sub(Y,a)
            vec0.extend([r*s*s,r*t*t,r*s*t])
    mask=0
    U=[]
    for n,t in enumerate(C(L,3)):
        r0=rr(*(A[i]for i in t))
        U.append(int(r0))
        if all(b in gd for b in C(t,2))and len({key(gd[b]) for b in C(t,2)}|{key(r0)})==4:mask|=1<<n
    return mask,matrix(vec(vec0)),U
def basisdata(A,Y,d):
    H=K(d)
    B=[tuple(H(int(c))for c in a)for a in A]
    return crossdata(B,Y)
if __name__=='__main__':
    for d in range(1,13):
        for g in range(1,d+1):
            if not d%g: project(d,g);assert bilinear(g).det();Fro(g)
    print('field projections OK')
