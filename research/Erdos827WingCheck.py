"""Exact checks for Erdos827WingMotion and Erdos827WingMirror. Python 3, sympy."""
from itertools import product

def three_pairs(P):
    def inv(t):
        return pow(t,-1,P)
    def add(x,y):return tuple((a+b)%P for a,b in zip(x,y))
    def mul(t,x):return tuple(t*a%P for a in x)
    def sub(x,y):return add(x,mul(-1,y))
    def dot(x,y):return sum(a*b for a,b in zip(x,y))%P
    def n(x):return dot(x,x)
    def rot(x):return (-x[1],x[0])
    def reflect(O,U,V):
        l=sub(V,U)
        return add(sub(mul(2,U),O),mul(2*dot(sub(O,U),l)*inv(n(l)),l))
    def cent(U,V,rho):
        eta2=(4*rho**2*inv(n(sub(V,U)))-1)%P
        roots=[i for i in range(P) if (i*i-eta2)%P==0]
        if len(roots)!=2: raise ValueError("not split")
        return [mul(inv(2),add(add(U,V),mul(i,rot(sub(V,U))))) for i in roots],roots
    x,L,M=(0,0),(1,0),(2,3)
    r=n(M)*inv(2*M[0])%P
    k=r*inv(4*(1-r))%P
    assert (r*r-65*inv(18))%P and (4*k-1)%P
    out=[]
    for A,B in [((x,M),(x,L)),((x,M),(L,M)),((L,M),(x,L))]:
        O,=set(A).intersection(B)
        a,h=cent(*A,inv(2))
        b,j=cent(*B,r)
        vals=[]
        for i,l in product(range(2),repeat=2):
            c=reflect(O,a[i],b[l])
            d=reflect(O,a[1-i],b[1-l])
            assert (n(sub(c,a[i]))*4-1)%P==0 and (n(sub(c,b[l]))-r*r)%P==0
            val=(n(c)*n(d)*n(sub(c,d))-4*k*dot(rot(c),d)**2)%P
            if val==0:raise ValueError("zero")
            vals.append(val)
        out.append((A,B,h,j,vals))
    # Repeated edge xy: xaL and yaL give the two centers, and xya must have squared radius k.
    a,h=cent(L,M,inv(2))
    b,j=cent(x,L,r)
    vals=[]
    for i,l in product(range(2),repeat=2):
        c=reflect(L,a[i],b[l])
        val=(n(M)*n(c)*n(sub(c,M))-4*k*dot(rot(M),c)**2)%P
        assert val
        vals.append(val)
    out.append(('xyabL',h,j,vals))
    return out
if __name__=="__main__":
    p0=607
    data=three_pairs(p0)
    assert [row[-1] for row in data[:3]]==[[345,261,261,345],[478,600,600,478],[215,391,391,215]]
    assert data[-1][-1]==[370,75,150,457]
    print("prime",p0)
    for row in data: print(*row)

def identities():
    from sympy import symbols, cancel, fraction, rem, Poly, expand, Matrix
    a,k,t,p,P,q,Q=symbols('a k t p P q Q')
    b=1-a
    ncheck=0
    def ck(expr):
        nonlocal ncheck
        f,g=fraction(cancel(expr))
        assert f==0 and g!=0,(f,g)
        ncheck+=1
    def mat(x,y):return Matrix([[k,-k*x],[y,-k]])
    m=mat(a,b)*mat(b,a)
    ck(m.trace()-k*(2*k-a*a-b*b))
    ck(m.det()-k*k*(a*b-k)**2)
    ck(m[0,1]-k*k*(a-b))
    def meet(a,b):
        n=b*t*t-k*a
        z=n/(b*t-k);w=n/(t*(t-a))
        ck(z*w-a*w-b*z)
        ck(z*w-t*w-k*z/t)
        return z,w,p*(b*t-k)-n,P*t*(t-a)-n
    e,E,U,V=meet(a,b)
    f,F,U1,V1=meet(b,a)
    H=p*t*(b*t-k)*(a*t-k)+P*k*t*(t-a)*(t-b)-(b*t*t-k*a)*(a*t*t-k*b)
    D=(p-q)*(b*t*t-k*a)*(b*t-k)-(P-Q)*(b*t*t-k*a)*t*(t-a)+(P*q-p*Q)*t*(t-a)*(b*t-k)
    # Oriented determinant in z,w equals -2i times Cartesian determinant.
    ck(D-((p-q)*(E-P)-(P-Q)*(e-p))*t*(t-a)*(b*t-k))
    ck(H.subs(t,a)-a*(a*b-k)*(p*(a*a-k)-(a**3-k*b)))
    ck(D.subs(t,a)-(p-q)*a*(a*b-k)**2)
    ck(H.subs(p,e)-k*(t-b)*V)
    ck(H.subs(p,f)-k*(t-a)*V1)
    ck((D.subs(t,0)/Poly(D,t).LC())+k*k*a*(p-q)/(b*(P-Q)))
    ck(H.subs(t,0)/Poly(H,t).LC()-k*k)
    ck((H.subs(t,a)+b*D.subs(t,a)/(p-q)).subs(p,a*(a-b)/(a*a-k)))
    z0=a*(a-b)/(a*a-k)
    w0=b*(b-a)/(b*b-k)
    ck(z0*w0-b*z0-a*w0)
    # Compare PEF with distance/area directly, clearing a common (e-f)^2.
    slope=cancel((E-F)/(e-f))
    ck(slope+k/((e-t)*(f-t)))
    area=cancel((P-E)-slope*(p-e))
    ck(area-H/(k*t*(t-a)*(t-b)))
    ck(-slope*(p-e)*(P-E)*(p-f)*(P-F)/area**2-k*U*V*U1*V1/H**2)
    print('mirror checks',ncheck)
    u,v,s,A,B,c,D=symbols("u v s A B c D")
    p=1/u;q=1/v
    j=(q-1)/(q-p);h=1-j
    d=p+q
    Z=p+j*(1-s)/k;W=q+h*s/k
    def red(expr):
        f,g=fraction(cancel(expr))
        ck(rem(f,s*s-s+k*p*q,s))
    ck(j*p+h*q-1)
    red(s*u*Z+(1-s)*v*W-d)
    red(u*v*Z*W-((1-s)*u+h)*Z-(s*v+j)*W)
    red(d*(s*v+j)-s*(u+v)*Z)
    G=k*v*(u-v)**2+u*u*(1-v)*(u-v*v)
    red(u*u*Z*Z.subs(s,1-s)-G/(k*v*(u-v)**2))
    ck(G.subs(v,-u)-u**3*(1-4*k-u**2))
    pol=c*d*d-A*d*Z-B*d*W+D*Z*W
    r1=(B-D)*p*p+(A+B)*p*q+(A-D)*q*q+(D-A-B)*d
    r0=c*d*d-d*(A*p+B*q)+D*p*q+j/k*(-A*d+D*q+D*h*p*q)
    red(pol-r0+s*r1/(k*(p-q)))
    print('total exact symbolic identities',ncheck)
if __name__=="__main__":identities()

