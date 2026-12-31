"""The three genuinely different windows on two marks with an extra comparison."""
from Erdos827TwoOld import *
from Erdos827FourParam import evpoly
from Erdos827FourMotion import p,nmod_poly,Mark,Z,proj,aspoly
from random import Random
from collections import defaultdict
def samples(n,g,r,seed=0):
    coord=chart(bars[n])[0]
    rng=Random(1729+seed)
    for j in range(100):
        U,Vv,S=[rng.randrange(3,p) for _ in range(3)]
        H=evpoly(g,p,U,Vv,S)
        if H.degree()!=g.degrees()[3]:continue
        for tr,ml in sorted(H.roots(),key=lambda x:int(x[0])):
            if ml!=1:continue
            sig=U,Vv,S,int(tr)
            if any(int(q(*sig))%p==0 for _,_,q in coord):continue
            def val(q,k0):return int(q(*sig))*pow(int(k0(*sig)),-1,p)%p
            A=[(val(z,d),val(w,d))for z,w,d in coord]
            if not fm.validate(A):continue
            assert not int(g(*sig))%p
            yield sig,A
def oldhit(E):
    a=eqtable(E,5)
    def at(t,r):return tuple(sorted(r if q==-1 else q for q in t))
    def wt(B):
        return [tuple(l.get(k,0) if k in B else int(a[at(u,k)]==a[at(v,k)]) for k in range(5))for _,_,l,u,v in fm.labels(B)]
    return wt
def rows(A,E,trace=False):
    WT=oldhit(E);res={};inf=None
    for b in C(range(5),4):
        a=[A[i]for i in b]
        if not fm.good(a):continue
        rr=fm.make(a)
        try:h=fm.checkrow(rr)
        except AssertionError:continue
        inf=h if inf is None else tuple(q.gcd(r)for q,r in zip(inf,h))
        fs={};ww={}
        for l,(wt,f,(ty,_,_,u,_)) in enumerate(zip(WT(b),rr,fm.labels(b))):
            if ty in ('O','M'):
                hit=[k for k in set(range(5))-set(b)if wt[k]]
                if hit and ty=='M':continue
                if hit:
                    f=Mark(A[hit[0]],Z,A[u[1]],A[u[2]])
                    if f.degrees()[1]!=2:return {},()
                    wt=[int(r in u) for r in range(5)]
            fs[l]=f;ww[l]=wt
        res[b]=(fs,ww)
    return res,(tuple(a.degree() for a in inf) if inf is not None else ())
def bound(A,R,W,trace=False):
    # Sum contributions from each seed after removing mandatory intersections at all old points.
    F,U=R[W];rec={}
    S=[nmod_poly([-proj(a),1],p)for a in A]
    for l,f in F.items():
        H=nmod_poly([],p)
        rows2=[]
        for B,(Q,Vs)in R.items():
            if B==W:continue
            prodres=nmod_poly([1],p)
            for j,g in Q.items():
                q=aspoly(f.resultant(g,1))
                if not q:
                    prodres=q;break
                for e,u,v in zip(S,U[l],Vs[j]):
                    if u*v:
                        q,rem=divmod(q,e**(u*v))
                        assert not rem
                prodres*=q
            rows2.append((list(Q.values()),None))
            H=H.gcd(prodres)
            if H.degree()==0:break
        if H.degree()>0:
            for h,mul in H.roots():
                if not fm.fibre(f,rows2,int(h)).degree():H=H//nmod_poly([-int(h),1],p)**mul
        if H.degree()!=0:
            if trace:print(W,l,fm.labels(W)[l][0],H.degree(),[(next((b for b,a in enumerate(A) if proj(a)==int(r)),int(r)),m0)for r,m0 in H.roots()]if H else [])
            rec[l]=H.degree()
    return rec
def run(trace=False):
    ct=Counter()
    for n,P in enumerate(bars):
        a,gs=extra(n)
        assert not a
        for i,(g,r)in enumerate(gs):
            assert g.degrees()[3]>0
            E=labels(P)+tuple(r)
            best=None
            for sig,A in samples(n,g,r):
                assert all(fm.RR(*(A[j]for j in x))==fm.RR(*(A[j]for j in y)) for x,y in E)
                R,inf=rows(A,E)
                for W in R:
                    if inf!=(0,0,0):break
                    h=bound(A,R,W,trace)
                    d=sum(max(k,1000 if k<0 else 0)for k in h.values())
                    if best==None or d<best[0]:best=(d,W,h)
                    if d<=7:break
                break
            print(n,i,sig,'labels',r,'inf',inf,'best',best,flush=True)
            ct['ok' if best and best[0]<=7 else 'bad']+=1
    print(ct)
if __name__=='__main__':run('--trace'in sys.argv)
