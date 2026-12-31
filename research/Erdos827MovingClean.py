"""Exact pseudo-division over Q(u,v)[s]/h; all representatives are polynomials."""
from Erdos827MovingTest import *
from flint import fmpq_mpoly_ctx
K=fmpq_mpoly_ctx.get(('u','v','s','t'))
tt=K.gens()[3]
def Q(a):
    if isinstance(a,type(tt)):return a
    return K.from_dict(a.to_dict())
def N(a):
    q=a.to_dict()
    import math
    L=1
    for c in q.values():L=math.lcm(L,int(c.denominator))
    a=R.from_dict({k:int(v*L)for k,v in q.items()})
    return a//int(a.content()) if a else a
def deg(a):return int(a.degrees()[3])if a else -1
def lc(a):
    k=deg(a)
    return K.from_dict({(i,j,r,0):c for (i,j,r,w),c in a.terms()if w==k})
def pseudo(a,b,h):
    assert b
    q=K.constant(0)
    while a and deg(a)>=deg(b):
        e=lc(a)*tt**(deg(a)-deg(b))
        q=(lc(b)*q+e)%h
        a=(lc(b)*a-e*b)%h
    return q,a
def pg(a,b,h):
    a,b=a%h,b%h
    while b:a,b=b,pseudo(a,b,h)[1]
    return a
def peel(J,Y,H):
    S=pg(J,Y,H)
    if deg(S)<=0:return J
    if deg(S)==deg(J):return tt**0
    Qr,rem=pseudo(J,S,H)
    assert not rem
    return Qr
def getJ(n,g,h):
    f,units,_,_,_=abc(n)
    if h.degrees()[2]==1:
        d=h.derivative(2)
        a=s*d-h
        assert not a.degrees()[2]
        def red(k):
            dd=int(k.degrees()[2])
            return sum((c*u**i*v**j*a**b*d**(dd-b)*t**l for (i,j,b,l),c in k.terms()),O-1)
        J=red(f).gcd(red(g))
        assert J
        if deg(J)<=0:return O
        J=J//J.gcd(J.derivative(3))
        for k in units.values():
            J=J//J.gcd(red(k))
            if not deg(J):return O
        return J
    H=Q(h)
    J=pg(Q(f),Q(g),H)
    assert J and deg(J)>=0
    J=peel(J,J.derivative(3),H)
    for k0 in units.values():
        if not deg(J):break
        if deg(k0)>0:J=peel(J,Q(k0),H)
    return N(J)
def none_cases(ty='eb'):
    for n in range(len(PP)):
        for key,a,g,h,mult in allg(n,ty):
            pts,why=samples0(n,g,h)
            if not pts:
                J=getJ(n,g,h)
                print(key,a,why,'J',deg(J),len(J),flush=True)
if __name__=='__main__':none_cases()
