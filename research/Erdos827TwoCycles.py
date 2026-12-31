from itertools import combinations as C, permutations as perm, product as prod
V=tuple(range(8))
def pairs(S):
 if not S:yield ();return
 for j in S[1:]:
    for rest in pairs(tuple(k for k in S[1:] if k!=j)):yield ((S[0],j),)+rest
def diagrams():
 for m in pairs(V):
    for c in pairs((0,1,2,3)):
        g=tuple(sorted(tuple(sorted((u,v))) for p,q in c for u in m[p] for v in m[q]))
        if all(i//2!=j//2 for i,j in g):yield g
W=[set(2*i+a for i,a in enumerate(s))for s in prod(range(2),repeat=4)]
hits={e:sum(1<<k for k,w in enumerate(W)if set(e)<=w) for e in C(V,3)}
def labels(g):
 def go(j,taken,used,h):
    if j==len(g):
        yield tuple(h);return
    b,c=g[j]
    for a in V:
        if a//2 in (b//2,c//2):continue
        t=hits[tuple(sorted((a,b,c)))]
        if taken&t or (a,b) in used or (a,c) in used:continue
        yield from go(j+1,taken|t,used|{(a,b),(a,c)},h+[(a,b,c)])
 yield from go(0,0,set(),[])
