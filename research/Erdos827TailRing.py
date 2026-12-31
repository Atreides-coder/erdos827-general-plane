"""Exact seven-person certificate for both tail cases (23,75) and (27,108).
Pure Python. Integer intervals enclose real values and first derivatives.
Run with assertions enabled. No random data or binary floats are used."""
from itertools import combinations as C, permutations
from math import isqrt
from collections import Counter

scale=1<<116
def ceildiv(a,b):return -((-a)//b)
class I:
    def __init__(self,l,h):self.l=l;self.h=h;assert l<=h
    def __add__(x,y):return I(x.l+y.l,x.h+y.h)
    def __neg__(x):return I(-x.h,-x.l)
    def __sub__(x,y):return x+(-y)
    def __mul__(x,y):
        z=[a*b for a in (x.l,x.h) for b in (y.l,y.h)]
        return I(min(z)//scale,ceildiv(max(z),scale))
    def inv(x):
        assert x.l*x.h>0
        return I(scale**2//x.h,ceildiv(scale**2,x.l))
    def sqrt(x):
        assert x.l>0
        return I(isqrt(x.l*scale),1+isqrt(x.h*scale))
    def nz(x):return x.l*x.h>0
def val(n,d=1):return I(n*scale//d,ceildiv(n*scale,d))
zero,one=val(0),val(1)
class D:
    def __init__(self,x,v=None):
        self.x=x;self.v=v if v is not None else (zero,)*4
    def __neg__(x):return D(-x.x,tuple(-u for u in x.v))
    def __add__(x,y):return D(x.x+y.x,tuple(u+v for u,v in zip(x.v,y.v)))
    def __sub__(x,y):return x+(-y)
    def __mul__(x,y):return D(x.x*y.x,tuple(u*y.x+x.x*v for u,v in zip(x.v,y.v)))
    def inv(x):
        t=x.x.inv()
        return D(t,tuple(-(t*t)*u for u in x.v))
    def __truediv__(x,y):return x*y.inv()
    def sqrt(x):
        t=x.x.sqrt()
        return D(t,tuple((t+t).inv()*u for u in x.v))
Z,O=D(zero),D(one)
class Q:
    def __init__(self,x,y=Z):self.x=x;self.y=y
    def __neg__(z):return Q(-z.x,-z.y)
    def __add__(z,w):return Q(z.x+w.x,z.y+w.y)
    def __sub__(z,w):return z+(-w)
    def __mul__(z,w):return Q(z.x*w.x-z.y*w.y,z.x*w.y+z.y*w.x)
    def cn(z):return Q(z.x,-z.y)
    def n(z):return z.x*z.x+z.y*z.y
    def __truediv__(z,w):return z*w.cn()*Q(w.n().inv())
U=Q(O);J=Q(Z,O);half=Q(D(val(1,2)))
def direction(t):
    d=Q(Z,t);return (U+d)/(U-d)
def branch(x,t0):
    a,b,r,q=[direction(D(t,tuple(one if j==k else zero for j in range(4))))for k,t in enumerate((*x,t0))]
    A=U;B=a;C0=U+a-b;G=U-b+r
    t=a*b*r/q
    W=(G-B+t*B.cn()-q*G.cn())/(t-q)
    E=G+q*(W-G.cn())
    def choice(Y,X,i):
        L=X-Y
        return (Y+X)*half-U+i*L*Q((L.n().inv()-D(val(1,4))).sqrt())
    F=choice(E,A,-J)
    D0=choice(C0,E,J)
    return (A,B,C0,D0,E,F,G),(D0+F-E+U-G).n()-O
def cross(p,q):return (p*q.cn()).y
def det(A):
    if not A:return one
    v=zero
    for j,c in enumerate(A[0]):
        r=c*det([row[:j]+row[j+1:]for row in A[1:]])
        v=v-r if j%2 else v+r
    return v
def rank(P,g):
    ranks=Counter()
    for T in C(range(7),4):
        i,j,k,l=T
        A,B=( (P[h]-P[i])/(P[j]-P[i])for h in(k,l))
        best=0
        for m in range(3,0,-1):
            ok=any(det([[row.v[s]for s in I0]for row in (g,*L)]).nz()
                   for L in C((A.x,A.y,B.x,B.y),m)for I0 in C(range(4),m+1))
            if ok:best=m;break
        ranks[best]+=1
        if best!=3:print('rank only',best,T)
    print('four-sets by verified differential rank',dict(ranks))
    return ranks
classes=['012 015 026 045 123 234 345 356','014 046','124 246']
def cls(A):
    S=''.join(map(str,sorted(A)))
    return next((str(i)for i,z in enumerate(classes)if S in z.split()),S)
def shape(P):
    radii={}
    for a,b,c in C(range(7),3):
        p=P[a]-P[c];q=P[b]-P[c]
        s=cross(p,q);assert s.x.nz()
        radii[a,b,c]=((p.n()*q.n()*(p-q).n())/(D(val(4))*s*s)).x
    for a,b,c,d in C(P,4):assert cross((a-c)*(b-d),(a-d)*(b-c)).x.nz()
    for X,Y in C(radii,2):
        if cls(X)!=cls(Y):assert (radii[X]-radii[Y]).nz()
    print('GP: 35 nonzero areas, 35 nonzero circle tests. Distinct radius classes',len(set(map(cls,radii))))
    marked=lambda A:len(set(map(cls,C(A,3))))<4
    counts=Counter()
    for W in C(range(7),5):
        assert len(set(map(cls,C(W,3))))<10
        counts[sum(map(marked,C(W,4)))]+=1
    print('bad pentads by mark count',dict(sorted(counts.items())))
    for name,L,G in [('23.75',(0,3,1,2,4,5),'023=123 123=134 023=025 025=045 134=145'),
                     ('27.108',(4,1,3,2,0,6),'023=123 123=134 013=035 014=045 023=345')]:
        for pair in G.split():
            u,v=pair.split('=')
            assert cls([L[int(i)]for i in u])==cls([L[int(i)]for i in v])
        for z in (4,5):
            W=(*L[:4],L[z])
            assert sum(marked(T)for T in C(W,4))==2
        print(name,'using old indices',L,'OK')
def main():
    assert __debug__
    X=(val(5,8),val(-1,4),val(3,2))
    lo=val(-1154846541141,10**12);hi=val(-1154846541140,10**12)
    assert branch(X,lo)[1].x.h<0<branch(X,hi)[1].x.l
    P,g=branch(X,I(lo.l,hi.h))
    assert g.v[3].l>0
    print('opposite signs and strictly increasing')
    shape(P)
    assert rank(P,g)=={3:35}
if __name__=='__main__':main()

