"""Eliminate a second mover's real finite limit on H(T)."""
from Erdos827RayCenters import *
import Erdos827SameLines as sm
from itertools import permutations
from functools import reduce
@cache
def rows0():
    L=sm.rays()
    assert len(L)==552 and sum(1 for _ in sm.finite())==216
    return [sm.pairs(r)for r in L]
def prim(R):
    h=reduce(lambda x,y:x.gcd(y),R)
    return tuple(x//h for x in R)if h and not h.is_one()else R
def algebra(n,c):
    P=coords(n)
    a,b=sorted({0,1,2}-{c})
    idx=(a,b,c,3,4)
    E=dirs(n)
    K=prim(tuple(E[edge(a,c)][k]*E[edge(b,c)][k]for k in (0,1)))
    @cache
    def line(L):
        i,(j,k),q=L
        x,y,d=P[idx[i]]
        h,e=E[edge(idx[j],idx[k])]
        if q:h,e=K[0]*e,K[1]*h
        return prim((e*d,-h*d,h*y-e*x))
    @cache
    def other(L):
        # Other intersection of a line through an old H point with H.
        x,y,d=P[idx[L[0]]]
        a0,b0,c0=line(L)
        h,e=prim((-b0,a0))
        za,wa,da=P[a];zb,wb,db=P[b]
        mz=2*x*da*db-(za*db+zb*da)*d
        mw=2*y*da*db-(wa*db+wb*da)*d
        U=K[0]*mw*e-K[1]*mz*h
        Q=da*db*(K[1]*h*h-K[0]*e*e)
        return prim((x*Q+U*h,y*Q+U*e,d*Q))
    def form0(L):
        l,m,o=line(L[0])
        u0,v0,r=line(L[1])
        if L[0][0]<3:
            Z,W,D=other(L[0])
            return u0*Z+v0*W+r*D
        Z,W,D=prim((m*r-v0*o,o*u0-r*l,l*v0-u0*m))
        def A(k,p):
            return (Z,W)[k]*P[p][2]-P[p][k]*D
        return K[1]*A(0,a)*A(0,b)-K[0]*A(1,a)*A(1,b)
    return form0
def selectors(n,c,verb=False):
    f,units,*_=abc(n)
    form0=algebra(n,c)
    rows=rows0()
    no=set()
    hit=[]
    while rows:
        ct=Counter(L for x in rows for L in x if L not in no)
        if not ct:break
        L=max(sorted(ct),key=ct.get)
        z=form0(L)
        if not z or not z%f:no.add(L);continue
        rows=[r for r in rows if L not in r]
        hit.append((L,z))
    return hit,rows,no
def run():
    for n in (list(map(int,sys.argv[1:])) or range(len(PP))):
        for c in range(3):
            a,b,d=selectors(n,c)
            print('selection',n,c,len(a),len(b),len(d),'max len',max(len(g)for L,g in a),flush=True)
            if b:
                print('remain',b[0],flush=True)
@cache
def poolH(n):
    f,units,*_=abc(n)
    dones={str(g)for g,a in factors(n,'eb')}
    use={};forced=[]
    for c in range(3):
        good,bad,skips=selectors(n,c)
        assert not bad,(n,c,bad)
        for L,y in good:
            name=str((c,L))
            for g,l in y.factor()[1]:
                if str(g)in units or str(g)in dones or not any(g.degrees()[2:]):continue
                use.setdefault(str(g),(g,[]))[1].append(name)
    return forced,sorted(use.values(),key=lambda p0:str(p0[0]))
if __name__=='__main__':
    if '--test'in sys.argv:sys.argv.remove('--test');run()
    else:
        yr.pool=poolH;rp.pool=poolH
        rp.replay(list(map(int,sys.argv[1:])),minus=True,dynamic=True)
