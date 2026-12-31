"""Exact masked recovery of 105+20 entries via intersections of affine planes."""
from itertools import combinations
from math import prod
from fractions import Fraction as F
from Erdos827LiftedRows import A, det

if not __debug__:
    raise SystemExit("Run without -O")

def key(*a):
    return tuple(sorted(a))

def inverse_left(rows, rhs, n):
    m = [list(map(F,r))+[F(t)] for r,t in zip(rows,rhs)]
    for j in range(n):
        a = next(i for i in range(j,len(m)) if m[i][j])
        m[a],m[j] = m[j],m[a]
        m[j] = [t/m[j][j] for t in m[j]]
        for i in range(len(m)):
            if i!=j and m[i][j]:
                m[i] = [t-m[i][j]*v for t,v in zip(m[i],m[j])]
    assert all(not any(r) for r in m[n:])
    return [m[j][-1] for j in range(n)]

def dot(u,v):
    return sum(a*b for a,b in zip(u,v))

def planes(P,J,d,q):
    def g(i,j):
        return 1 if i==j else 1-d[key(i,j)]*q[key(P,i,j)]/2
    r,s = next((i,j) for i,j in combinations(J,2) if g(i,j)**2!=1)
    return {i:[d[key(i,P)]*g(i,k) for k in (r,s)] for i in J}

def recover(J,C,d,q):
    # Read no missing radii, coordinates or two-new-point distances.
    d,q=d.copy(),q.copy()
    assert len(q)==161 and len(d)==63
    hp={p:planes(p,J,d,q) for p in C}
    def solve(P,Q,U,h,k):
        p=[d[key(i,P)] for i in U]
        v=[d[key(i,Q)] for i in U]
        rows=[h[i]+[-x for x in k[i]] for i in U]
        coeff=inverse_left(rows,[b-a for a,b in zip(p,v)],4)
        return {i:2*(a+dot(h[i],coeff[:2]))/(a*b) for i,a,b in zip(U,p,v)}
    for P,Q in combinations(C,2):
        y=solve(P,Q,J,hp[P],hp[Q])
        for i in J:
            q[key(i,P,Q)]=y[i]
        # Find D_PQ using the two directions at i toward P and Q.
        # Here use the double-angle Gram matrix at i.
        vals=set()
        for i in J:
            def g(a,b):
                return 1-d[key(a,b)]*q[key(i,a,b)]/2
            r,s=next((a,b) for a,b in combinations(J,2)
                     if i not in (a,b) and g(a,b)**2!=1)
            c=g(r,s)
            w=inverse_left([[1,c],[c,1]],[g(Q,r),g(Q,s)],2)
            vals.add(2*(1-dot([g(P,r),g(P,s)],w))/y[i])
        assert len(vals)==1
        d[key(P,Q)]=vals.pop()
    assert len(q)==266 and len(d)==78
    out={}
    for P,Q in combinations(C,2):
        U=J+[r for r in C if r not in (P,Q)]
        def extend(p):
            # Use only columns r,s indexed by original anchors.
            def g(i,j):
                return 1 if i==j else 1-d[key(i,j)]*q[key(p,i,j)]/2
            r,s=next((a,b) for a,b in combinations(J,2) if g(a,b)**2!=1)
            return {i:[d[key(i,p)]*g(i,k) for k in (r,s)] for i in U}
        y=solve(P,Q,U,extend(P),extend(Q))
        for i in U:
            t=key(i,P,Q)
            if i in J: assert q[t]==y[i]
            else: out.setdefault(t,[]).append(y[i])
    assert len(out)==20 and all(len(v)==3 and len(set(v))==1 for v in out.values())
    q.update({t:v[0] for t,v in out.items()})
    return d,q

def check():
    B=range(13)
    J,C=list(B[:7]),list(B[7:])
    d={e:F(sum((x-y)**2 for x,y in zip(A[e[0]],A[e[1]])))
       for e in combinations(B,2)}
    def minor(T,f):
        return det([[1,A[i][0],A[i][1]]+f(*A[i]) for i in T])
    assert all(minor(T,lambda x,y:[x*x+y*y]) for T in combinations(B,4))
    assert any(minor(T,lambda x,y:[x*x-y*y,2*x*y]) for T in combinations(J,5))
    q={T:4*minor(T,lambda x,y:[])**2/prod(d[e] for e in combinations(T,2))
       for T in combinations(B,3)}
    assert min(q.values())>0
    md={e:v for e,v in d.items() if e[0] in J}
    mq={t:v for t,v in q.items() if t[1] in J}
    assert recover(J,C,md,mq)==(d,q)
    print("GP, V rank 5; kept 161/286 q and 63/78 squared distances")
    print("Recovered 15/15 squared distances from 7 centers each")
    print("Recovered 105/105 pair entries, 20/20 triple entries (3 routes each)")
    print("Direct comparison with original: 0 discrepancies")

if __name__=="__main__":
    check()
