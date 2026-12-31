"""A dependent four-point face. First resultant over Z, all other cuts on a full-degree modular line."""
from Erdos827TailPrime import *
from Erdos827TailDet import hybrid
from flint import nmod_mpoly_ctx
ALS=nmod_mpoly_ctx.get(('u','v','h','x','y'),p)
L0=(s,s*18743+53820,s*23931+78991)
def project(g,a,b,lin=L0):
    G=ALS.from_dict({j:int(z)%p for j,z in g.terms()})
    return G.compose(*lin,a,b)
def pol0(g,lin=L0):
    assert g and not any(g.degrees()[3:])
    return aspoly(project(g,xx(0),xx(0),lin))
def ctag(g):return tuple(int(a) for a in g.coeffs())
def charge(W,U):
    return (max((a[0]*b[0],a[0]*(b[1]-b[0])+b[0]*(a[1]-a[0]),a[2]*b[2]) for a,b in product(W[2],U[2]))if W[2]and U[2]else (0,0,0))
class TBase(Var):
    def __init__(self,i,lin=L0):
        super().__init__(i);self.lin=lin;self.mcut={};self.det={};self.dv={};self.residues={}
        self.badline=[(f,pol0(f,lin))for f in self.bad.values()]
        self.excache={};self.info={};self.out={};self.start={}
        self.pts=[(l,n)for l in (0,1)for n in ('zero','inf',*list(core(self.f[l],l))[1:])]
        self.ext=[(l,n)for l in (0,1)for n,g in self.gr[l].items()if g and g.degrees()[3+l]==1 and (l,n)not in self.pts]
    def mr(self,e,l,a):
        k=e,l,a
        if k not in self.mcut:
            q=self.supply(e)
            r=project(q,*((xx(a),t) if l==0 else(t,xx(a))),self.lin)
            self.mcut[k]=r if r and r.degrees()[1]==q.degrees()[4-l]else None
        return self.mcut[k]
    def mod(self,E,l,a):
        if (E,l,a)in self.residues:return self.residues[E,l,a]
        f,g=[self.mr(e,l,a)for e in E]
        if not f or not g:return ur([])
        q=aspoly(f.resultant(g,1))
        self.residues[E,l,a]=q
        return q
    def field(self,e,l,nm):
        k=e,l,nm
        if k in self.info:return self.info[k]
        f=self.supply(e);q=self.f[l];m=3+l;n=4-l
        if nm=='inf':g=coefficients(f,m)[-1]
        elif nm=='zero':g=f.subs({m:0})
        else:g=direction(f,m,self.gr[l][nm])
        if not g:self.info[k]=None;return
        a=cut(g,n)
        U=g//a
        fac=[(b.degrees()[n],b.total_degree(),len(b),b) for b,mul in factors(U)]
        assert all(w[0] for w in fac)
        c=g.degrees()[n]<f.degrees()[n]
        h0=None if c else coefficients(U,n)[-1]
        self.info[k]=a,h0,fac
        return self.info[k]
    def cutinfo(self,E,l,nm):
        w,z=(self.field(e,l,nm) for e in E)
        if not w or not z:return
        if w[1]is None and z[1]is None:return
        if any(a[3]==b[3]for a,b in product(w[2],z[2])):return
        return (*charge(w,z),len(w[2])*len(z[2]),l,nm)
    def determinants(self,E,l,nm):
        w,z=(self.field(e,l,nm) for e in E)
        yield w[0];yield z[0]
        if w[1]is None:yield z[1]
        if z[1]is None:yield w[1]
        for i0,a in enumerate(w[2]):
            for j0,b in enumerate(z[2]):
                k=E,l,nm,i0,j0
                if k not in self.det:
                    self.det[k]=result0(a[3],b[3],4-l)
                    if len(self.det)>80:self.det.pop(next(iter(self.det)))
                yield self.det[k]
    def reduce_rat(self,a,pure=False):
        if not a:return None
        if a.is_constant():return O
        a=primitive(const(a))
        k=str(a) if len(a)<150 else None
        if k and k in self.dv:return self.dv[k]
        r=pol0(a,self.lin)
        if not r:return a
        for F,shape in self.badline:
            if shape and shape.degree()>0 and r%shape:continue
            while not a.is_constant():
                e,q=divmod(a,F)
                if q:break
                a=e
                if shape:r=r//shape
            if a.is_constant():break
        if k:self.dv[k]=a
        return a
    def prove(self,E,budget=12,details=False):
        for e in E:
            z=self.supply(e)
            if self.ex[e]:return ['content',str(self.ex[e])[:500]]
            if not z.degrees()[3]or not z.degrees()[4]:assert z.is_constant();return ['const']
        points=sorted(q for l,nm in self.pts if(q:=self.cutinfo(E,l,nm)))
        if not points or points[0][0]>12:
            points=sorted(points+[q for l,nm in self.ext if(q:=self.cutinfo(E,l,nm))])
        for d,r0,size,m,l,nm in points:
            if d>budget or r0>125:continue
            b=ur([1]);missing=[]
            for det in self.determinants(E,l,nm):
                if not det:break
                R=self.reduce_rat(det)
                if R.is_constant():continue
                q=pol0(R,self.lin)
                if q.degree()!=R.total_degree():break
                b*=q
                missing.append((q,R))
            else:
                hist=[]
                if b.degree()==0:return ['ok',l,nm,hist]
                for k,a in ((0,37),(0,41),(1,33),(1,47),(0,31),(1,61)):
                    g=b.gcd(self.mod(E,k,a))
                    if g.degree()!=b.degree():hist.append([k,a])
                    b=g
                    if b.degree()==0:return ['ok',l,nm,hist]
                if details:
                    rem=[]
                    for q,R in missing:
                        if not b.gcd(q).degree():continue
                        for F,mult in factors(R):
                            if b.gcd(pol0(F,self.lin)).degree():rem.append(str(F))
                    return ['divisor',l,nm,int(b.degree()),sorted(set(rem))]
                return ['divisor',l,nm,int(b.degree()),str(b)[:130]]
        return ['no_cut',points[:2]]
    def audit(self,E,rule):
        for e in E:
            self.supply(e)
            assert not self.ex[e]
        if rule==['const']:
            assert any(self.supply(e).is_constant()for e in E);return
        assert rule[0]=='ok'
        _,l,nm,hist=rule
        assert (l,nm)in self.pts+self.ext and self.cutinfo(E,l,nm)
        for det in self.determinants(E,l,nm):
            assert det
            R=self.reduce_rat(det)
            if R.is_constant():continue
            q=pol0(R,self.lin)
            assert q.degree()==R.total_degree()
            for k,a in hist:
                assert k in(0,1)
                q=q.gcd(self.mod(E,k,a))
            assert q.degree()==0
def result0(A,B,n):
    da,db=A.degrees()[n],B.degrees()[n]
    if da>db:return result0(B,A,n)
    if da==1:return direction(B,n,A)
    return hybrid(A,B,n)
BASE=Path('/tmp/827tb')
def begin(i,budget=12,details=False,where=BASE,subset=None):
    tm=perf_counter();M=TBase(i)
    where.mkdir(exist_ok=True)
    C0=Counter();R0=[]
    with (where/('%02d'%i)).open('w')as f:
        for j,E in items(i):
            if subset is not None and j not in subset:continue
            Z=M.prove(E,budget,details)
            C0[Z[0]]+=1
            if Z[0]not in('const','ok') and len(R0)<4:R0.append((j,Z))
            print(json.dumps([j,Z],separators=(',',':'),default=int),file=f)
        print('base',i,dict(C0),round(perf_counter()-tm,2),str(R0)[:330],flush=True)
if __name__=='__main__':
    for i in map(int,sys.argv[1:]):begin(i)

