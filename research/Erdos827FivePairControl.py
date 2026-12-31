"""A five-point configuration in general position with each four-set bad,
five different doubled radii, and no repeated four-point witness.
All interval bounds and the fixed point argument use exact rationals.
"""
from fractions import Fraction as F
from itertools import combinations
from functools import reduce
from operator import mul

class I:
    def __init__(self, lo, hi=None):
        self.lo, self.hi = F(lo), F(lo if hi is None else hi)
    def __add__(self,b):
        b=interval(b)
        return I(self.lo+b.lo,self.hi+b.hi)
    __radd__=__add__
    def __neg__(self):
        return I(-self.hi,-self.lo)
    def __sub__(self,b):
        return self+(-b)
    def __rsub__(self,b):
        return b+(-self)
    def __mul__(self,b):
        b=interval(b)
        v=[x*y for x in (self.lo,self.hi) for y in (b.lo,b.hi)]
        return I(min(v),max(v))
    __rmul__=__mul__
    def norm(self):
        return max(abs(self.lo),abs(self.hi))
    def away(self):
        return self.lo>0 or self.hi<0

def interval(a):
    return a if isinstance(a,I) else I(a)

def points(x):
    return [(0,0),(1,0),(F('-0.12977326'), x[0]), (x[1], x[2]), (x[3],x[4])]

def equations(x):
    pt=points(x)
    return [reduce(mul, (complex_diff(pt[i],pt[j],sign) for i,sign in ((a,1),(b,-1))
                           for j in (c,d)), C(1,0)).imag
            for a,b,c,d in ((0,1,3,4),(0,4,2,3),(2,3,0,1),(1,2,0,4),(3,4,1,2))]

class C:
    def __init__(self,re,im):
        self.real,self.imag=re,im
    def __mul__(self,b):
        return C(self.real*b.real-self.imag*b.imag,self.real*b.imag+self.imag*b.real)

def complex_diff(p,q,sign):
    return C(p[0]-q[0],sign*(p[1]-q[1]))

class D:
    def __init__(self,v,d=0):
        self.v,self.d=v,d
    def __add__(self,b):
        if not isinstance(b,D):b=D(b)
        return D(self.v+b.v,self.d+b.d)
    __radd__=__add__
    def __neg__(self):return D(-self.v,-self.d)
    def __sub__(self,b):return self+(-b)
    def __rsub__(self,b):return b+(-self)
    def __mul__(self,b):
        if not isinstance(b,D):b=D(b)
        return D(self.v*b.v,self.v*b.d+self.d*b.v)
    __rmul__=__mul__

def jac(x):
    return [[f.d for f in equations([D(v,int(k==j)) for k,v in enumerate(x)])] for j in range(5)]

def inverse(m):
    m = [[F(row[j]) for row in m] + [F(i==j) for i in range(5)] for j in range(5)]
    for i in range(5):
        a=next(j for j in range(i,5) if m[j][i])
        m[i],m[a]=m[a],m[i]
        m[i]=[x/m[i][i] for x in m[i]]
        for j in range(5):
            if j!=i:m[j]=[x-m[j][i]*y for x,y in zip(m[j],m[i])]
    return [row[5:] for row in m]

def dot(a,b):
    return sum(x*y for x,y in zip(a,b))

def verify():
    center=list(map(F, ('1.42165069','1.03217186','-1.14322511','1.26037153','0.46207775')))
    width=F(1,10**6)
    box=[I(x-width,x+width) for x in center]
    A=inverse(jac(center))
    residual=max(abs(dot(row,equations(center))) for row in A)
    J=jac(box)
    lip=max(sum((int(i==j)-interval(dot(row,col))).norm() for j,col in enumerate(J))
            for i,row in enumerate(A))
    assert lip < F(1,100) and residual < width/2
    print('Fixed box: Lipschitz < 1/100, displacement < 1/2000000')
    pt=points(box)
    def area(a,b,c):
        return interval((complex_diff(pt[b],pt[a],-1)*complex_diff(pt[c],pt[a],1)).imag)
    def sqdist(a,b):
        return interval((complex_diff(pt[b],pt[a],-1)*complex_diff(pt[b],pt[a],1)).real)
    values={}
    for t in combinations(range(5),3):
        det=area(*t)
        assert det.away()
        n=reduce(mul,(sqdist(*e) for e in combinations(t,2)))
        values[t]=(n,4*det*det)
    for a,b,c,d in combinations(range(5),4):
        assert (sqdist(d,a)*area(d,b,c)-sqdist(d,b)*area(d,a,c)+sqdist(d,c)*area(d,a,b)).away()
    # Each pair is exactly equal by the common zero plus general position.
    reps=[(0,1,3),(0,2,4),(0,2,3),(0,1,2),(1,3,4)]
    for a,b in combinations(reps,2):
        x,y=values[a]; z,w=values[b]
        assert (x*w-y*z).away()
    print('10 noncollinearity, 5 nonconcyclicity, 10 distinct-class comparisons verified.')

if __name__=='__main__':verify()
