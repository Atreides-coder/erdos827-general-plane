"""Rational nonidentity checks for quartic points with a pure hit. python-flint."""
assert __debug__
from flint import fmpq as Q, fmpq_poly as poly
from itertools import product
def stable(a,b,c):
    a,b,c=map(Q,(a,b,c))
    kx=-(a+1/(a*c*c))/2
    ky=kx*c*c
    k=kx*kx+ky*ky
    vals=[a*b,a*c,b*c,c*c]
    N=0
    for prod,z,g,eps in product(vals,(a,b,c,-c),[0]+vals,(1,-1)):
        P=prod*prod
        Z=z*z
        M=(1+g*g)*(1-P/(g*g)) if g else 0
        denom=Z-P*P/Z-M
        assert denom, (prod,z,g)
        if P==Z*Z and M==0:
            assert 2*(P-1)/denom==-2/Z
            continue
        S=2*(P-1)/denom
        d=-(S+Z/P+1/Z)/(Z/(P*P)+1/Z)
        X=z*(1+d/P)
        Y=(1+d)/z
        h=eps*(b+1/(b*c*c))/(a+1/(a*c*c))
        u,v=X-a,Y-1/a
        r,s=X-b,Y-1/b
        J=u*s-r*v
        U=(u*u+v*v)/2
        V=(r*r+s*s)/(2*h)
        assert (s*U-v*V)**2+(u*V-r*U)**2!= k*J**2,(prod,z,g,eps,d)
        N+=1
    assert N==152
    print('Line and radius checks',N,'plus 8 negative-sum exclusions')
t=poly([0,1])


def check(a,b,c,eps):
    a,b,c=map(Q,(a,b,c))
    x,y=a,1/a
    l,m=b,1/b
    h=eps*(b+1/(b*c*c))/(a+1/(a*c*c))
    kx=-(a+1/(a*c*c))/2; ky=kx*c*c
    k=kx*kx+ky*ky
    D=t*t+1
    X=kx*(1-t*t)-2*ky*t
    Y=ky*(1-t*t)+2*kx*t
    vx=x*D+X; vy=y*D+Y
    ux=l*D+h*X; uy=m*D+h*Y
    nx=ux-vx;ny=uy-vy
    B=(x*x+y*y)*D+2*(x*X+y*Y)
    C=(l*l+m*m)*D+2*h*(l*X+m*Y)
    zx=B*ux-C*vx;zy=B*uy-C*vy
    d2=(x-l)**2+(y-m)**2
    Den=d2*D+2*(h-1)*((l-x)*X+(m-y)*Y)
    p=a*a*c*c
    Sn=4*h*k*d2*D/(1+p) - (1/(a*a)+1/(c*c))*Den
    A1=(zx+(1-p)*ny*D)*Den + Sn*nx*D
    A2=(zy+(1-1/p)*nx*D)*Den+p*Sn*ny*D
    assert A1.degree()==A2.degree()==6 and A1.gcd(A2).degree()==0
    print("Pencil sign",eps,"degrees",A1.degree(),A2.degree(),"gcd",A1.gcd(A2))
if __name__=='__main__':
    stable(2,3,5)
    for ep in [1,-1]:
        check(2,3,4,ep)
