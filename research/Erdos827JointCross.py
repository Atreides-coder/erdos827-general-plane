"""Saturated cross-table equations and split prime certificates."""
from itertools import combinations
from random import Random
from flint import fmpz_mpoly_ctx,nmod_poly
from Erdos827SingularCenters import P, make, inv, o, l, rad
assert __debug__
R=fmpz_mpoly_ctx.get(('x','y','p','q'))
x,y,p,q=R.gens()
def ks(t):
    a=x*(x-1);b=y*(y-1);S=(x-y)*t*t;T=a-b*t**4;C=a*t-b*t**3
    return S+T,S-T,C
def params(eps):
    A,B,C=ks(p);E,F,G=ks(q)
    F*=eps
    K=C*F-B*G;J=A*G-C*E;D=A*F-B*E
    g=K.gcd(J).gcd(D)
    return g,K//g,J//g,D//g
def reduced(a,b):
    g=a.gcd(b)
    return a//g,b//g
def vals(t,K,J,D):
    h=J-K
    s=t*t-1
    m=K*s+h*(y*t*t-x)-D*(x-y)*t
    T=reduced(K*J*t,D*(D*t+h*(t*t+1)))
    def eR(a,j):
        num=(x-a)*(y-a)
        return reduced(num*j*m*t,D*(num*t*D*s+(m-s*j)*(x-a+(y-a)*t*t)))
    return [T,eR(0,K),eR(1,J)]
def split(F,eps):
    g,K,J,D=params(eps)
    rng=Random(3815)
    for t in range(400):
        y0,p0,q0=[rng.randrange(2,P-1) for _ in range(3)]
        fs=F.subs({'y':y0,'p':p0,'q':q0})
        coeff=[0]*(F.degrees()[0]+1)
        for m,c in fs.terms():coeff[m[0]]=int(c%P)
        for x0,_ in sorted(nmod_poly(coeff,P).roots(), key=lambda w:int(w[0])):
            sample=int(x0),y0,p0,q0
            val=lambda a:int(a(*sample)%P)
            assert val(F)==0
            if not val(g)*val(D) or x0==y0:continue
            k=val(K)*inv(val(D))%P
            j=val(J)*inv(val(D))%P
            if not k*j:continue
            try:
                c,d=make(p0,k,j)
                e,f=make(q0,k,eps*j)
                M=(int(x0),y0)
                points=[o,l,M,c,d,e,f]
                squares=[rad(*t) for t in combinations(points,3)]
                if min(squares)==0:continue
                for u,v,W in [(c,d,vals(p,K,J,D)),(e,f,vals(q,K,eps*J,D))]:
                    for (h,i),(a,b) in zip(combinations(points[:3],2),W):
                        assert rad(h,i,u)==rad(h,i,v)==val(a)*inv(val(b))%P
            except (AssertionError,ValueError):
                continue
            assert rad(o,c,d)==rad(o,e,f)==k*k%P
            assert rad(l,c,d)==rad(l,e,f)==j*j%P
            counts=[len({rad(*t) for t in combinations(window,3)})
                    for window in [[M,c,d,e,f]]+[[o,l,M,u,v] for u in [c,d] for v in [e,f]]]
            return sample,counts
    raise RuntimeError('No split point')
def run():
    for eps in [1,-1]:
        g,K,J,D=params(eps)
        first=vals(p,K,J,D);second=vals(q,K,eps*J,D)
        for i,j in combinations(range(3),2):
            a,b=first[i];c,d=second[j]
            F=a*d-c*b
            exc=g*K*J*D*(x-y)*b*d
            while not (h:=F.gcd(exc)).is_constant():F=F//h
            fac=F.factor()[1]
            assert len(fac)==1 and fac[0][1]==1
            H=fac[0][0]
            sample,counts=split(H,eps)
            print(eps,i,j,H.total_degree(),len(H),sample,counts)
            assert counts[0]==10
if __name__=="__main__":run()
