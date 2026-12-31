"""Place the 6th point on the moving central hyperbola exactly before cutting that locus from the graph."""
from Erdos827SinglePar import *
from Erdos827OrbitReplay import remove_cross
from flint import fmpz_mpoly_ctx
R5=fmpz_mpoly_ctx.get(('u','v','s','t','l'))
U5=R5.gens()
l5=U5[4]
def shift(q,n=0):
    return R5.from_dict({tuple(e)+(n,):c for e,c in q.terms()})
def withdir(q):return R5.from_dict({(e[0],e[1],0,0,e[3]):c for e,c in q.terms()})
def coeff(q,j=4):
    d=int(q.degrees()[j])
    r=[{}for i in range(d+1)]
    for e,c in q.terms():
        b=list(e);n=b[j];b[j]=0
        r[n][tuple(b)]=c
    return [R5.from_dict(t0)for t0 in r]
def sub(q,X):return sum(y0*X**j for j,y0 in enumerate(coeff(q)))
def project0(q,sig,P):return P([int(z(*(sig+(0,))))%p for z in coeff(q)])
def prem(a,b,f,limit=400000):
    u0=coeff(a);v0=coeff(b)
    if not v0:return None
    for i in range(len(u0)-len(v0),-1,-1):
        a0=u0.pop()
        u0=[v0[-1]*h-(a0*v0[j-i] if j>=i else 0) for j,h in enumerate(u0)]
        if sum(len(q)for q in u0)>limit:raise RuntimeError('large prem')
    return not any(q%f for q in u0)
def Sdir():
    X=parsheet(data((0,0)))[3][-1]
    return [tuple(shift(q) for q in z)for z in AA0]+[tuple(withdir(q)for q in X)]
def markH(T0,O,trace=False):
    Y,A=T0.Y,T0.A
    f=shift(oneparcases()[Y.m[1]][0]);V=Sdir()
    @cache
    def r(i):return form(V,Y.rec[i].edge)
    @cache
    def fac(i):
        return [q for q,k in r(i).factor()[1]if q.degrees()[4]]
    @cache
    def divides(i,j,k):
        q=fac(j)[k]
        return bool(prem(r(i),q,f))
    def test(h,o):
        # t from P0=0 to new point
        P=of.pol(o.d)
        return project0(h,T0.sig,P)
    out=[]
    for n,o in enumerate(O):
        A0=cv(A,o.d)
        if not fm.Mark(A0[0],A0[2],A0[1],o.y).is_zero():
            out.append(o);continue
        z,w=o.y
        assert not w.is_zero()
        a=z/w
        x0,y0,d0=[test(q,o)(a) for q in V[-1]]
        assert not d0.is_zero() and x0==d0*z and y0==d0*w
        seen=sorted({i for ij,_ in o.occurrences for i in ij})
        B=[]
        for i in seen:
            for k,q in enumerate(fac(i)):
                h=test(q,o)
                if h.degree()==q.degrees()[4]and h(a).is_zero()and not h.derivative()(a).is_zero():
                    B.append((q.degrees()[4],len(q),i,k))
        B.sort()
        missing=[]
        for ij,k0 in o.occurrences:
            if any(all(divides(a0,i,k)for a0 in ij)for _,_,i,k in B):o.mult-=1
            else:missing.append(ij)
        if o.mult:out.append(o)
        if trace:print('H',n,o.d,'choices',len(B),'remaining',o.mult,missing[:3],flush=True)
    return out
def try1(m):
    T0=get1(m)
    _,O=build(T0,cut1)
    O=markH(T0,O,True)
    print(m,len(O))
if __name__=='__main__':
    for m in (0,1,3):try1(m)
