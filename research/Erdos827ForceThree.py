"""Connected equal-radius supports through five faces. Standard library only."""
from itertools import combinations, permutations
from collections import Counter

assert __debug__
def faces(col,n):
    return [frozenset(p for p,b in enumerate(col) if b >> i & 1) for i in range(n)]

def data(F):
    M={a|b for a,b in combinations(F,2) if len(a|b)==4}
    Z={a|b for a,b in combinations(F,2) if len(a|b)==5 and not any(c<=a|b for c in M)}
    if any(len(a&b&c)>=2 for a,b,c in combinations(F,3)):return None
    if any(len(a|b|c)<=5 for a,b,c in combinations(M,3)):return None
    return M,Z

L={(1,1,1)}
for n in range(1,5):
    K=set()
    maps=[[sum(1<<j for j,k in enumerate(o) if i>>k & 1)
           for i in range(2<<n)] for o in permutations(range(n+1))]
    for col in L:
        F=faces(col,n)
        for l in range(1,4):
            for a in combinations(range(len(col)),l):
                G=frozenset(a).union(range(len(col),len(col)+3-l))
                if G in F or data(F+[G]) is None:continue
                v=[(col[i] if i<len(col) else 0)+((i in G)<<n) for i in range(len(col)+3-l)]
                if max(k.bit_count() for k in v)>3:continue
                K.add(min(tuple(sorted(m[i] for i in v)) for m in maps))
    L=K
    print(n+1,'faces,',len(L),'supports')
    for col in sorted(L):
        F=faces(col,n+1)
        m,z=data(F)
        score=2*len(m)+len(z)
        assert score<=2*(n+1)
        if score==2*(n+1):
            assert n==4 and len(col)>=7
            names=[''.join(map(str,sorted(T))) for T in F]
            print('  equality',*names,len(m),len(z))
            if len(m)>=3:
                assert names=='023 123 246 356 456'.split()
                assert sorted(''.join(map(str,sorted(T))) for T in z)=='02346 02356 12346 12356'.split()
for n in range(11,14):
    for u in range(6,14):
        for t in range(n+1):
            s=2*n-3*u+t
            r=n-t-s
            if min(r,s)>=0 and t>=n-u:
                print('n,u,s,r,t',n,u,s,r,t)
Ns=[]
for b in range(58):
    a=(286-8*b)//5
    if a>=0 and 5*a+8*b==286 and 3*a+3*b>=143:Ns.append((a,b))
assert Ns==[(54,2),(46,7),(38,12)]
print('Class counts',Ns)
