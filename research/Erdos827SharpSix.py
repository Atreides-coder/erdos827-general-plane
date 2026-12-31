"""Check all 3 choices of matching-pattern orbit and all possible third simultaneous exterior replacements."""
from Erdos827ThreePair import *
from itertools import permutations as perm, product
from collections import Counter
def generate():
    L=[list(C(C(sorted(set(range(5))-{i}),3),2)) for i in range(3)]
    masks=set()
    for P in product(*L):
        used=set(t for x in P for t in x)
        if len(used)!=6 or not {tri(i,3,4) for i in range(3)}<=used:continue
        def relabel(g):
            return tuple(sorted(tuple(sorted(tri(*(g[c] for c in t)) for t in x)) for x in P))
        masks.add(min(relabel(g1+g2) for g1 in perm(range(3)) for g2 in perm((3,4))))
    return sorted(masks)
def tagmap(P):
    for o,(x,y) in enumerate(P):
        b=set(x)&set(y);a=set(x)^set(y)
        g=tuple(sorted(a))+tuple(sorted(b))+tuple(set(range(5))-a-b)
        labels=[]
        for j in range(24):
            u,v=label(j,4)
            if tuple(sorted((tri(*(g[c] for c in u)),tri(*(g[c] for c in v))))) in P:labels.append(j)
        assert len(labels)==2
        m=tuple(labels)
        for seed in range(200):
            L=positions(seed,m)
            if L is None:continue
            if not all(validate(base(seed)+[q]) for q in L):continue
            yield o,g,m,seed,[[ (base(seed)+[q])[g.index(i)] for i in range(5)] for q in L]
            break
def fcoeff(P,Y,m):
    a,b=[P[i] for i in Y if i!=m]
    f=Mark((s,t),P[m],a,b).to_dict()
    assert not any(d not in ((1,1),(1,0),(0,1),(0,0)) for d in f)
    return [int(f.get(d,0)) for d in ((1,1),(1,0),(0,1),(0,0))]
def det(A):return sum(A[0][i]*(A[1][i-2]*A[2][i-1]-A[1][i-1]*A[2][i-2]) for i in range(3))%p
def residue(P,Y,M):
    F=[fcoeff(P,y,m) for y,m in zip(Y,M)]
    a,b,c,d=[(-1)**i*det([r[:i]+r[i+1:] for r in F])%p for i in range(4)]
    if (a*d-b*c)%p:return 'inconsistent'
    if not d:return ('inf' if a+b+c else 'rank')
    q=(b*pow(d,-1,p))%p,(c*pow(d,-1,p))%p
    hit=set.intersection(*(set(y)-{m} for y,m in zip(Y,M)))
    if hit:
        assert q in [P[h] for h in hit]
        return 'known'
    if q in P:return 'unknown'
    return 'new'
def run():
    from flint import fmpz
    if not __debug__:raise RuntimeError("Assertions required")
    assert fmpz(p).is_prime()
    G=generate()
    assert len(G)==3
    total=0
    print('each label 0,1,2 is a branch vertex and 3,4 are the center pair')
    for r,masks in enumerate(G):
        used=set(t for x in masks for t in x)
        U=tuple(y for y in C(range(5),3) if y not in used and y!=(0,1,2))
        assert len(U)==3
        print('matched',masks,'remaining',U)
        o,g,m,seed,A=next(tagmap(masks))
        assert o==0 and m==[(13,20),(3,12),(3,13)][r]
        assert seed==[0,9,2][r] and len(A)==[1,3,3][r]
        ct=Counter()
        for M in product(*U):
            chord=[tuple(sorted(set(y)-{j})) for y,j in zip(U,M)]
            if len(set(chord))<3:
                ct['same new triangle']+=1
                continue
            if M==(4,4,4):
                assert r==1 and M==(4,4,4)
                ct['common observer pair']+=1
                continue
            for P in A:
                e=residue(P,U,M)
                assert e in ('known','inconsistent'),(P,U,M,e)
                ct[e]+=1
                total+=1
        print('map',g,'labels',m,'seed',seed,'old roots',len(A),'counts',ct)
    assert total==144
    print('tested',total,'triples of equations')
if __name__=='__main__':run()
