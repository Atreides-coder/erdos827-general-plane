"""Exact non-identity test for all three-record overlaps. Standard Python only."""
from itertools import product,combinations_with_replacement
from random import Random
from math import comb
from collections import Counter

if not __debug__: raise RuntimeError('keep assertions enabled')
# A record attached to a chord bz, oriented b -> z, comes from either
# an active arm (P center z, extra d=t) or a passive arm (leaf z,
# P center t). In both cases t is the third vertex of the leaf bzt.
# Items b,z are 0 and 1 in some order. Label t_i is i+2.
# Every c,e mark can coincide with earlier labels except local exceptions.
def shapes(types):
    old=[]
    def visit(i,m):
        if i==3:
            yield tuple(old)
            return
        sign,active=types[i]
        b,z=(0,1) if sign==1 else (1,0)
        t=i+2
        for c in range(2,m+2):
            if c==t:continue
            n=max(c,m)
            for e in (range(2,n+2) if active else (t,)):
                if e==c or (active and e==t):continue
                # The two triangles containing b are the leaf bzt and
                # the central triangle with apex z (active) or t (passive).
                # Active records determine the remaining leaf zce too.
                tri={frozenset((b,z,t)),frozenset((b,z if active else t,c))}
                if active:tri.add(frozenset((z,c,e)))
                if any(tri & L[-1] for L in old):continue
                old.append((sign,b,t,c,e,tri))
                yield from visit(i+1,max(n,e))
                old.pop()
    return visit(0,4)

def evaluate(P,rows):
    # Homogeneous circumcenter of 0, p_t-p_b, p_e-p_c.
    X=[]
    for sign,b,t,c,e,_ in rows:
        x,y=P[t][0]-P[b][0],P[t][1]-P[b][1]
        u,v=P[e][0]-P[c][0],P[e][1]-P[c][1]
        q=2*(x*v-y*u)
        if not q:return False
        A=x*x+y*y; B=u*u+v*v
        X.append((A*v-B*y,B*x-A*u,sign*q))
    (a,b,c),(d,e,f),(g,h,i)=X
    return a*(e*i-f*h)+b*(f*g-d*i)+c*(d*h-e*g)!=0

def main():
    rng=Random(827)
    pts=[[(rng.randrange(10007),rng.randrange(10007)) for _ in range(11)] for i in range(5)]
    total=Counter()
    for types in combinations_with_replacement(product((-1,1),(0,1)),3):
        cnt=Counter()
        for rows in shapes(types):
            idx=next((i for i,P in enumerate(pts) if evaluate(P,rows)),None)
            cnt[idx]+=1
            if idx is None and cnt[idx]<=2:print('unresolved',rows)
        print(' '.join( ('+' if s==1 else '-')+('A' if a else 'B') for s,a in types),dict(cnt))
        total.update(cnt)
    print('total',dict(total))
    assert total[None]==0 and sum(total.values())==1492
    for t in range(6):
        n=13-t
        cap=comb(t,2)*n+comb(t,3)+t*n//2+n*(n-1)
        print('targets',t,'leaf cap',cap,'refinement needed',max(0,cap-161))
        if t<5:assert cap<162
        else:assert cap-162+5<comb(t,3)
    for m in range(12):
        assert comb(m,3)>=6*m-20
        assert comb(m,3)>=m-2
if __name__=='__main__':main()
