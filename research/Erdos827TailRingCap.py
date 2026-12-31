"""An exact old-face certificate and an upper bound of one extension to six anchors.
Reproduces with Python + python-flint. All calculations are over Z, Q, or the indicated prime field.
"""
from Erdos827TailRingNorm import data,normpoly,cleared,coeffs
from Erdos827TailRing import cls
import Erdos827FourMotion as fm
from flint import fmpz_poly,nmod_poly
from itertools import combinations as C
from math import prod
p=fm.p
def poly(i):return nmod_poly([i%p],p)
def evalpts(aa,bb,rr):
    Q=nmod_poly([0,1],p)
    g,(x,y,z,w),(v,t)=normpoly(poly(aa),poly(bb),poly(rr),Q,True)
    h,D,S,T,V,U,J,Y,Z,W=data(poly(aa),poly(bb),poly(rr),Q)
    for q0,m in g.roots():
        q0=int(q0)
        if m!=1 or q0 in(0,aa*bb%p,rr)or not D(q0)*U(q0)*V(q0)*t(q0):continue
        f0=-v(q0)/t(q0)
        if not f0 or not y(q0)+w(q0)*f0:continue
        c0=-(x(q0)+z(q0)*f0)/(y(q0)+w(q0)*f0)
        if not c0:continue
        inv=lambda r:pow(r,-1,p)
        a,b,r=aa,bb,rr;u,v1=map(int,[Z(q0)/D(q0),W(q0)/(D(q0)*h(q0))])
        c,f=map(int,(c0,f0))
        P=[(1,1),(a,inv(a)),(1+a-b,1+inv(a)-inv(b)),(a-b+c,inv(a)-inv(b)+inv(c)),(u,v1),(f,inv(f)),(1-b+r,1-inv(b)+inv(r))]
        P=[(j%p,k%p)for j,k in P]
        if not fm.validate(P):continue
        R={A:fm.RR(*[P[j]for j in A])for A in C(range(7),3)}
        assert all((cls(X)==cls(Y0))==(R[X]==R[Y0])for X,Y0 in C(R,2))
        yield q0,P
def certificate(P,W,cls=cls):
    anchors=tuple(i for i in range(7)if i!=0)
    rows={};weights={};infty=None
    def at(u,j):
        return cls(tuple(k if k!=-1 else j for k in u))
    for V0 in C(anchors,4):
        B=[P[i]for i in V0]
        if not fm.good(B):continue
        F=fm.make(B)
        assert len(F)==39
        H=fm.checkrow(F)
        infty=H if infty is None else [u.gcd(v) for u,v in zip(infty,H)]
        rows[V0]=F
        weights[V0]=[[m.get(j,0)if j in V0 else int(at(x,j)==at(y,j))for j in anchors]
                     for ty,d,m,x,y in fm.labels(V0)]
    assert W in rows and infty and all(q.degree()==0 for q in infty)
    print('usable windows',len(rows),'infinity gcds',list(map(str,infty)))
    others=[V0 for V0 in rows if V0!=W]
    S=[nmod_poly([-fm.proj(P[j]),1],p)for j in anchors]
    keep=[]
    for ell,f in enumerate(rows[W]):
        H=poly(0)
        for V0 in others:
            R=poly(1)
            for g in rows[V0]:
                R*=fm.aspoly(f.resultant(g,1))
                if not R:break
            if not R:continue
            for l,wt in enumerate(weights[W][ell]):
                if wt:
                    R,u=divmod(R,S[l]**(wt*sum(m[l]for m in weights[V0])))
                    assert not u
            H=H.gcd(R)
            if not H.degree():break
        assert H
        if H.degree():
            keep.append((ell,H))
    print('raw projection',[(j,str(H))for j,H in keep])
    return keep
def irred(q):
    # Rabin irreducibility criterion at degree 14 modulo 31
    h=nmod_poly([int(x)for x in q.coeffs()],31)
    assert h.degree()==14
    t=nmod_poly([0,1],31)
    f=t
    for i in range(1,15):
        f=(f**31)%h
        if i in (2,7):assert (f-t).gcd(h).degree()==0
    assert f==t
def main():
    assert p==1000003
    H=cleared()
    h=coeffs(H)
    g=h[0]
    for t in h[1:]:g=g.gcd(t)
    assert g.is_one()and len(h)==15
    q=fmpz_poly([v(7,11,19,0)for v in h])
    irred(q)
    print('old rank test gcd',g,'q-degree',q.degree(),'irreducible mod 31')
    x0=962930
    assert not q(x0)%p and q.derivative()(x0)%p and q[14]%p
    P=dict(evalpts(7,11,19))[x0]
    print('residue',P)
    res=certificate(P,(2,3,4,6))
    assert len(res)==1 and res[0][0]==18 and res[0][1]==nmod_poly([1728,1],p)
    print('capacity 1, already attained by the omitted point 0')
if __name__=='__main__':main()

