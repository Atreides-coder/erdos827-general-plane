"""Finite nonold real limit on H(T). A line token is (old vertex, old edge, reflected)."""
from Erdos827SameMasks import *
def allrays(P,D,J):
    def options(g,E):
        e=E[0]
        for R in (0,1):
            a=tuple((i,e,R^k)for k,i in enumerate(g))
            if any(i in f and not s for i,f,s in a):continue
            # for E=02=12 the reflected value swaps the ray labels
            yield a
    for gs in product(*(options(g,e)for g,e in J)):
        yield tuple((e[0],e,0)for e in P)+sum(gs,())
def pairs(L):
    return {tuple(sorted((x,y)))for x,y in C(L,2) if x[0]!=y[0] and {x[0],y[0]}!={0,1}}
def canonical(x):
    return min(tuple(sorted((g[i],edge(g[e[0]],g[e[1]]),s)for i,e,s in x))for g in ((a,1-a,2,b,7-b) for a in (0,1)for b in (3,4)))
def rays():
    return [L for x in finite()for L in allrays(*x)]
def choose(N,canon=lambda x:x,lim=None):
    opt=[]
    rows=[{canon(k)for k in pairs(L)}for L in N]
    assert all(rows)
    while rows:
        ct=Counter(t for a in rows for t in a)
        k=max(sorted(ct),key=ct.get)
        opt.append(k)
        rows=[r for r in rows if k not in r]
    return opt
def run():
    R=rays()
    print(len(R))
    s=choose(R,canonical)
    print('canon',len(s),s)
    s=choose(R)
    print('all',len(s),s)
if __name__=='__main__':run()
