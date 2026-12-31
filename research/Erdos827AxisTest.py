"""Necessary congruences for four triples on six double axes, measured modulo pi."""
from itertools import combinations,combinations_with_replacement
from functools import cache
from collections import Counter
from flint import fmpz_mat
if not __debug__:raise SystemExit('enable assertions')

def test(m):
    # axes 0,1;2,3;... are the exactly m perpendicular pairs. Last entry = 1/2.
    d=6-m
    root=lambda i: i//2 if i<2*m else i-m
    ax=[tuple(int(root(i)==j) for j in range(1,d))+(int(i<2*m and i%2),)
        for i in range(6)]
    def minus(a,b):return tuple(x-y for x,y in zip(a,b))
    def add(a,b):return tuple(x+y for x,y in zip(a,b))
    one=(0,)*(d-1)+(1,)
    taboo={one}
    for i,j in combinations(range(6),2):
        z=minus(ax[i],ax[j])
        taboo.add(z)
        if root(i)!=root(j):taboo.add(add(z,one))
    @cache
    def extend(M,z):
        matrix=fmpz_mat(list(M)+[z])
        reduced,U=matrix.hnf(transform=True)
        # Only integral row combinations are used. No division in the circle group.
        assert U*matrix==reduced
        N=tuple(tuple(map(int,r)) for r in reduced.tolist() if any(r))
        if N!=M and not ok(N):return None
        return N
    @cache
    def ok(N):
        for z in taboo:
            w=z
            for r in N:
                j=next(i for i,v in enumerate(r) if v)
                if w[j]%r[j]:break
                w=minus(w,[a*(w[j]//r[j]) for a in r])
            if not any(w):return False
        return True
    triples=list(combinations(range(6),3))
    def walk(M,tags,names,used):
        if not tags:
            yield M,names
            return
        a=tags[0]
        for j in range(6):
            if used[j]==2:continue
            n=extend(M,minus(a,ax[j]))
            if n is None:continue
            row=names+[j]
            if len(row)%3==0:
                S=sorted(row[-3:])
                if any(sorted(row[t:t+3])==S for t in range(0,len(row)-3,3)):continue
            used[j]+=1
            yield from walk(n,tags[1:],row,used)
            used[j]-=1
    count=0
    tot=0
    for B in combinations_with_replacement(triples,4):
        if Counter(sum(B,()))!=Counter({i:2 for i in range(6)}):continue
        count+=1
        imgs=[minus(add(ax[i],ax[j]),ax[k]) for t in B for k in t
              for i,j in [sorted(set(t)-{k})]]
        for r,names in walk((add(one,one),),imgs,[],[0]*6):
            if tot<4:print(m,B,r,names)
            tot+=1
    assert count==85 and tot==0
    print('perpendicular pairs',m,'covers',count,'survivors',tot)
for m in (3,2,1):test(m)
