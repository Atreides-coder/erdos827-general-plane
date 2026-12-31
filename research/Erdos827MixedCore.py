"""Recheck the arithmetic and matching obstruction after removing small components.
Python >=3.10. See Erdos827-无八点连通四枚的全局覆盖代价.md for the hypotheses.
"""
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement, product, permutations
from Erdos827SparseRadius import canonical, translate, valid
if not __debug__:
    raise RuntimeError('Please keep assertions enabled')
D = 10**10
M = 1808960964811680
w = 113689808
L = F(1716*M, 7*504*120*D)
a, b = (F(i*w, 7*D) for i in [360,108])
assert a > F(1,2) and 732 < L < 734
assert F(1716*586795886035104,7*504*120*D) + F(16*441129095*193,D) > 374
print('L, a, b =', L, a, b)

# Check all ordered choices (p,k,s), with r the number used five times.
best = 0
for p in range(96):
    for k in range((286-3*p)//2 + 1):
        s = 286-3*p-2*k
        J = 2*p+k
        if 572+2*p < L:
            continue
        for r in range(s+1):
            q = 2*s+r//2
            if 4*J+q < L+a*r:
                continue
            assert p >= 81 and J >= 162
            best=max(best,q)
            if q >= 95:
                assert (p,k,s,r,q) in [(82,0,40,30,95),(82,0,40,32,96)]
assert best==96
print('p>=81, J>=162; before the star check, q<=',best)

# Check B,C,t constraints including the common intersection h of unmatched holes.
for C in range(191,1578):
    for t in range(min(2*C,1287)+1):
        B = 2*C-t
        if 9*C-t<1716 or (C>=193 and B<375):
            continue
        if t and 9*C-t < 1729-(5 if t==1 else 3 if t<=5 else 2):
            continue
        assert B>=375 and B+C>=569
print('B>=375, B+C>=569')

# A component here can be a subset of the full geometric component.
# Verify all used bounds even when extra intersections have not been selected.
def types():
    current = {(1,1,1)}
    limits = {}
    for k in range(1,9):
        assert len(current) == [1,1,2,4,9,22,2,0][k-1]
        nxt = set()
        for cols in current:
            T = translate(cols,k)
            if k >= 4:
                E = {(i,j) for i,j in combinations(range(k),2) if T[i]&T[j]}
                star = bool(set.intersection(*(set(t) for t in T)))
                limits[k,star] = max(limits.get((k,star),0),len(E))
                if not star and k in (4,6) and len(E)>=k+2*(k==6):
                    # Two edge-disjoint perfect matchings would form one k-cycle.
                    for p in permutations(range(1,k)):
                        walk=(0,)+p+(0,)
                        assert not all(tuple(sorted(ij)) in E for ij in zip(walk,walk[1:]))
            for n in range(max(1,len(cols)+3-13),4):
                for subset in set(combinations(cols,n)):
                    rest=list(cols)
                    for c in subset: rest.remove(c)
                    new=rest+[x | (1<<k) for x in subset]+[1<<k]*(3-n)
                    if valid(translate(new,k+1)[::-1]):
                        nxt.add(canonical(new,k+1))
        current=nxt
    return limits
cap=types()
print('max intersection pairs by (size,star)',sorted(cap.items()))
def check_alternative(K,lower):
    # Assume each uniquely witnessed pentad belongs to a matching in its component.
    # For each remaining pentad choose two of its witnessing components.
    # Try to avoid choosing two common pentads for a pair of stars.
    h=len(K)
    edges=list(combinations(range(h),2))
    for stars in product([False,True],repeat=h):
        if any((k,s) not in cap for k,s in zip(K,stars)):continue
        e=[cap[k,s] for k,s in zip(K,stars)]
        if sum(e)<2*lower-sum(k//2 for k in K):continue
        lim=[1 if stars[i] and stars[j] else min(K[i],K[j])//2 for i,j in edges]
        for x in product(*(range(v+1) for v in lim)):
            if sum(x)+sum(k//2 for k in K)<lower:continue
            upper=sum(x)
            for i,k in enumerate(K):
                g=[u for u,edge in zip(x,edges) if i in edge]
                u=min(k//2,e[i]-sum(g))
                if u<0:break
                if not stars[i] and k in (4,6) and max(g)==k//2 and sum(g)+k//2>=k+2*(k==6):
                    u=min(u,k//2-1)
                upper+=u
            else:
                assert upper<lower,(K,lower,stars,x,upper)
pending=[]
for h in range(1,11):
    lb=[]
    for K in combinations_with_replacement(range(4,8),h):
        n=sum(K)
        if n>43:continue
        total=sum(max(cap.get((k,s),0) for s in [True,False]) for k in K)
        overlap=sum(i//2 for i,j in combinations(K,2))
        m=286-n
        lower=max(n-1,734-8*m//3,375-4*m//3)
        if total<lower:continue
        unique=max(2*lower-total,lower-overlap)
        assert unique>=3
        lb.append(unique)
        if unique<=sum(k//2 for k in K):
            pending.append((K,lower))
            check_alternative(K,lower)
    print('components',h,'size lists',len(lb),'min unique',min(lb,default=None))
print('before matching check',pending)
assert len(pending)==8
print('No case avoids both alternatives.')
