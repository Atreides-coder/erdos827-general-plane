"""A dependent original face. All curves of parameters x,y dominate both axes."""
from Erdos827TailChart import *
from time import perf_counter
def const(f):
    return f//f.content()
def pullback(R,g,j):return R.gcd(g)
def primitive(f):
    return f if int(f.leading_coefficient())>0 else -f
def factors(f):
    assert f
    return tuple((primitive(q),v)for q,v in f.factor()[1])
def fact(f):
    return {str(g):g for g,n in factors(f)}
@cache
def forbidden(i):
    bad=[u,v,h]
    bad+=[sub(OLD[b],k,OLD[c])for b,c in C(D,2)for k in (0,1)]
    bad+=[area0(OLD,s)for s in C(D,3)]
    bad+=[cc(OLD,D)]
    bad+=[form(OLD,mark(D,ob))for ob in C(D,2)if set(ob)!={0,1}]
    for q in FRQ[i]:
        if circle(q):
            a,b,c=qtr(q)
            bad.append(sum(sub(OLD[a],r,OLD[b])*sub(OLD[a],1-r,OLD[c])for r in (0,1)))
    ff={}
    for g in bad:ff.update(fact(g))
    return ff
def gcd0(g):
    a=cut(g,3);b=cut(g,4)
    return a.gcd(b)
class Var(Fixed):
    def __init__(self,i):
        super().__init__(i)
        self.bad=forbidden(i)
        self.res={}
        self.pr={}
        self.ex={}
        self.div={}
    def supply(self,E):
        if E in self.pr:return self.pr[E]
        g=form(self.P,E)
        assert g
        ob,b=obase(E);deg=[]
        for l,q in enumerate(self.f):
            if circle(q):
                n=2 if len(b)==1 else int(l+4 in ob)
                if n:g,r=divmod(g,(x,y)[l]**n);assert not r
            for tag,n in cuts(self.i,E,l).items():
                if tag=='inf':continue
                A=core(q,l)[tag]
                assert cut(A,l+3).is_constant()
                g,r=divmod(g,A**n)
                assert not r,(self.i,E,l,tag)
            deg.append(degrem(self.i,E,l))
        assert tuple(g.degrees()[3:])==tuple(deg)
        a=cut(g,3);b=cut(g,4)
        r0=a.gcd(b)
        self.ex[E]=set(fact(r0))-set(self.bad)
        f=g//a//(b//r0)
        self.pr[E]=f
        return f
    def slice(self,e,l,nm):
        k=e,l,nm
        if k in self.div:return self.div[k]
        q=self.f[l]
        g=self.supply(e)
        m=3+l;d=g.degrees()[m]
        if nm=='inf':f=coefficients(g,m)[-1]
        elif nm=='zero':f=g.subs({m:0})
        else:
            a=core(q,l)[nm]
            j0,j1=coefficients(a,m)
            f=direction(g,m,a)
        assert f
        c=cut(f,4-l)
        ff=f//c
        fac=factors(ff)
        assert all(s0.degrees()[4-l]for s0,_ in fac)
        # top powers of the opposite projective variable are handled separately
        self.div[k]=[(v0.degrees()[4-l],v0.total_degree(),len(v0),v0,r) for v0,r in fac]
        return self.div[k]
def prime(i,more=False):
    t0=perf_counter();A=Var(i);C0=Counter();D0=Counter()
    for e in use(i):
        g=A.supply(e)
        C0.update(A.ex[e])
        D0[tuple(g.degrees()[3:])]+=1
    print('shape',i,len(C0),C0.most_common(4),'time',round(perf_counter()-t0,2),flush=True)
    if more:
        t1=perf_counter()
        costs={}
        for l in (0,1):
            for nm in ('zero','inf',*list(core(A.f[l],l))[1:]):
                t2=perf_counter()
                L={}
                dd=Counter()
                for e in use(i):
                    f=A.slice(e,l,nm)
                    L[e]=max([(z[0]*z[1],z[0])for z in f],default=(0,0));dd[L[e][1]]+=1
                for j,E in items(i):
                    w=max(L[e][1]for e in E);costs[j]=min(w,costs.get(j,20))
                print(l,nm,dict(dd),round(perf_counter()-t2,2),flush=True)
        print(Counter(costs.values()),'time0',round(perf_counter()-t1,2),flush=True)
if __name__=='__main__':
    for i in map(int,sys.argv[1:]):prime(i,True)
