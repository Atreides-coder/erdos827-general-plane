"""Exact arithmetic checks for the unsigned five-point inverse and table distance.

Run python3 Erdos827Harmonic.py without -O.  Only the standard library is used.
The proof of the rank upper bound is in the accompanying text. The optional
modular rank on one integer sample is used only as a lower-bound witness.
"""
from fractions import Fraction as Q
from itertools import combinations
from math import prod, lcm
from collections import Counter

if not __debug__:
    raise RuntimeError("Please run without -O.")


def parity(xs):
    return (-1) ** sum(a > b for a, b in combinations(xs, 2))


def det(m):
    """Small determinant over any commutative ring."""
    if len(m) == 1:
        return m[0][0]
    return sum((-1)**i * w * det([row[:i]+row[i+1:] for row in m[1:]])
               for i,w in enumerate(m[0]) if w != 0)


def matmul(a,b):
    return [[sum(x*y for x,y in zip(row,col)) for col in zip(*b)] for row in a]


def square(n, f):
    return [[f(i,j) for j in range(n)] for i in range(n)]


def edge(i,j):
    return (i,j) if i < j else (j,i)


def table(points):
    # Remove all denominators with one common coordinate scale.
    s = lcm(*(x.denominator for z in points for x in z))
    p = [(int(x*s),int(y*s)) for x,y in points]
    ids = range(len(p))
    U = [[1,x,y,x*x+y*y] for x,y in p]
    V = [[1,x,y,x*x-y*y,2*x*y] for x,y in p]
    X = {(i,j):(p[i][0]-p[j][0])**2+(p[i][1]-p[j][1])**2
         for i,j in combinations(ids,2)}
    A = {t:det([U[i][:3] for i in t]) for t in combinations(ids,3)}
    D = {u:det([U[i] for i in u]) for u in combinations(ids,4)}
    assert min(X.values()) > 0 and all(A.values()) and all(D.values())
    vals = {t:Q(A[t]**2*s**2,prod(X[e] for e in combinations(t,2))) for t in A}
    return vals, X, V, D, s


def good_windows(vals):
    n = 1 + max(max(t) for t in vals)
    return [w for w in combinations(range(n),5)
            if len({vals[t] for t in combinations(w,3)})==10]


def qmat(c):
    def entry(i,j):
        if i==j:
            return 0
        a,b,d = sorted(set(range(5))-{i,j})
        return parity([a,b,d,i,j])*det([[1,1,1]]+
              [[c[edge(z,k)] for z in (a,b,d)] for k in (i,j)])
    return square(5,entry)


def verify_five(data, w):
    vals, X, V, D, s = data
    E = list(combinations(range(5),2))
    c = {e:vals[tuple(w[j] for j in range(5) if j not in e)] for e in E}
    L = qmat(c)
    assert all(sum(row)==0 for row in L)
    v = det([V[i] for i in w])
    lam = [(-1)**j*D[w[:j]+w[j+1:]] for j in range(5)]
    h = Q(-v*s**4,prod(X[e] for e in combinations(w,2)))
    for i,j in E:
        assert L[i][j] == h*lam[i]*lam[j]*X[w[i],w[j]]
    if v == 0:
        assert all(x==0 for row in L for x in row)
        return 0
    delta = det([r[:4] for r in L[:4]])
    assert delta < 0 and delta == -4*h**4*prod(lam)**2
    G = square(5,lambda i,j:0 if i==j else prod(
        L[a][b] for a,b in E if not {a,b}&{i,j}))
    C = square(5,lambda i,j:0 if i==j else G[i][j]*c[edge(i,j)])
    B = matmul(matmul(L,C),L)
    assert matmul(matmul(L,G),L) == square(5,lambda i,j:-delta*L[i][j])
    assert sum(L[i][j]*C[i][j] for i,j in E) == 0
    assert sum(L[i][j]*G[i][j] for i,j in E) == -2*delta
    assert all(B[i][i] for i in range(5))
    for i,j in E:
        assert B[i][j]*B[0][0] == B[i][0]*B[j][0]
        assert delta*L[i][j]/(2*B[i][j]) == Q(X[w[i],w[j]],s*s)
    return 1


def rank_mod(vals,prime=10007):
    # Values are exact rational inputs.  Split the matrix into sparse columns.
    N=1+max(max(t) for t in vals)
    p={t:x.numerator*pow(x.denominator,-1,prime)%prime for t,x in vals.items()}
    T={t:i for i,t in enumerate(combinations(range(N),3))}
    piv={}
    for w in combinations(range(N),4):
        col={}
        for h,d in enumerate(w):
            t=w[:h]+w[h+1:]
            a,b,c=t
            val=[p[tuple(i for i in w if i!=x)] for x in t]
            for j in (0,1):
                u=(-1)**(3-h)*(val[j]-val[j+1])%prime
                if u: col[2*T[t]+j]=u
        while col:
            r=min(col)
            if r not in piv:
                inv=pow(col[r],-1,prime)
                piv[r]={i:(x*inv)%prime for i,x in col.items()}
                break
            coeff=col[r]
            for i,u in piv[r].items():
                y=(col.get(i,0)-coeff*u)%prime
                if y:col[i]=y
                else:col.pop(i,None)
    return len(piv)


def onH(k):
    return (Q(k),Q(1,k))


def check_pair(name,A,B,expected,check_support=None):
    pairs=[]
    for P in [A,B]:
        assert len(P)==13
        t=table(P)
        good=good_windows(t[0])
        assert good and len(set(combinations(range(13),5)))==1287
        pairs.append((t,good))
    d={t for t,p in pairs[0][0][0].items() if pairs[1][0][0][t]!=p}
    assert len(d)==expected,(name,len(d),expected)
    if check_support is not None:
        assert d==check_support
    print(name,'changed',len(d),'good counts',*[len(x[1]) for x in pairs],
          'first good',*[x[1][0] for x in pairs],flush=True)
    return pairs[0][0]


def main():
    S=range(13)
    H=[onH(t) for t in range(2,13)]
    samples=[]
    for z,target in [((Q(1,2),1),10),((0,2),11)]:
        rows={ (i,11,12) for i in range(11-target,11) }
        data=check_pair("move "+str(z),H+[z,onH(1)],H+[z,onH(-1)],target,rows)
        samples.append(data)
    a,b=Q(61,34),-Q(37,17)
    A=[onH(t) for r in range(2,7) for t in (r,-r)]+[(a,b),(-a,-b),onH(1)]
    B=[A[j^1] for j in range(12)]+[A[-1]]
    rows={(i,j,12) for i in range(10) for j in (10,11)
          if (i,j) not in {(0,10),(1,11)}}
    samples.append(check_pair("permutation",A,B,18,rows))
    # Dense open control, all 1287 bases.  An additional sample has an orthic four.
    samples.append(table([(x,x*x) for x in range(1,14)]))
    samples.append(table([(0,0),(4,0),(1,2),(1,Q(3,2)),(3,5),(-3,-2)]))
    samples.append(table([onH(t) for t in range(1,14)]))
    for h,t in enumerate(samples):
        m=len(t[2])
        count=Counter(verify_five(t,w) for w in combinations(range(m),5))
        r=rank_mod(t[0])
        print('sample',h,'nonzero,zero',count[1],count[0],'rank mod 10007',r,flush=True)
        assert r==({(13,True):385,(13,False):220,(6,True):14}[(m,bool(count[1]))])
    print('OK')


if __name__=='__main__':
    main()
