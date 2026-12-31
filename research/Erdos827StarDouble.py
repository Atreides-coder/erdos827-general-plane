"""Additional constraints for a common triangle with two full extensions."""
from Erdos827StarShift import *
from Erdos827ThreeJoint import joint
def prim(f):
    return f//cut(f,3).gcd(cut(f,4))
def det3(F,G):
    a,b=[coefficients(prim(f),4)for f in (F,G)]
    assert len(a)==len(b)==4
    Z=[[Z0]*3 for _ in range(3)]
    for j in range(4):
        for k in range(j):
            c=a[j]*b[k]-a[k]*b[j]
            for l in range(j-k):Z[j-1-l][k+l]+=c
    (A,B,D),(b,C,E),(d,e,H)=Z
    assert B==b and D==d and E==e
    return A*(C*H-E*E)+B*(D*E-B*H)+D*(B*E-C*D)
def value3():
    i=0;j=0;J=Fiber(i)
    F,G=map(J.equation,trials(i)[j])
    f=det3(F,G)
    assert f
    A=grid(i,0)['c013'];r=0
    while not f%A:r+=1;f=f//A
    print('CC013',r,len(f),f.degrees(),flush=True)
    return r
@cache
def line0():
    i=11;j=31
    S=Fiber(i);a,b=[prim(S.equation(e))for e in trials(i)[j]]
    f=a.resultant(b,4)
    c0,c1=coefficients(a,4)
    d0,d1=coefficients(b,4)
    assert c0.gcd(c1).degrees()[3]==0
    line=area0(S.old.P,U)
    z=Z0
    for j,w in enumerate(coefficients(line,4)):z+=w*(-c0)**j*c1**(2-j)
    g=f.gcd(z);f0=drop(f,g)
    Q=f0//cut(f0,3)
    print('line',f.degrees(),len(g),g.degrees(),len(Q),Q.degrees(),flush=True)
    return Q
def shiftplus(i,j,c,B):
    B={t0:Counter(L)for t0,L in B.items()}
    S=Fiber(i)
    E=trials(i)[j]
    if (i,j)==(3,298):
        assert c==1
        k=tuple(sorted(E))
        g0,g1=(coefficients(S.equation(e),4)[-1]for e in k)
        assert g0.gcd(g1).degrees()[3]>=3
        assert not nof(i,c,k,'inf')and 'inf'not in B.get((c,k),{})
        B.setdefault((c,k),Counter())['inf']=3
    if (i,j)==(7,1328):
        assert c==0
        for h0,k0 in enumerate(C(E,2)):
            if h0==2:break
            k=tuple(sorted(k0))
            assert not nof(i,c,k,'pole')and 'pole'not in B.get((c,k),{})
            for e in k:
                assert not S.modA(e,c,'pole')%(u-h*y)
            B.setdefault((c,k),Counter())['pole']=1
    return B
def finishing(i,B):
    m={3:[298],7:[1,1328],9:[377],10:[34,424]}
    for j in m.get(i,[]):
        E=trials(i)[j]
        c,=need(i,j)
        U0=shiftplus(i,j,c,B)
        X,g=shift(i,E,c,U0,4)
        print('h-shift',i,j,c,g.degree(),sig(X,g,c),flush=True)
        assert g.degree()==0
if __name__=='__main__':
    value3()
    line0()
    for i in (3,7,9,10):
        B,_=extra0(i)
        finishing(i,B)
