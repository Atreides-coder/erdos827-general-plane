"""Exact rational controls for the six-reading reduction. No external packages.
All derivatives are evaluated as coefficients of first-order polynomials
(pre-truncation degree <= 10) via exact interpolation on 11 integers.
"""
from fractions import Fraction as F
from math import comb, prod
from itertools import combinations as choose
from collections import Counter
from Erdos827PairedPlanes import recover
from Erdos827LiftedRows import det

if not __debug__:
    raise SystemExit("Run without -O")

I = tuple(range(5))
pairs = list(choose(I, 2))
triples = list(choose(I, 3))

def pair(i,j):
    return (min(i,j),max(i,j))

def comp(t):
    return tuple(i for i in I if i not in t)

def forms(c, inverse=False):
    L = {}
    for u,v in pairs:
        a,b,f = comp((u,v))
        seq = a,b,f,u,v
        s = (-1)**sum(i>j for i,j in choose(seq,2))
        def value(x,y):
            return c[pair(x,y)]
        L[u,v] = s*((value(b,u)-value(a,u))*(value(f,v)-value(a,v))
                  - (value(f,u)-value(a,u))*(value(b,v)-value(a,v)))
    G = {e:prod(L[k] for k in choose(comp(e),2)) for e in pairs}
    E = sum(L[e]*G[e]*c[e] for e in pairs)
    out = [E]
    for t in triples:
        r,s = comp(t)
        x,y,z = [c[tuple(j for j in t if j!=i)]*L[pair(i,r)]*L[pair(i,s)] for i in t]
        out.append((x-y-z)**2-4*y*z)
    if not inverse:
        return out
    def l(i,j):
        return 0 if i==j else L[pair(i,j)]
    delta = det([[l(i,j) for i in I[:-1]] for j in I[:-1]])
    assert delta<0 and all(L.values())
    B = {(i,j):sum(l(i,u)*G[pair(u,v)]*c[pair(u,v)]*l(v,j)
                  for u in I for v in I if u!=v) for i,j in pairs}
    return {e:F(delta*L[e],2*B[e]) for e in pairs}

def derivatives(c):
    # derivative at zero of the Lagrange interpolation on 0..10
    assert not any(forms(c))
    cols=[]
    for e in pairs:
        v=[0]*11
        for i in range(1,11):
            a=forms({**c,e:c[e]+i})
            v=[x+F((-1)**(i-1)*comb(10,i),i)*y for x,y in zip(v,a)]
        cols.append(v)
    return list(zip(*cols))

def pivots(rows):
    # Input row indices, in order, and corresponding pivot columns.
    p = {}
    for i,row in enumerate(rows):
        r = list(map(F,row))
        for k,(_,s) in p.items():
            r = [x-r[k]*y for x,y in zip(r,s)]
        if any(r):
            k = next(j for j,x in enumerate(r) if x)
            p[k]=i,[x/r[k] for x in r]
    return [v[0] for v in p.values()],list(p)

def table(A):
    V=range(len(A))
    def minor(t,f):
        return det([[1,x,y]+f(x,y) for i in t for x,y in [A[i]]])
    d={(i,j):F(sum((x-y)**2 for x,y in zip(A[i],A[j]))) for i,j in choose(V,2)}
    q={t:4*minor(t,lambda x,y:[])**2/prod(d[e] for e in choose(t,2))
       for t in choose(V,3)}
    assert min(q.values())>0
    assert all(minor(t,lambda x,y:[x*x+y*y]) for t in choose(V,4))
    return d,q,lambda t: minor(t,lambda x,y:[x*x-y*y,2*x*y])

def label(t):
    return ''.join(map(str,t))

def five(A,title):
    d,q,rank5=table(A)
    assert rank5(I)
    c={e:q[comp(e)]/4 for e in pairs}
    assert forms(c,True)=={e:d[e] for e in pairs}
    J=derivatives(c)
    assert len(pivots(J)[0])==3
    hits=[(i,j) for i,j in choose(range(10),2) if c[pairs[i]]==c[pairs[j]]]
    assert hits
    marks={}
    for i,j in hits:
        diff=[int(k==i)-int(k==j) for k in range(10)]
        a,b=map(comp,(pairs[i],pairs[j]))
        if len(set(a)&set(b))==2:
            marks.setdefault(tuple(sorted(set(a+b))),diff)
        assert len(pivots([diff]+J)[0])==4
    for r,s in choose(marks.values(),2):
        assert len(pivots([r,s]+J)[0])==5
    i,j=hits[0]
    diff=[int(k==i)-int(k==j) for k in range(10)]
    rows,cols=pivots([diff]+J)
    assert rows[:2]==[0,1]
    active=[label(triples[r-2]) for r in rows[2:]]
    print(title,"q rank constraints 3; ties",len(hits),"marks",len(marks),
          "tie",label(comp(pairs[i])),label(comp(pairs[j])),
          "F",active,"measure",[label(comp(pairs[k])) for k in range(10) if k not in cols])
    return d,q

