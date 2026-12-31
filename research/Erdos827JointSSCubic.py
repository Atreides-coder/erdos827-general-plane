"""Cubic obstruction. Run with python-flint."""
from flint import nmod_poly as poly,nmod_mat
from Erdos827SingularCenters import P,make,inv
from itertools import combinations
from flint import fmpz_mpoly_ctx
assert __debug__
p,K,J=2,4,8

t=poly([0,1],P); one=t**0
A=p*p*(K+J); B=K-J-p; C=p**3*(1-p*(K-J))
T=B*t+C-A*(t-1)
D=B*t*t+C
z=t*T;w=T
cd=make(p,K,J)
old=dict(zip("xLcd",[(0,0),(1,1),*cd]))
base={}
for a,(u,v) in old.items():
    l=T if a=='x' else t-(u*inv(v)%P)
    assert not (z-u*D)%l and not (w-v*D)%l
    base[a]=((z-u*D)//l,(w-v*D)//l)
    assert all(f.degree()<=1 for f in base[a])
def fixed(a,b):
    az,aw=old[a];bz,bw=old[b]
    x,y=base[a];m,n=base[b]
    g=x*n-y*m
    assert g%D==0 and (g//D).degree()==0
    return x*y*m*n*((bw-aw)*(az-bz)*inv(int((g//D)[0])**2)%P)
active={'A':fixed('x','L'),'B':fixed('x','c'),'C':fixed('L','c'),'D':fixed('c','d')}
def col(o,a,b):
    x,y=base[a];m=active[b]
    az,aw=old[a]
    i,j,k=o
    e=(i-az*k)%P;f=(j-aw*k)%P
    return x*y*(z*k-D*i)*(w*k-D*j)*((-e*f)%P)-m*(x*f-y*e)**2*(k*k%P)
def crosspair(o,r,label):
    i,j,k=o;l,m,n=r
    x=z*k-D*i;y=w*k-D*j;X=z*n-D*l;Y=w*n-D*m
    assert not (x*Y-y*X)%D
    det=(x*Y-y*X)//D
    return x*y*X*Y*((i*n-l*k)*(m*k-j*n)%P)-active[label]*det**2*(k*k*n*n%P)
def loc(q):
    a=(q+H)%P;V=q*(1+q*H)%P
    b=(q+E*(q*q+1)+K*(q*q-1))%P;bb=(b-2*K*(q*q-1))%P
    s=(b*b-4*a*K*q*(q+E*(q*q+1)))%P
    r=pow(s,(P+1)//4,P)
    if r*r%P!=s:return None
    return [(V*(b+i)%P,a*(bb-i)%P,2*a*V%P) for i in [r,-r]]
def dat(e,f):
    return [col(f,'x','C'),col(e,'L','B'),crosspair(e,f,'B'),col(e,'c','A'),col(e,'d','A'),col(f,'d','A')]
def minors(A,B,n=3):
    m=6;k=n-1
    d=8 if B.degree()>6 else 6
    L=m+d-k
    a=[int(A[i]) for i in range(m+1)];b=[int(B[i]) for i in range(d+1)]
    rows=[[0]*i+a+[0]*(L-m-1-i) for i in range(d-k)]+[[0]*i+b+[0]*(L-d-1-i) for i in range(m-k)]
    return [int(nmod_mat([row[j:j+len(rows)] for row in rows],P).det()) for j in [0,k,1]]
def inter(data):
    a=one;y=t*0
    for x,b in data:
        y+=a*((b-int(y(x)))*inv(int(a(x)))%P)
        a*=t-x
    return y
def run(eps):
    global E,H
    E=eps*J; H=E-K
    samples=[]
    for q in range(1,4000):
        zz=loc(q)
        if not zz:continue
        ll=[dat(*zz),dat(*zz[::-1])]
        if [r.degree()for r in ll[0]]!=[6,6,8,6,6,6] or [r.degree() for r in ll[1]]!=[6,6,8,6,6,6]:continue
        samples.append((q,ll))
        if len(samples)>700:break
    assert len(samples)==701
    direct(samples[13])
    for j in range(1,6):
        data=[[],[],[]]
        for q,ls in samples:
            a,b=[minors(l[5],l[3]) if j==5 else minors(l[0],l[j]) for l in ls]
            for u,v,w in zip(a,b,data):w.append((q,u*v%P))
        fs=[inter(l) for l in data]
        q=t
        sigma=(q+H*(q*q+1))*((1-4*K*E)*q+H*(q*q+1))
        basic=[q,q+H,1+q*H,q+E*(1+q*q),q-K*(1+q*q),sigma,q-p]
        assert all(a.gcd(b).degree()==0 for a,b in combinations(basic,2))
        assert all(a.gcd(a.derivative()).degree()==0 for a in basic)
        v,w0,a,b,c,d={1:(34,48,8,8,0,4),2:(64,84,12,0,8,4),
                      3:(32,48,8,0,0,8),4:(32,48,8,0,0,8),5:(32,48,0,0,0,18)}[j]
        bound=(448 if j==2 else 256)-v
        H0=one
        for atom,m in zip(basic,(v,w0,w0,a,b,c,d if eps==1 else 0)):
            H0*=atom**m
        assert all(not f%H0 for f in fs)
        assert max(f.degree() for f in fs)==bound
        reduced=[f//H0 for f in fs]
        assert reduced[0].gcd(reduced[1]).gcd(reduced[2]).degree()==0
        print('sign',eps,'case',j,'degrees',[f.degree() for f in fs],
              'removed',H0.degree(),'remaining',bound-H0.degree(),'projective gcd 0')

def direct(sample):
    """Compare signs and normalizations with the direct triangle formula."""
    from Erdos827SingularCenters import rad
    for arg in (7,19):
        den=int(D(arg))
        point=(int(z(arg))*inv(den)%P,int(w(arg))*inv(den)%P)
        for lab,pair in zip("ABCD",("xL","xc","Lc","cd")):
            assert int(active[lab](arg))==den**2*rad(point,*[old[y] for y in pair])%P
        q,ll=sample
        (e,f)=[(i*inv(n)%P,j*inv(n)%P) for i,j,n in loc(q)]
        assert rad((0,0),e,f)==K*K%P and rad((1,1),e,f)==E*E%P
        for pol,(i,j,n),a,lab in zip([ll[0][m] for m in (0,1,3,4)],loc(q)[::-1]+[loc(q)[0]]*2,'xLcd','CBAA'):
            az,aw=old[a]
            X,Y=base[a]
            det=int(X(arg))*(j-n*aw)-int(Y(arg))*(i-n*az)
            assert int(pol(arg))==((den**2*rad(point,old[a],(i*inv(n)%P,j*inv(n)%P))-int(active[lab](arg)))*det**2*n**2)%P
        (i,j,n),(r,s,m)=loc(q)
        det=((point[0]*n-i)*(point[1]*m-s)-(point[1]*n-j)*(point[0]*m-r))*den
        assert int(ll[0][2](arg))==((den**2*rad(point,e,f)-int(active['B'](arg)))*det**2*n*n*m*m)%P

def real_tests():
    ctx=fmpz_mpoly_ctx.get(('i','t','a','b','c'))
    i,t,a,b,c=ctx.gens()
    def red(poly):
        return poly%(i*i+1)
    def gen(A,B,C):
        return red(4*(t*A+i)*(t-B)*t*(B-A)*(A*B-i)*C**2
                   - A*(1+B**2*C**2)*(B*t+i)*(t**2*C**2+1)*(t*A-i))
    F=gen(a,b,c)
    G=gen(b,a,c)
    H=red((c*t-i)*gen(c,a,b))
    for f,g,expect in [
        (F,G,64*a**2*b**2*c**6*(a-b)**4),
        (F,t*(t-a)*(t-b),a**3*(1+b*b*c*c)**3),
        (red((t*b-i)*F),H,512*a**2*b**5*c**7*(b-c)*(b+c)*(a+c)*(a-b)*(a-c)**2),
        (red((-c*t-i)*(b*t-i)*gen(-c,b,a)),red((c*t-i)*(a*t-i)*gen(c,a,b)),
         4096*(a-b)*(b-c)**2*(a+c)**2*(a*a*b*b+1)**4*b**5*(b+c)**5*a**5*(a-c)**5*c**10)]:
        r=red(f.resultant(g,'t'))
        real=r.subs({'i':0})
        imag=(r-real)//i
        d=real.gcd(imag)
        if expect is not None:
            assert d in (expect,-expect)
        print('gcd over Z',d.factor()[0],sorted((str(f),n) for f,n in d.factor()[1]))

if __name__=='__main__':
    for sign in (1,-1):
        run(sign)
    real_tests()
