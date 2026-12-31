from Erdos827OrbitOff import *
from functools import cached_property
class Hyper:
    def __init__(self,T0):
        self.t0=T0
        self.P=[evpoly(q,p,*T0.sig[:3])for q in parsheet(T0.Y)[3][-1]]
        x,y,d=self.P
        assert max(q.degree()for q in self.P)==2 and not x.gcd(y).gcd(d).degree()
        self.E={}
        for j in M[1]:
            a,b=T0.A[j]
            r=(x-d*a).gcd(y-d*b)
            assert r.degree()==1
            self.E[j]=r
        assert len(set(str(u)for u in self.E.values()))==4
    def spec(self,o,trace=False):
        A=cv(self.t0.A,o.d)+[o.y]
        P=of.pol(o.d)
        x,y,d=tuple(P(list(of.ints(q)))for q in self.P)
        k2={j:P(list(of.ints(r)))for j,r in self.E.items()}
        f0=P.zero();inf=10000
        B=[(P([z]),P([w]),P.one())for z,w in A]+[(x,y,d)]
        for i,j in C(M[1],2):
            W=tuple(sorted((i,j,3,5)))
            if any(fm.sq(A[a],A[b]).is_zero()for a,b in C(W,2))or any(fm.area(*(A[a]for a in q)).is_zero()for q in C(W,3)):continue
            if len({of.key(of.rr(*(A[a]for a in q)))for q in C(W,3)})<4:continue
            prog=P.one();e=0
            for ty,(deg,bdeg),wt,r,s0 in flab(W):
                F=form(B,(at(r,6),at(s0,6)))
                if F.is_zero():prog=P.zero();break
                assert F.degree()<=2*deg
                e+=2*deg-F.degree()
                for a in (i,j):
                    if wt.get(a):
                        F,rem0=divmod(F,k2[a]**wt[a])
                        assert rem0.is_zero()
                prog*=F
                if not f0.is_zero():prog%=f0
            if not prog.is_zero()or not f0.is_zero():
                if F.is_zero():continue
                f0=f0.gcd(prog)
                inf=min(inf,e)
                if trace:print(W,f0.degree(),inf)
                if f0.degree()+inf==0:break
        return (f0,inf)
    def count(self,o,trace=False):
        f0,inf=self.spec(o,trace)
        return min(6,f0.degree()+inf)
def offlist(m,n=0):
    T0=get(m,n);Y=T0.Y
    provepar(Y)
    ct,O=build(T0,cut)
    c,O=removeH(T0,O)
    c1,O=banorb(T0,O)
    E=pairfilter(T0.A,O)
    cap=caparray(T0.A,O,E,True)
    return T0,ct,c,c1,O,E,cap
def slice0(m,n=0,debug=False):
    T0,ct,c,c1,O,E,cap=offlist(m,n)
    H=Hyper(T0)
    N=range(len(O))
    h,U=clique(N,E,cap)
    L=sorted(set(i for q in E for i in q)|{i for i,v in cap.items() if v>=2})
    if debug:print(m,'off',h,'checking',len(L),flush=True)
    bounds={i:H.count(O[i])for i in L}
    trials=[]
    for t0 in range(8-h,7):
        nodes=[i for i in L if bounds[i]>=t0]
        eh=[(i,j)for i,j in E if bounds[i]>=t0 and bounds[j]>=t0]
        a,U=clique(nodes,eh,cap)
        trials.append((t0,a,U))
    print(m,h,len(L),Counter(bounds.values()),trials,flush=True)
    for i in sorted({i for t0,a,U in trials if t0+a>=8 for i in U}):
        o=O[i]
        print(i,o.d,cap[i],bounds[i],resid(T0.A,tuple(map(int,o.y)))if o.d==1 else '-',o.occurrences[:2],flush=True)
if __name__=='__main__':
    for m in [(0,0),(1,0),(3,0),(5,1)]:slice0(m,debug=True)
