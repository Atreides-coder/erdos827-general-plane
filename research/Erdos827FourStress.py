"""Integer coefficient identity for the four point stress determinant."""
from collections import defaultdict
from itertools import combinations
if not __debug__:
    raise SystemExit('Run without -O')

def plus(*polys):
    out = defaultdict(int)
    for p in polys:
        for m, c in p.items():
            out[m] += c
    return {m: c for m, c in out.items() if c}

def scale(p,c):
    return {m:c*d for m,d in p.items() if d*c}

def neg(p):
    return scale(p,-1)

one = {():1}
def mul(*polys):
    p = one
    for q in polys:
        z = defaultdict(int)
        for m, a in p.items():
            for n, b in q.items():
                z[tuple(sorted(m+n))] += a*b
        p = {m:c for m,c in z.items() if c}
    return p

def sub(a,b):
    return plus(a,neg(b))

def det(M):
    # Build the exterior product of rows by successive expansion.
    F = {0:one}
    for row in M:
        G = {}
        for mask, p in F.items():
            for j,q in enumerate(row):
                if not q or mask & (1<<j):
                    continue
                nxt = mask | (1<<j)
                coeff = (-1)**(mask>>(j+1)).bit_count()
                G[nxt] = plus(G.get(nxt,{}),scale(mul(p,q),coeff))
        F = G
    return F[(1<<len(M))-1]

def cmul(a,b):
    x,y = a
    u,v = b
    return sub(mul(x,u),mul(y,v)),plus(mul(x,v),mul(y,u))

V = tuple(range(4))
E = tuple(combinations(V,2))
Z = [({(2*i,):1},{(2*i+1,):1}) for i in V]
sq = [plus(mul(x,x),mul(y,y)) for x,y in Z]
C = det([[one,*Z[i],sq[i]] for i in V])
H = det([[*p,*cmul(p,p)] for p in Z])
edge = {}
for i,j in E:
    diff = [sub(a,b) for a,b in zip(Z[i],Z[j])]
    edge[i,j] = cmul(cmul(Z[i],Z[j]),diff)
M = [[scale(edge[i,j][k], (i==a)-(j==a)) for i,j in E]
     for a in range(3) for k in range(2)]
left = det(M)
right = mul(*sq,C,H)
assert left and left == right
assert all(len(m)==18 for m in left)
print('stress determinant nonzero terms:',len(left))
print('degree:',18,'difference terms:',len(sub(left,right)))
