"""Prove generic obstruction for any base triangle of transcendence degree one.
Exact necessary resultants in u,v at convenient values of h,x.
No use of a field sample to discard a parameter curve."""
from Erdos827StarLow import *
from math import inf
import json
from pathlib import Path
def forb(i):
    bad=bad0
    for q in FR[i]:
        if q>=3:
            a,b=obs(q-3,0)
            bad*=ABC[a]+ABC[b] # diameter forbids mirror
    if i==0:
        bad*=u-v*v # separately check isosceles
    return bad
def hits(g0,i,k):
    if not g0:return False
    return g0.is_constant()
def val(f,j,r):
    if r is None:return coefficients(f,j)[-1]
    if isinstance(r,int):return f.subs({j:r})
    B=list(ctx.gens());B[j]=r
    return f.compose(*B)
samples=((0,None),(None,0),(1,0),(0,1),(-1,0),(0,-1),(None,1),(1,None),(None,-1),(-1,None),
 (1,-1),(-1,1),(1,1),(-1,-1),(0,0),(None,None),
 (2,0),(0,2),(None,2),(2,None),(-1,2),(1,2),(2,-1),(2,1),
 (2,3),(-5,7),(3,4),(4,-3))
class Tight(Line):
    def __init__(self,i):
        super().__init__(i)
        self.bad=forb(i)
        self.mini={};self.pos={}
        self.xx={}
        self.d={}
        self.total=0
        self.seen=set()
    def raw(self,e):
        if e not in self.mini:
            q=self.f[0]
            g=self.eq(e)
            assert g
            for f in [h,h-sames(q),*prep(q,0)[1].values()]:
                assert f.degrees()[2]==1
                g=drop(g,f)
            g=zap(g,self.bad)
            self.mini[e]=g;self.d[e]=g.degrees()[4]
            assert self.d[e]>0
        return self.mini[e]
    def at(self,e,a,b):
        z=e,a,b
        if z not in self.pos:
            g=self.raw(e)
            A=e,a
            if A not in self.xx:self.xx[A]=val(g,2,a)
            g=self.xx[A]
            if not g:r=Z0
            elif b is None and g.degrees()[3]!=self.raw(e).degrees()[3]:r=Z0
            else:r=zap(val(g,3,b),self.bad)
            self.pos[z]=r
        return self.pos[z]
    def cost(self,k,z):
        f,g=[self.at(e,*samples[z])for e in k]
        if not (f and g):return inf
        d,s=f.degrees()[4],g.degrees()[4]
        if d<self.d[k[0]]and s<self.d[k[1]]:return inf
        a,b=[u0*s+v0*d for u0,v0 in zip(f.degrees(),g.degrees())][:2]
        return (a+1)*(b+1)*(d+s+1)+(len(f)+len(g))
    def exact(self,k,z):
        f,g=[self.at(e,*samples[z])for e in k];assert f and g
        df,dg=f.degrees()[4],g.degrees()[4]
        a,b=self.d[k[0]]-df,self.d[k[1]]-dg
        assert a==0 or b==0
        self.total+=1
        # Multiplicity of an infinity contribution is irrelevant for support.
        r=f.resultant(g,4)
        if not r:return Z0
        if a:r*=coefficients(g,4)[-1]
        if b:r*=coefficients(f,4)[-1]
        return zap(r,self.bad)
    def choices(self,E,start=0,lim=24):
        for k in C(sorted(E),2):
            for z in range(start,lim):
                A=self.cost(k,z)
                if A!=inf:yield A,k,z
def bench(i):
    t0=perf_counter();D=Tight(i);L=samplelist(i)
    used=Counter()
    for j in L:
        E=trials(i)[j]
        A=sorted(D.choices(E))
        for k,z in [(k,z)for w,k,z in A[:12]]:used[k,z]+=1
    print(i,len(L),len(used),sum(k>1 for k in used.values()),round(perf_counter()-t0,2),flush=True)
    for j in (0,140,375,405,865,881):
        if j>=len(trials(i)):continue
        E=trials(i)[j];tm=perf_counter()
        print(i,j,show(E),flush=True);G=Z0
        for w,k,z in sorted(D.choices(E))[:15]:
            r=D.exact(k,z)
            if not r:continue
            G=G.gcd(r)
            print(z,w,r.degrees()[:2],G.degrees()[:2],round(perf_counter()-tm,3),flush=True)
            if G.is_constant():break
        if G and not G.is_constant() and len(G)<250:print(G.factor(),flush=True)
if __name__=='__main__':
    for i in map(int,sys.argv[1:]):bench(i)
