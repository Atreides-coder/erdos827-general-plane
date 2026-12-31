"""Rational identities over Z and all square-root signs at two split samples.
Run with Python 3 and python-flint. No numerical approximations."""
from itertools import product,combinations
from flint import fmpz,fmpz_mpoly_ctx
assert __debug__

def exact():
    R=fmpz_mpoly_ctx.get(('p','q','r','u','v','K','J'))
    p,q,r,u,v,K,J=R.gens()
    a=p+J-K
    b=p+J*(p*p+1)+K*(p*p-1)
    c=K*p*(p+J*(p*p+1))
    a1=1+p*(J-K)
    b1=p+J*(p*p+1)-K*(p*p-1)
    c1=K*(p+J*(p*p+1))
    S=(u-v)*p*p
    T=u*(u-1)-v*(v-1)*p**4
    G=u*(u-1)*p-v*(v-1)*p**3
    # (u²-u sum z) prod w - (v²-v sum w)prod z
    assert (u*u*a-u*b)*c1-(v*v*p*a1-v*b1)*c*p == -c1*((S+T)*K+(S-T)*J-G)
    assert (r-p*p)**2*(r-q**4)-(r-q*q)**2*(r-p**4)==-r*(p-q)*(p+q)*(2*p*p*q*q-(p*p+q*q)*(r+1)+2*r)
    R0=2*p*p*q*q-p*p-q*q
    S0=p*p+q*q-2
    assert R0-S0*p*p==-(p-q)*(p+q)*(p*p-1)
    assert R0-S0*q*q==(p-q)*(p+q)*(q*q-1)
    assert R0-S0*p**4==-(p*p-1)**2*(p*p+q*q)
    print('exact identities passed')
P=1000003
assert fmpz(P).is_prime() and P%4==3

def inv(v):
    return pow(v,-1,P)
def sq(v):
    z=pow(v,(P+1)//4,P)
    assert z and (z*z-v)%P==0
    return z
def make(p,K,J):
    a=p+J-K
    b=p+J*(p*p+1)+K*(p*p-1)
    c=K*p*(p+J*(p*p+1))
    d=sq(b*b-4*a*c)
    def loc(t):
        z=(b+t*d)*inv(2*a)%P
        w=(K*inv(p)*z)*inv(z-K*p)%P
        assert (z*w-z*K*inv(p)-w*K*p)%P==0
        assert ((z-1)*(w-1)-(z-1)*J*inv(p)-(w-1)*J*p)%P==0
        return (z,w)
    return [loc(1),loc(-1)]
def rad(x,y,z):
    X,Y,Z=[(a[0]-b[0])*(a[1]-b[1])%P for a,b in [(x,y),(y,z),(z,x)]]
    h=(x[0]-z[0])*(y[1]-z[1])-(x[1]-z[1])*(y[0]-z[0])
    return -X*Y*Z*inv(h*h)%P
o=(0,0)
l=(1,1)
def run(t,p,h,K):
    if t==1:
        y=(h-p*p)*inv(h*h-p*p)%P
        M=[(h*y%P,y)]
        q=-p
    else:
        q=h
        d=inv((p*p-1)*(q*q-1)*(p*p+q*q))
        A=p*q*(2*p*p*q*q-p*p-q*q)*d%P
        B=p*q*(p*p+q*q-2)*d%P
        D=sq(4*A*B+1)
        M=[((1+2*A+j*D)*inv(2)%P,(1-2*B-j*D)*inv(2)%P) for j in [1,-1]]
    for i,(x,y) in enumerate(M):
        def row(r):
            H=(x*(x-1)*inv(r*r)-y*(y-1)*r*r)*inv(x-y)%P
            G=(x*(x-1)*inv(r)-y*(y-1)*r)*inv(x-y)%P
            return 1+H,1-H,G
        a,b,r=row(p)
        a1,b1,r1=row(q)
        assert (a*b1*t-a1*b)%P==0
        J=(r-a*K)*inv(b)%P
        assert (a1*K+b1*t*J-r1)%P==0
        c,d=make(p,K,J)
        e,f=make(q,K,t*J)
        m=x,y
        scores=[]
        for z in [o,l,m]:
            scores.append((rad(z,c,d),rad(z,e,f)))
        assert scores[:2]==[(K*K%P,)*2,(J*J%P,)*2]
        for a,b in [(o,l),(l,m),(o,m)]:
            assert rad(a,b,c)==rad(a,b,d)
            assert rad(a,b,e)==rad(a,b,f)
        counts=[]
        for r in [[o,l,m,z,w]for z,w in product((c,d),(e,f))]+[[m,c,d,e,f]]:
            vals=[rad(*T)for T in combinations(r,3)]
            assert min(vals)>0
            counts.append(len(set(vals)))
        assert counts==[10]*5
        print('epsilon,p,q,K,J,M',t,p,q,K,J,m,'U,W',counts,'passive pairs',scores)
if __name__=="__main__": exact()
if __name__=="__main__": run(1,2,3,4)
if __name__=="__main__": run(-1,2,3,3)
