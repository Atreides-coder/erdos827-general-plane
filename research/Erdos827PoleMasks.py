"""Exact set covers on one moving rectangular hyperbola and one other support."""
from Erdos827MovingExtra import *
from itertools import chain
from functools import reduce
from operator import or_
T=(0,1,2)
vs=tuple(C(range(5),3))
ALL=(1<<10)-1
def mask(Vs):return reduce(or_,(1<<vs.index(v)for v in Vs),0)
def group(ms):return reduce(or_,ms,0)
@cache
def allof(S):
    return mask(v for v in vs if set(S)<=set(v))
def hit(*a):return allof(tuple(sorted(set(a))))
def at(s):return [v for i,v in enumerate(vs)if s>>i&1]
@cache
def table(n):return eqtable(marks(PP[n]),5)
@cache
def tracks(n):
    E=table(n)
    # H is (antipodal pair, remaining anchors on H)
    # C is (chord, target radius)
    H=[(ab,tuple(sorted(set(T)-set(ab)))) for ab in C(T,2)]
    H+=[(ab,(3,4))for ab,e in zip(PP[n],base0(PP[n]))if e==(3,4)]
    common={E[t]for t in C(T+(3,),3)}&{E[t]for t in C(T+(4,),3)}
    Circ=[]
    for e in C(T,2):
        for r in sorted(common):
            labs=[tri(*e,i)for i in sorted(V-set(e)) if E[tri(*e,i)]==r]
            if len(labs)<2:Circ.append((e,r))
    return H,Circ
def arows(H):
    return mask(tri(*H[0],a)for a in H[1])
def brows(n,D):
    e,r=D; E=table(n)
    return mask(t for t in vs if E[t]==r and set(e)<=set(t))
def auto(n,H,D):return arows(H)|brows(n,D)
@cache
def same(H):
    g={e:[e]for e in C(range(5),2)}
    for k in H[1]:
        a,b=(tuple(sorted([j,k]))for j in H[0])
        g[a]=g[b]=sorted([a,b])
    return tuple(sorted(set(map(tuple,g.values()))))
def on(H):return set(H[0]+H[1])
def options(n,D,i,free=True):
    # covers for c_i equal a constant (cannot equal a constant when i on circle at a finite limit)
    e,r=D; E=table(n)
    yield 'skip',0
    for c in sorted(set(E.values())):
        cover=group(hit(*v) for v in vs if i in v and E[v]==c)
        if c==r:cover|=hit(*e,i)
        if cover and (free or i not in e):yield ('q',c),cover
    for b in C(range(5),2):
        if b!=e:yield ('b',b),hit(i,*b)
def anchor_loss(X,T0,a):
    good=[]
    for v in vs:
        if a in v or hit(*v)&T0:continue
        if any(set(z)<=set(v+(a,))for z in at(arows(X))):continue
        good.append(v)
    return len(good)
def minus_anchor(n,H,Y,other=False):
    auto0=arows(H)|(arows(Y) if other else brows(n,Y))
    return min(anchor_loss(H,auto0,i) for i in (on(Y) if other else Y[0]))
def samples():
    for n in old:
        h,c=tracks(n)
        for x,y in product(h,c):yield n,x,y
def infinity():
    cnt=Counter()
    for n,X,D in samples():
        a=auto(n,X,D)
        cnt['HC']+=1
        assert minus_anchor(n,X,D)
        assert (a.bit_count()<=3)
        e,r=D
        for i,j in C(range(5),2):
            for (u,q),(v,w) in product(options(n,D,i,False),options(n,D,j,False)):
                if u==v:continue
                cnt['two']+=1
                assert a|q|w!=ALL,(n,X,D,i,j,u,v,at(a))
    for n in old:
        H=tracks(n)[0]
        for x,y in product(H,H):
            cnt['HH']+=1
            assert minus_anchor(n,x,y,True),(n,x,y)
    return cnt
if __name__=='__main__':print(infinity())
