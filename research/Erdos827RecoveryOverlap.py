"""Two-colour and three-colour exact block certificates for recovery.
Only the standard library. The script checks local columns and arithmetic,
not the geometric construction or the imported global inequalities.
"""
from collections import Counter
from itertools import product
from math import comb

if not __debug__:
    raise SystemExit("Use ordinary Python with assertions enabled")


def blocks(counts):
    for P in (1, 0):
        tris = [(0, 1, 2), (0, 1, 3), (0, 2, 4)][:2+P]
        marks = [(0, 1, 2, 3), (0, 2, 1, 4)][:1+P]
        arrows = [(i, x, m) for m in marks for i in m[:2] for x in m[2:]]
        if P:
            arrows.extend((i, x, (0, 1, 2, 3, 4))
                          for i, x in [(1,0),(2,0),(3,0),(4,0),(3,1),(4,2)])
        assert len(set((i, x) for i, x, _ in arrows)) == len(arrows)
        for b in product(range(len(counts)), repeat=4+P):
            if any(b.count(i)>v for i,v in enumerate(counts)):
                continue
            def colour(m):
                return tuple(b[j] for j in m)
            yield P, [colour(m) for m in tris], [colour(m) for m in marks], [
                (b[i], b[x], colour(m)) for i,x,m in arrows]


def two():
    cnt = Counter()
    for P,T,M,A in blocks((11,2)):
        cnt[P] += 1
        j, l = (sum(sum(m)==i for m in M) for i in [0,1])
        t = sum(any(m) for m in T)
        n = sum(x==1 and sum(m)==1 for i,x,m in A)
        assert 44*n+15*t+72*P+87*(1-P) >= 36*j+117*l
    assert cnt=={0:11,1:16}
    best = 10**9
    for p in range(81,96):
        for k in range((286-3*p)//2+1):
            s=286-3*p-2*k
            q=5*s//2
            if p==81:
                q=min(q,2*s+4)
            best=min(best,9075-72*p-87*k-18*q)
    assert best==1368>44*31
    print("pair: %d P, %d K, 44 N >= %d, N >= 32" % (cnt[1],cnt[0],best))


def three():
    cnt=Counter()
    for P,T,M,A in blocks((9,1,3)):
        cnt[P]+=1
        def tri_cost(t):
            if 1 not in t:
                return 60 if t.count(2)<=1 else 0
            return [45,0,432][t.count(2)]
        v=sum(tri_cost(t) for t in T)
        # total incoming records avoiding each deletion separately
        v+=sum((224 if i==0 else 470)*(3-m.count(2)) for i,x,m in A if x==1)
        for m in M:
            a=int(1 in m)
            b=m.count(2)
            # number of one-X one-Y windows covered by the mark
            w={(0,1):1,(1,0):3,(1,1):7}.get((a,b),0)
            v-=36*w+18*(3-b)*(13 if a else 2)
        v+=-60*(4 if P else 2)+84*(15 if P else 10)
        assert v>=984*P,(v,T,M,A)
    for a in [0,1]:
        for b in range(4):
            v=-36*(a==b==1)-18*2*a*(3-b)-60+2*84
            assert v>=0
    bound=60*(84+108)+45*36+432*3+224*27+470*6-36*252-60*375+84*1430-18*1815
    assert bound==79182<984*81
    print("three deletions: %d P, %d K, 8 missing-window columns, 984 p <= %d < %d"
          % (cnt[1],cnt[0],bound,984*81))


if __name__=="__main__":
    two()
    three()
