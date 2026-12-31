"""Independent finite checks. Standard library only, assertions required."""
from itertools import combinations as choose, permutations
from collections import Counter
from fractions import Fraction
from math import comb
if not __debug__:
    raise RuntimeError('assertions required')

def vec(a,b):
    return tuple(y-x for x,y in zip(a,b))
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def det(a,b):return a[0]*b[1]-a[1]*b[0]
def norm(a):return dot(a,a)
def circle(a,b,c,d):
    p,q,r=[vec(a,x) for x in [b,c,d]]
    return det(p,q)*norm(r)-det(p,r)*norm(q)+det(q,r)*norm(p)
def rad(a,b,c):
    p,q=vec(a,b),vec(a,c)
    return Fraction(norm(p)*norm(q)*norm(vec(b,c)),4*det(p,q)**2)
def mixed():
    P=[(0,0),(-3,-1),(-1,0),(-3,-3),(0,1)]
    assert all(det(vec(a,b),vec(a,c)) for a,b,c in choose(P,3))
    C=[circle(*t) for t in choose(P,4)]
    assert all(C)
    R={''.join(t):rad(*(P[ord(x)-65] for x in t)) for t in choose('ABCDE',3)}
    assert [(a,b) for a,b in choose(R,2) if R[a]==R[b]]==[('ABC','ADE')]
    v=[vec(P[0],x) for x in P[1:]]
    (x,y),(z,w)=[(dot(a,b),det(a,b)) for a,b in [v[:2],v[2:]]]
    assert y*z+x*w and y*z-x*w
    print('circle determinants',C,'angle (dot,det)',(x,y),(z,w))
    print('squared radii',*[k+'='+str(v) for k,v in R.items()])

def canon(rows):
    # Permute four triples and sort incidence columns instead of permuting vertices.
    return min(tuple(sorted(sum(1<<i for i,t in enumerate(order) if j in t)
                for j in set.union(*rows))) for order in permutations(rows))

def tree(rows):
    E=[(x,y) for x,y in choose(range(4),2) if len(rows[x]&rows[y])==2]
    for edges in choose(E,3):
        if len({tuple(sorted(rows[x]|rows[y])) for x,y in edges})<3:continue
        reach={0}
        for _ in range(3):
            for i,j in edges:
                if i in reach or j in reach:reach.update((i,j))
        if len(reach)==4:return True
    return False
def four():
    reps=['014 024 134 234','013 024 134 234','034 135 245 345',
          '025 135 245 345','024 135 245 345']
    want={canon([set(map(int,t)) for t in row.split()]):row for row in reps}
    assert len(want)==5
    seen=Counter()
    for n in range(4,7):
        for rows in choose([set(t) for t in choose(range(n),3)],4):
            if len(set.union(*rows))<n:continue
            if any(len(set.intersection(*group))==2 for group in choose(rows,3)):continue
            if tree(rows):seen[canon(rows)]+=1
    assert seen.keys()==want.keys(),seen
    for x in want:print('tree',want[x],'labelled',seen[x])
def cost():
    # This only checks the last integer implications, conditional on
    # the geometric and covering lemmas in Sections 3 and 4.
    rows=[]
    for m in range(96):
        for k in range((286-3*m)//2+1):
            s=286-3*m-2*k
            J=2*m+k
            qbound=max(2*l+comb(s-l,2) for l in range(1+min(k,s)))
            for q in range(min(qbound,5)+1):
                floor={0:1716,1:1724}.get(q,1725)
                if 9*J+8*q>=floor:
                    rows.append((q,J,m,k,s))
    assert rows==[(5,188,94,0,4)]
    print('no compact support, q<=5, (q,J,m,k,s):',rows)
if __name__=='__main__':
    mixed()
    four()
    cost()