def hit_counts(q,K):
    hit={(p,t) for t,v in q.items() if K&set(t)
         for u,w in q.items() if w==v and set(t)&set(u) for p in K & (set(u)-set(t))}
    return tuple(sum(len(set(t)&K)+1==k for p,t in hit) for k in (2,3,4))

def all_charts(A,d,q):
    _,_,V5=table(A)
    counts=Counter()
    for W in choose(range(13),5):
        if not V5(W):
            counts["off"]+=1
            continue
        def relabel(t):
            return tuple(W[j] for j in t)
        c={e:q[relabel(comp(e))]/4 for e in pairs}
        assert forms(c,True)=={e:d[relabel(e)] for e in pairs}
        J=derivatives(c)
        assert len(pivots(J)[0])==3
        hits=[(i,j) for i,j in choose(range(10),2) if c[pairs[i]]==c[pairs[j]]]
        for i,j in hits:
            diff=[int(k==i)-int(k==j) for k in range(10)]
            assert len(pivots([diff]+J)[0])==4
        counts["bad" if hits else "good"]+=1
    assert counts==dict(off=792,bad=255,good=240)
    print("Every V-full chart: inverse, differential rank and tie tests OK",dict(counts))

def control():
    A=[(t,F(1,t)) for n in range(2,8) for t in (n,-n)]
    A.insert(4,(3,7))
    d,q=five(A,"13 points")
    J=list(range(7))
    K=set(range(7,13))
    md={e:v for e,v in d.items() if e[0] in J}
    mq={t:v for t,v in q.items() if t[1] in J}
    d2,q2=recover(J,sorted(K),md,mq)
    assert (d2,q2)==(d,q)
    def good(w):
        return len({q2[t] for t in choose(w,3)})==10
    assert not any(good(w) for x in range(5,13) for w in choose(I+(x,),5))
    rainbow=Counter(len(set(w)&K) for w in choose(range(13),5) if good(w))
    hits=hit_counts(q2,K)
    assert hits==(90,144,36)
    assert rainbow=={1:48,2:240,3:144}
    print("GP; all 8 individual five-anchor extensions pass. Dual-end missing 125: 0 discrepancies")
    print("z2,z3,z4",hits,"total",sum(hits))
    print("rainbow by number of extra points",tuple(rainbow[i] for i in range(6)))
    print("all 1287 tested; rainbow",sum(rainbow.values()),"bad",1287-sum(rainbow.values()))
    universe={(p,frozenset(t)) for t,v in q2.items() for u,w in q2.items()
              if w==v and set(t)&set(u) for p in set(u)-set(t)}
    per_partition=[sum(p in U and not t.isdisjoint(U) for p,t in universe)
                   for U in map(set,choose(range(13),6))]
    print("1716 partitions: min and max hit counts",min(per_partition),max(per_partition))
    assert len(per_partition)==1716 and min(per_partition)>=63
    all_charts(A,d2,q2)
    # Reorder the same thirteen points to make the five anchors free of
    # parallelograms. A separate test, not an example passing the eight tests.
    B=[A[j] for j in (0,1,2,4,5)]
    five(B,"one marked support")
    O=[(0,0),(8,0),(2,4),(2,3),(-14,37)]
    assert not table(O)[2](I)
    print("orthocentric quadruple: V rank<5 (off chart)")
    five([(0,0),(1,0),(2,3),(2,-3),(F(-5,13),F(12,13))],"two marked supports")
    # Two unit circles through zero. Rational points on centers (1,0),(0,1).
    five([(0,0),(2,0),(F(1,5),F(3,5)),(0,2),(F(-5,13),F(1,13))],"common vertex")
if __name__=="__main__":
    control()

