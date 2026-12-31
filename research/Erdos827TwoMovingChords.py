"""Check edge covers and the four identities in section 5. Python 3, no dependencies."""
from itertools import permutations, product

left = ("01", "23", "02", "13")
for right in [left, ("01", "23", "03", "12")]:
    valid = []
    for p in permutations(right):
        T = [frozenset(a + b) for a, b in zip(left, p)]
        if len(set(T)) == 4 and all(len(t) == 3 for t in T):
            valid.append(p)
    assert len(valid) == (2 if left == right else 0)
    for p in valid:
        edge = left[0]
        for i in range(4):
            edge = p[left.index(edge)]
            assert (edge == left[0]) == (i == 3)
    print(f"{left} -> {right}: {valid}")

class Eisen:
    """Integral arithmetic in Z[j], j^2 = -3."""
    def __init__(self, a, b=0):
        self.a, self.b = a, b
    def __mul__(self, z):
        return Eisen(self.a*z.a-3*self.b*z.b,self.a*z.b+self.b*z.a)
    def __sub__(self, z):
        return Eisen(self.a-z.a,self.b-z.b)
    def conj(self):
        return Eisen(self.a,-self.b)
    def norm(self):
        return self.a**2+3*self.b**2

def check(x,s):
    # t=x+s*j/3, q=(1+j)/2. Each projective representative has degree at most one.
    t6 = Eisen(6*x,2*s)
    q6 = Eisen(3,3)
    z = [Eisen(0),Eisen(1),t6,t6]
    h = [Eisen(1),Eisen(1),t6-Eisen(6),t6-q6]
    def br(i,j):
        return z[i]*h[j]-z[j]*h[i]
    L3 = 3*x*x+s*s
    for (a,b,c,d),m in zip(((0,1,2,3),(2,3,0,1),(0,2,1,3),(1,3,0,2)),
                            (3*(s-x),3-L3,3*(s+x-1),L3-6*x)):
        # lambda = n / d0, both degree at most four (brackets here are affine).
        n = br(c,a)*br(d,b).conj()*h[b]*h[a].conj()
        d0 = br(c,b)*br(d,a).conj()*h[a]*h[b].conj()
        # |t|^2 / H = (m/3)^2. After clearing denominators the degree
        # in each variable is at most 2+8+4=14. No division or exclusions.
        val = (n-d0)*(n-d0)*Eisen(3*L3*h[a].norm()*h[b].norm())
        rhs = (n*d0)*Eisen(-m*m*br(a,b).norm())
        assert (val.a,val.b)==(rhs.a,rhs.b), (x,s,a,b,val.a,val.b,rhs.a,rhs.b)

for x,s in product(range(-7,8),repeat=2):
    check(x,s)
print("Four polynomial identities verified by interpolation on a 15 x 15 grid.")

from fractions import Fraction as F
from itertools import combinations

W = [(0,0),(5,0),(0,1),(3,5)]
X, Y = (F(11,4),F(7,4)), (F(21,4),F(9,2))
V = W+[X,Y]
def sub(p,q):
    return p[0]-q[0], p[1]-q[1]
def det(p,q):
    return p[0]*q[1]-p[1]*q[0]
def norm(p):
    return p[0]**2+p[1]**2
def dot(p,q):
    return p[0]*q[0]+p[1]*q[1]
def cot(a,b,x):
    p,q=sub(a,x),sub(b,x)
    return F(dot(p,q),det(p,q))
def radius2(a,b,c):
    p,q=sub(a,c),sub(b,c)
    assert det(p,q)
    return F(norm(p)*norm(q)*norm(sub(a,b)),4*det(p,q)**2)
T = {s:radius2(*(V[i] for i in s)) for s in combinations(range(6),3)}
for a,b,c,d in combinations(V,4):
    x,y,z=(sub(q,d) for q in (a,b,c))
    assert norm(x)*det(y,z)+norm(y)*det(z,x)+norm(z)*det(x,y)
pairs = {(a,b):T[a] for a,b in combinations(T,2) if T[a]==T[b]}
assert pairs == {((0,1,4),(2,3,4)):F(5525,784),
                 ((0,1,5),(2,3,5)):F(27625,2304),
                 ((0,3,4),(0,3,5)):F(425,32),
                 ((1,2,4),(1,2,5)):F(325,32)}
for U in combinations(range(6),5):
    assert any(set(a+b)<=set(U) for a,b in pairs)
for Z,t in [(X,F(3,4)),(Y,F(-3,4))]:
    assert cot(W[0],W[3],Z)==cot(W[1],W[2],Z)==t
    u,v=(sub(W[i],Z) for i in (0,1))
    # Vectors to the two circle centers, scaled by 2.
    def center2(a,b):
        dx,dy=sub(b,a)
        return a[0]+b[0]-t*dy,a[1]+b[1]+t*dx
    P,Q=center2(W[0],W[3]),center2(W[1],W[2])
    assert det(sub(P,(2*Z[0],2*Z[1])),sub(Q,(2*Z[0],2*Z[1])))
print("Equal lengths: six real points in general position, four equalities, all six windows bad.")
