"""Exact elimination of a shared divisor for two generic reflection pairs.
Dependencies: python-flint 0.9.0. Linear substitution must preserve total degree.
"""
from flint import fmpz_mpoly_ctx, nmod_poly, fmpz
from functools import lru_cache
from itertools import combinations

if not __debug__:
    raise RuntimeError("Enable assertions")
K=fmpz_mpoly_ctx.get(('f','a','b','c','d'))
f,a,b,c,d=K.gens()
O=K.constant(0)
I=K.constant(1)
p=1000033
assert fmpz(p).is_prime()

def simp(A,B):
    assert B!=0
    g=A.gcd(B)
    return A//g, B//g

def det(m):
    if len(m)==1:
        return m[0][0]
    return sum((-1)**i*x*det([r[:i]+r[i+1:] for r in m[1:]]) for i,x in enumerate(m[0]))

# Complexified unit vector t has coordinates (t,1/t).
Z=[(O,I),(1+a,I),(1+b,I),(f+c,I),(f+d,I)]
W=[(O,I),(1+a,a),(1+b,b),(f+c,f*c),(f+d,f*d)]
def mat(ijk):
    M=[]
    for i in ijk:
        z=Z[i][0]
        g=W[i][1]
        assert Z[i][1]==1 and W[i][0]==z
        M.append([z*g*g,z,g*g,g])
    return M

def mid(ijk):
    M=mat(ijk)
    minors=[(-1)**i*det([r[:i]+r[i+1:] for r in M])for i in range(4)]
    assert all(sum(x*y for x,y in zip(r,minors))==0 for r in M)
    return [simp(-minors[i+2],minors[i]) for i in (0,1)]

def dif(P,Q):
    x,y=P
    z,w=Q
    return simp(x*w-y*z,y*w)

for A in ([1,3,4],[3,1,2]):
    H=mid(A)
    for i in A[1:]:
        Z.append(dif(H[0],Z[i]))
        W.append(dif(H[1],W[i]))

@lru_cache(None)
def h(i,j):
    (x,y),(u,v)=dif(Z[i],Z[j]),dif(W[i],W[j])
    return simp(x*v,u*y)

@lru_cache(None)
def q(T):
    # The negative of R^{-2}. Its sign cancels in every comparison.
    i,j,k=T
    p0,t=h(i,j)
    s,v=h(i,k)
    u,g=dif(Z[j],Z[k])
    y,w=dif(W[j],W[k])
    return simp((p0*v-s*t)**2*g*w,p0*t*s*v*u*y)

def comparison(A,B,direction,value):
    if len(set(A)&set(B))==2:
        u,v=sorted(set(A)&set(B))
        x,=set(A)-set(B)
        y,=set(B)-set(A)
        a,b=direction(x,u)
        c,d=direction(y,u)
        e,f=direction(x,v)
        g,r=direction(y,v)
        return a*c*f*r-e*g*b*d
    a,b=value(A)
    c,d=value(B)
    return a*d-c*b

def guards():
    # All factors are units at the general-position, full-rank points considered.
    L=[*K.gens(),det(mat(range(1,5))),a-f*c]
    for i in range(5,9):
        L.extend([Z[i][1],W[i][1]])
    for i,j in combinations(range(9),2):
        for t in [Z,W]:
            L.append(dif(t[i],t[j])[0])
    assert all(z!=0 for z in L)
    return sorted({str(h):h for g in L for h,e in g.factor()[1]}.values(),key=lambda h:(len(h),str(h)))

def byline(P):
    # Evaluate on the same affine line in every window.
    A=[2,7,13,18,31]
    B=[23,30,72,11,15]
    slopes=[nmod_poly([x,y],p) for x,y in zip(A,B)]
    powers=[[g**j for j in range(n+1)] for g,n in zip(slopes,P.degrees())]
    out=nmod_poly([],p)
    for m,c0 in P.terms():
        y=int(c0)%p
        for j,k in enumerate(m):
            if k:
                y*=powers[j][k]
        out+=y
    return out

@lru_cache(None)
def hl(i,j):
    return tuple(map(byline,h(i,j)))

@lru_cache(None)
def ql(T):
    return tuple(map(byline,q(T)))

def work():
    for T in combinations(range(5),3):
        assert max(z.total_degree() for z in q(T)) <= (4 if 0 in T else 8)
    U=[(h,byline(h))for h in guards()]
    D=None
    print('modulus',p,'unit factors available',len(U))
    for T in ('01457','12458','02357'):
        prod=nmod_poly([1],p)
        n,clear,maxdegree=0,0,0
        for A,B in combinations(combinations(tuple(map(int,T)),3),2):
            P=comparison(A,B,h,q)
            H=comparison(A,B,hl,ql)
            assert H.degree()==P.total_degree() and P!=0
            n+=1
            for r,s in U:
                while s.degree()>0 and (H%s).degree()<0 and P%r==0:
                    P=P//r
                    H=H//s
                    clear+=1
            assert H.degree()==P.total_degree()
            maxdegree=max(maxdegree,H.degree())
            prod*=H
        assert n==45
        D=prod if D is None else D.gcd(prod)
        print('window',T,'comparisons',n,'unit divisions',clear,
              'degree',prod.degree(),'max one',maxdegree,'gcd degree',D.degree(),flush=True)
    assert D.degree()==0

if __name__=='__main__':
    work()
