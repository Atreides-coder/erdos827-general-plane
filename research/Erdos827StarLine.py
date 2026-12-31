"""Low-base case. Every two of h,x,y are free over the same shape curve of 012."""
from Erdos827StarProfile import *
from functools import lru_cache
from time import perf_counter
bad0=u*v*(u-v)*(u-1)*(v-1)
def zap(g,b=bad0):
    if not g:return g
    return drop(g,b)
class Line:
    def __init__(self,i):
        self.i=i
        self.old=Exact(i)
        self.f=self.old.f
        self.fn={}
    def eq(self,e):
        if e in self.fn:return self.fn[e]
        # At actual T each parameter transcendental over T, hence safe to cut 0, orth, old values.
        g=self.old.poly(e)
        for j in (4,5):
            q=self.f[j-3]
            for tag,n in corrections(self.i,e,j).items():
                if tag!='inf':
                    f=axiskeys(q,j)[tag];g,rest=divmod(g,f**n);assert not rest
        g=zap(g)
        self.fn[e]=g
        return g
    @lru_cache(maxsize=500)
    def sample(self,e,a,b):
        g=self.eq(e)
        r=g.subs({'h':a,'x':b})
        if not r or r.degrees()[4]!=g.degrees()[4]:return
        # arbitrary content removals might invalidate exceptions, keep only safe factors
        return zap(r)
    @lru_cache(maxsize=500)
    def res(self,k,a,b):
        f,g=[self.sample(e,a,b)for e in k]
        if not f or not g:return Z0
        return f.resultant(g,4)
def speed(i):
    S=Line(i)
    for j in (0,140,375,405,865,881):
        if j>=len(trials(i)):continue
        E=trials(i)[j];k=tuple(E[:2]);tm=perf_counter();g=Z0
        print(i,j,show(E),flush=True)
        for a,b in ((2,3),(3,2),(-3,5)):
            p0=[S.sample(e,a,b)for e in k]
            ra=S.res(k,a,b)
            g=zap(ra) if not g else g.gcd(ra)
            print([q.degrees()if q else 0 for q in p0],ra.degrees()if ra else 0,len(ra),g.degrees()if g else None,round(perf_counter()-tm,3),flush=True)
        if g and len(g)<120:print(g.factor(),flush=True)
if __name__=='__main__':
    for i in map(int,sys.argv[1:]):speed(i)
