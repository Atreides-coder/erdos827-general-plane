"""Fixed triple 012. H_r reflects the two labels distinct from r. M_r replaces r."""
from Erdos827Star import *
from Erdos827ConicPair import Spec,branch,param,mult0
import Erdos827FourMotion as fm
from flint import nmod_mpoly_ctx
def spec(q):
    if q<3:return Spec('H',obs(q,0),(q,),T,0)
    a=obs(q-3,0);return Spec('M',T,a,a,0)
def xx(a):return R.constant(int(a)%p)
def val(L,u,v):
    z,w,d=map(lambda e:int(e(u,v)),L)
    if not d:return
    return tuple(l*pow(d,-1,p)%p for l in (z,w))
def poly1(f,r=0):
    if r:return aspoly(f.compose(t,s))
    return aspoly(f)
def rt(f,i):return int(poly1(f,i).roots()[0][0])
def pfpr(q):return list(range(3)) if q<3 else list(obs(q-3,0))
class Curve:
    def __init__(self,i,n):
        f=self.f=FR[i];self.i=i;self.n=n;z=Random(83984+n)
        def u():return z.randrange(1,p)
        U0,V0,M=u(),u(),u()
        P=[(0,0),(1,1),(U0,V0)]
        self.seed=U0,V0,M
        self.par=[]
        for j,b in enumerate((s,s,t)):
            q=spec(f[j])
            B,=branch(P,q)
            X,F=param(P,q,B,b,(23+j*5,43+j,17+j*7))
            self.par.append((X,F))
        A=val(self.par[0][0],M,0)
        self.A=P+[A]
        assert validate(self.A) and len({RR(*w)for w in C(self.A,3)})==3
        self.B=[tuple(map(xx,v+(1,)))for v in self.A]+[h[0]for h in self.par[1:]]
        self.anchors=[{a:rt(h,l)for a,h in q[1].items()}for l,q in enumerate(self.par[1:])]
        self.den=[poly1(q[0][2],l) for l,q in enumerate(self.par[1:])]
        self.eq=eqtable(initial(f),6)
        self.fs={};self.res={}
        assert not any(form(self.B,e)for e in initial(f))
    def eval(self,z,w):
        return self.A+[val(q,z,w)for q in self.B[4:]]
    def fn(self,E):
        if E in self.fs:return self.fs[E]
        r=form(self.B,E)
        ob,b=obase(E)
        deg=[]
        for j in (4,5):
            assert j in through(E)
            cir=self.f[j-3]>=3
            if len(b)==1:
                mass=(8-4*cir)+4*int(j in b)
            else:mass=2 if cir and j in ob else 4
            if cir:
                a0=2 if len(b)==1 else int(j in ob)
                if a0:
                    r,bad=divmod(r,self.B[j][2]**a0);assert not bad
            for a,k in self.par[j-3][1].items():
                e=mult0(E,j,a)
                if not e:
                    v,w=(tri(*(a if y==j else y for y in q))for q in E)
                    if v!=w and len(set(v))==len(set(w))==3 and self.eq[v]==self.eq[w]:e=1
                if e:
                    mass-=e
                    r,bad=divmod(r,k**e);assert not bad,(E,k,e,j)
            deg.append(mass)
        assert tuple(r.degrees())==tuple(deg),(self.i,self.n,E,r.degrees(),deg)
        self.fs[E]=r
        return r
    def eliminate(self,E,F,coord=0):
        e=tuple(sorted((E,F)))+(coord,)
        if e in self.res:return self.res[e]
        r,g=map(self.fn,(E,F))
        dr,dg=r.degrees(),g.degrees()
        z=poly1(r.resultant(g,1-coord),coord)
        if z and z.degree()!=dr[0]*dg[1]+dr[1]*dg[0]:raise ValueError(('lead',self.i,self.n,E,F,z.degree()))
        self.res[e]=z
        return z
    def root(self,eqs,coord=0):
        g=nmod_poly([],p)
        for e,f in C(eqs,2):
            g=g.gcd(self.eliminate(e,f,coord))
            if g.degree()==0:break
        return g
    def pieces(self,g,l=0):
        if not g:return 'infty',g
        A=[]
        for k,v in enumerate(list(self.anchors[l].values())+[]):
            t0=nmod_poly([-v,1],p);m0=0
            while not g%t0:m0+=1;g=g//t0
            if m0:A.append((list(self.anchors[l])[k],m0))
        return tuple(A),g
def stats(i,n=0):
    X=Curve(i,n)
    L=trials(i)
    Cnt=defaultdict(Counter)
    den=Counter()
    for h in L:
        g=X.root(h)
        a,r=X.pieces(g)
        Cnt[typ(h)][(bool(a),r.degree() if r.degree()<=1 else (2 if len(h)==3 else 2))]+=1
        if r and r.gcd(X.den[0]).degree():den[typ(h)]+=1
    print(i,len(X.fs),len(X.res),dict(Cnt),den,flush=True)
if __name__=='__main__':
    for i in list(map(int,sys.argv[1:]))or range(len(FR)):stats(i)

