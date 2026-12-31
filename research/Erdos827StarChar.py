"""Generic T and symbolic equations with natural direction charts."""
from Erdos827StarRing import *
from flint import fmpz_mpoly_ctx
ctx=fmpz_mpoly_ctx.get(('u','v','h','x','y'))
u,v,h,x,y=ctx.gens()
O=ctx.constant(1);Z0=ctx.constant(0)
ABC=(O,u,v)
P0=[(e**2,O,e)for e in ABC]
def point(A,q,l):
    j,k=obs(q%3,0)
    a,b,c=ABC[q%3],ABC[j],ABC[k]
    if q<3:
        Z=a*b*(c*l**2+(c-b)*a*l-b*b*c)
        W=a*l*l+(c-b)*b*l-a*b*b
        D=a*b*(l*l-b*c)
    else:
        Z=(b+c-l)*b*c*l;W=(b+c)*l-b*c;D=b*c*l
    d=D.gcd(W).gcd(Z)
    return Z//d,W//d,D//d
def drop(f,a):
    while True:
        e=f.gcd(a)
        if e.is_constant():return f
        f=f//e
def sub(g,l,b):
    return g[l]*b[2]-g[2]*b[l]
@cache
def prep(q,k):
    a=P0
    Q=point(a,q,(h,x,y)[k])
    old={}
    for j in pfpr(q):
        f,g=[sub(Q,l,a[j])for l in (0,1)]
        z=f.gcd(g)
        DD=z.gcd(z.derivative(2+k))
        if DD and not DD.is_one(): z=z//DD
        if z.degrees()[2+k]==1:old[j]=z
        else:assert not z.degrees()[2+k] and q>=3
    return Q,old
def coefficients(g,i):
    d=g.degrees()[i]
    D=[{}for j in range(d+1)]
    for t0,n0 in g.terms():
        D[t0[i]][t0[:i]+(0,)+t0[i+1:]]=n0
    return [ctx.from_dict(u0)for u0 in D]
def cut(g,i):
    L=coefficients(g,i)
    r=Z0
    for u0 in L:
        r=r.gcd(u0)
        if r.is_one():break
    return r
def reduce0(g):
    for i in (3,4):
        a=cut(g,i)
        if not a.is_one():g=g//a
    return g
class Exact:
    def __init__(self,i):
        self.f=FR[i]
        self.i=i
        P=P0
        self.P=P+[prep(q,j)[0]for j,q in enumerate(self.f)]
        self.eq=eqtable(initial(self.f),6)
        assert all(not form(self.P,z)for z in initial(self.f))
        self.fn={}
    def poly(self,E):
        if E in self.fn:return self.fn[E]
        g=form(self.P,E)
        ob,b=obase(E)
        for j in (4,5):
            q=self.f[j-3]
            Q,F=prep(q,j-3)
            if q>=3:
                a0=2 if len(b)==1 else int(j in ob)
                if a0:
                    g,r=divmod(g,(x,y)[j-4]**a0);assert not r
            for a,f in F.items():
                k=mult0(E,j,a)
                if not k:
                    z,w=(tri(*(a if i==j else i for i in t0))for t0 in E)
                    if z!=w and len(set(z))==len(set(w))==3 and self.eq[z]==self.eq[w]:k=1
                if k:g,r=divmod(g,f**k);assert not r
        self.fn[E]=g
        return g
def demo(i):
    e=Exact(i)
    print('frame',i,e.P,flush=True)
    for z in sorted(set(hh for j in trials(i)for hh in j)):
        g=e.poly(z)
        a=cut(g,3);b=cut(g,4)
        f=g//a
        f=f//cut(f,4)
        print(label(z),len(g),g.degrees(),len(f),f.degrees(),(a.degrees()[4],b.degrees()[3]),flush=True)
if __name__=='__main__':
    for i in map(int,sys.argv[1:]):demo(i)

