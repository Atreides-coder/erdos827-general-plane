"""Fixed triangle on the unit circle. Affine coordinates of point a are (a,1/a).
Extension has label q in 0..5. Parameter chart k uses direction k*a or a mirror circle.
The two last parameters are randomized projectively to put all isolated intersections finite."""
from Erdos827StarChar import *
from Erdos827StarLocal import low,tangent,landscape,parts
from Erdos827StarScan import mask
def unitpoint(abc,q,t0,t1):
    a,b,c=[abc[j]for j in (q%3,*obs(q%3,0))]
    if q<3:
        d=t0*t0-b*c*t1*t1
        return (a*b*(c*t0*t0+(c-b)*a*t0*t1-b*b*c*t1*t1),a*t0*t0+(c-b)*b*t0*t1-a*b*b*t1*t1,a*b*d)
    return ((b*t1+c*t1-t0)*b*c*t0,(b+c)*t0*t1-b*c*t1*t1,b*c*t0*t1)
def Ainv(a):return pow(int(a)%p,-1,p)
def vec(P):
    if not P[2]%p:return None
    return tuple(int(a)*Ainv(P[2])%p for a in P[:2])
def cross(C,d0,d1):
    return [A*B for A,B in zip(C,(d0,d1))]
def ur(a):return nmod_poly([int(z)%p for z in a],p)
def normp(g):return g*Ainv(g.leading_coefficient()) if g else g
def dmax(e,j,f):
    ob,b=obase(e)
    if len(b)==1:return (4 if f>=3 else 8)+4*int(j in b)
    else:return 2 if f>=3 and j in ob else 4
def sames(q):
    return ABC[obs(q%3,0)[1]] if q<3 else -ABC[q-3]
@cache
def axiskeys(q,j):
    Q,F=prep(q,j-3)
    d=(x,y)[j-4]
    # label, x-independent factors (could coincide)
    D={'zero':d,'ort':d-sames(q)}
    D.update({str(a):b for a,b in F.items()})
    return D
def rawat(g,U,V,M):
    # evaluate symbolic polynomial involving at most one power of x,y
    return int(g(U,V,M,0,0))%p
def keyat(key,ABC,q,t0,t1):
    r=ABC[q%3];b,c=[ABC[j] for j in obs(q%3,0)]
    if key=='zero':return t0
    if key=='inf':return t1
    if key=='ort':return t0-(c if q<3 else -r)*t1
    a=int(key)
    if q>=3:return t0-(b+c-ABC[a])*t1
    if a==q:return t0+b*t1
    if b==ABC[a]:return t0+r*t1
    return t0*r+b*c*t1
def divisions(e,j,L):
    R0=eqtable(L,6)
    q=L[j-3]
    f=next(k for k in range(6)if q==fk(k,j))
    D={}
    for a in pfpr(f):
        m=mult0(e,j,a)
        if not m:
            z,w=(tri(*(a if i==j else i for i in a0))for a0 in e)
            if z!=w and len(set(z))==len(set(w))==3 and R0[z]==R0[w]:m=1
        if m:D[str(a)]=m
    return D
class Affine:
    def __init__(self,i,n,need=True,hshift=0):
        self.i=i;self.f=FR[i]
        z=Random(2817+n);self.n=n
        def u0():return z.randrange(10,p)
        abc=(1,u0(),u0());h0=(u0()+hshift)%p
        self.seed=(*abc[1:],h0);self.abc=abc
        P=[(a,Ainv(a))for a in abc]+[vec(unitpoint(abc,self.f[0],h0,1))]
        assert all(P)and validate(P)
        self.A=P
        B=[(xx(a),xx(b),xx(1)) for a,b in P]
        self.par=[];self.anchors=[];self.axis=[];self.den=[]
        for j,r in enumerate((s,t)):
            t0,t1=r+(23+j*5),r*(17+j*7)+(43+j)
            q=self.f[j+1]
            m=unitpoint(abc,q,t0,t1);B.append(m)
            J={k:keyat(k,abc,q,t0,t1)for k in (*axiskeys(q,j+4),'inf')}
            self.axis.append(J)
            self.par.append((t0,t1))
            self.anchors.append({int(k):rt(g,j)for k,g in J.items()if k in ('0','1','2')})
            self.den.append(poly1(m[-1],j))
        self.B=B
        self.eq=eqtable(initial(self.f),6)
        self.fs={};self.res={}
        assert all(not form(B,e) for e in initial(self.f))
    eval=Curve.eval;root=Curve.root;eliminate=Curve.eliminate;pieces=Curve.pieces
    def natural(self,r,c):
        t0,t1=self.par[c]
        s0=int(t0(r,r));d0=int(t1(r,r))
        return s0*Ainv(d0)%p if d0 else None
    def fn(self,e):
        if e in self.fs:return self.fs[e]
        g=form(self.B,e)
        ob,b=obase(e)
        for m,j in enumerate((4,5)):
            if self.f[m+1]>=3:
                p0=2 if len(b)==1 else int(j in ob)
                if p0:
                    g,r=divmod(g,self.B[j][2]**p0);assert not r
        for m,j in enumerate((4,5)):
            d=dmax(e,j,self.f[m+1])
            for k,n in removals(self.i,e,j).items():
                g,r=divmod(g,self.axis[m][k]**n);assert not r,(self.i,e,j,k,n)
                d-=n
            assert g.degrees()[m]==d,(self.i,e,j,d,g.degrees(),removals(self.i,e,j))
        self.fs[e]=g
        return g
@cache
def simple(i):
    return Affine(i,0,False)
@cache
def removals(i,e,j):
    # Predict cuts by residue. All nontrivial corrections later checked over the integers.
    X=simple(i);ob,b=obase(e)
    g=form(X.B,e)
    if X.f[j-3]>=3:
        n=2 if len(b)==1 else int(j in ob)
        if n:g,r=divmod(g,X.B[j][2]**n);assert not r
    out={}
    for k,l in X.axis[j-4].items():
        n=0
        while not g%l:g=g//l;n+=1
        if n:out[k]=n
    return out
@cache
def corrections(i,e,j):
    a=Counter(removals(i,e,j))
    a.subtract(divisions(e,j,initial(FR[i])))
    assert min(a.values(),default=0)>=0
    return +a
def testcorr(i):
    e=Exact(i);cnt=0
    for z in sorted({z for r in trials(i)for z in r}):
        pair=[corrections(i,z,j)for j in (4,5)]
        if not any(pair):continue
        G=e.poly(z)
        for k,C0 in enumerate(pair):
            if not C0:continue
            j=k+4
            q=e.f[k+1]
            d=dmax(z,j,q)-sum(divisions(z,j,initial(e.f)).values())
            assert G.degrees()[k+3]<=d-C0.get('inf',0)
            for h0,n in C0.items():
                if h0=='inf':continue
                f=axiskeys(q,j)[h0]
                G,r=divmod(G,f**n);assert not r,(z,f,n)
            cnt+=1
    return cnt
def scan(i):
    X=simple(i)
    cc=Counter()
    for j,E in enumerate(trials(i)):
        g=X.root(E)
        if not g:print('inf',i,j,show(E))
        else:cc[typ(E)]+=int(g.degree()>0)
    print(i,X.f,dict(cc),'corrections',testcorr(i),flush=True)
if __name__=='__main__':
    for i in list(map(int,sys.argv[1:]))or range(len(FR)):scan(i)

