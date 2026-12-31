"""Candidate divisor of the extension parameter over the marked 0126."""
from flint import fmpz_mpoly_ctx
K=fmpz_mpoly_ctx.get(('a','b','r','q'))
a,b,r,q=K.gens()
def data(a,b,r,q):
    h=a*b*r
    R=1-b+r
    Rw=h-a*r+a*b
    B=1+a-b
    Bw=h+b*r-a*r
    D=q*q-h
    Z=a*q*q+(Rw-b*r)*q-h*R
    W=Rw*q*q+h*(a-R)*q-h*(b*r)
    S=Z-B*D
    T=Z-D
    V=W-Bw*D
    U=W-h*D
    J=Z+(r-a)*D
    Y=W+(a*b-b*r)*D
    return h,D,S,T,V,U,J,Y,Z,W
def normpoly(a,b,r,q,ret=False):
    h,D,S,T,V,U,J,Y,Z,W=data(a,b,r,q)
    # c^2=c S/D-h S/V, f^2=f T/D-h T/U
    # K=c²+f²+cf−J(c+f)-Y cf(c+f)+JY cf.
    # substitute c²,f², common h*D²*V*U
    x00=-h*h*D*D*(S*U+T*V)
    x10=h*D*V*((S-J)*U+Y*T)
    x01=h*D*U*((T-J)*V+Y*S)
    x11=(h*D*D+Y*(J-S-T))*V*U
    # norm wrt c, with denominator D*V
    g00=D*V*x00*x00+S*V*x00*x10+D*h*S*x10*x10
    g01=2*D*V*x00*x01+S*V*(x00*x11+x10*x01)+2*D*h*S*x10*x11
    g02=D*V*x01*x01+S*V*x01*x11+D*h*S*x11*x11
    # norm wrt f, with denominator D*U
    y0=D*(U*g00-h*T*g02)
    y1=U*(D*g01+T*g02)
    G=D*U*y0*y0+T*U*y0*y1+D*h*T*y1*y1
    return G if not ret else (G,(x00,x10,x01,x11),(y0,y1))
def cleared():
    H=normpoly(a,b,r,q)
    h,D,S,T,V,U,J,Y,Z,W=data(a,b,r,q)
    for z,m in ((D,9),(V,2),(U,3),(q+r*a,4),(q+r*b,4),(q-r,1),(q-a*b,1)):
        H,R=divmod(H,z**m);assert not R
    assert H.term_content()==a**8*b**8*r**5
    return H//(a**8*b**8*r**5)
def coeffs(H):
    L=[{}for k in range(H.degrees()[3]+1)]
    for (i,j,k,l),t in H.terms():L[l][i,j,k,0]=t
    return [K.from_dict(z)for z in L]

