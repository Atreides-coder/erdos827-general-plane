"""Project outsider pairs about T+D, T independently marked twice more.
Peel rows supplied by T and by single-person marks. All T extensions used here are generic."""
from Erdos827FourStar import *
from math import prod
def ov(u,k=6):return Counter((min(g.degree(),k),min(n,6))for g,n in u.factor()[1])if u else None
@cache
def getgraph(seed,r,h):
    Q,co,G=peeled(seed,r,h)
    xy=[(t,V)for t,V in Q.items()]
    if len(Q)!=3 and r!=h:raise Exception((r,h))
    return Q,co,G
def direction(F):
    f,g=F.degrees()
    if not g:return aspoly(F)
    return None
def projraw(rr,V,split=False,diagnose=False):
    T=[row for K,row in rr.items()if K!=V]
    X=nmod_poly([1],p)
    for e,f in rr[V].items():
        if not f.degrees()[1]:
            X*=aspoly(f)**20;continue
        H=nmod_poly([],p)
        for row in T:
            a=nmod_poly([1],p)
            for g in row.values():
                b=aspoly(f.resultant(g,1))
                if not b:
                    a=b;break
                a*=b
            H=H.gcd(a)
            if H.degree()==0:break
        if not H:
            if diagnose:print('zero',e,[a for a,n in f.factor()[1]if not a.degrees()[0] or not a.degrees()[1]])
            return H
        X*=H
    return X
def rad(F):
    if not F:return F
    return sf(F)
def dirs0(seed,r,h,diag=False):
    rr,co,G=getgraph(seed,r,h)
    z=[projraw(rr,V,diagnose=diag) for V in rr]
    g=nmod_poly([],p)
    for a in z:g=g.gcd(a)
    if diag:
        print(r,h,[a.degree()for a in z],'gcd',g.degree(),flush=True)
    return g
def test():
    for r,h in pool0():
        if typeh(r,h):
            g=dirs0(0,r,h,True)
            if g:print('multiple',g.gcd(g.derivative()).degree(),ov(g.gcd(g.derivative())),flush=True)
def typeh(r,h):
    return r!=h and not (typ(r)[0] and typ(h)[0])
if __name__=='__main__':test()
