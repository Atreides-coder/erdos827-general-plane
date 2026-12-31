"""Exact rational regressions for the three-value reconstruction lemma.
Only local windows are tested. No numerical or finite-field tolerances.
"""
from fractions import Fraction as F
from itertools import combinations, product
from math import prod

if not __debug__:
    raise SystemExit("Run without -O")


def add(a,b): return tuple(x+y for x,y in zip(a,b))
def sub(a,b): return tuple(x-y for x,y in zip(a,b))
def dot(a,b): return sum(x*y for x,y in zip(a,b))
def mul(s,a): return tuple(s*x for x in a)
def dist(a,b): return dot(sub(a,b),sub(a,b))
def cm(a,b): return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def conj(a): return (a[0],-a[1])
def det(m):
    if not m: return F(1)
    return sum((-1)**i*v*det([row[:i]+row[i+1:] for row in m[1:]])
               for i,v in enumerate(m[0]) if v)
def D(Z):
    return det([[1,x,y,x*x+y*y] for x,y in Z])
def V(Z):
    return det([[1,x,y,x*x-y*y,2*x*y] for x,y in Z])
def area(Z):
    return det([[1,x,y] for x,y in Z])
def gp(Z):
    return (len(set(Z))==len(Z) and all(map(area, combinations(Z,3)))
            and all(map(D,combinations(Z,4))))
def q(a,b,c):
    return 4*area([a,b,c])**2/prod(dist(x,y) for x,y in combinations([a,b,c],2))
def center(a,b,c):
    u,v=sub(b,a),sub(c,a)
    A,B=dot(u,u),dot(v,v)
    return add(a,mul(1/(2*area([a,b,c])),(A*v[1]-B*u[1],B*u[0]-A*v[0])))
def unit(t):
    t=F(t)
    return ((1-t*t)/(1+t*t),2*t/(1+t*t))
def good(J):
    return len(set(q(*T) for T in combinations(J,3)))==4
zero=(F(0),F(0))
def choices(J,P,edges):
    # Reconstruct all real alternatives exactly. Actual P supplies each
    # original and mirror center; together these exhaust both circle choices.
    a,b=next((a,b) for a,b in combinations(edges,2) if set(a)&set(b))
    j=J[next(iter(set(a)&set(b)))]
    def centers(edge):
        x,y=(J[i] for i in edge)
        r=center(x,y,P)
        return {r,sub(add(x,y),r)}
    ans=set()
    for u,v in product(centers(a),centers(b)):
        if u==v:continue
        diff=sub(v,u)
        foot=add(u,mul(dot(sub(j,u),diff)/dot(diff,diff),diff))
        Y=sub(mul(2,foot),j)
        if gp(J+[Y]) and all(q(J[i],J[k],Y)==q(J[i],J[k],P) for i,k in edges):
            ans.add(Y)
    assert P in ans
    return ans

base=((0,1),(2,3))
cross=((0,2),(0,3),(1,2),(1,3))
def trials(J,P):
    return [choices(J,P,base+e) for e in combinations(cross,2)]

def ints(x,y):
    return F(x),F(y)
J=[ints(*t) for t in [(20000,-5000),(5625,9375),(16559,-1713),(-416,10712)]]
Y=ints(14176,14968)
assert gp(J+[zero]) and gp(J+[Y]) and good(J) and V(J+[zero])
assert gp(J+[ints(3,7),zero]) and gp(J+[ints(3,7),Y])
assert all(q(J[i],J[j],zero)==F(1,10625**2) for i,j in base)
alt=trials(J,zero)
assert alt[1]=={zero,Y}
assert [len(x) for x in alt]==[1,2,1,1,1,1]
print("D good, V nonzero, GP both. Extra e=(3,7) legal for both.")
print("Non-H alternatives incl. P for ac/ad, ac/bc, ac/bd, ad/bc, ad/bd, bc/bd:")
print([len(x) for x in alt])
print("The second position for ac/bc is",tuple(map(int,Y)))

# Diameter control. ab is a diameter on the first unit circle.
J=[add(unit(0),a) for a in [unit(1),unit(-1)]]
J.extend(add(unit(2),a) for a in [unit(4),unit(5)])
assert gp(J+[zero]) and V(J+[zero]) and good(J)
assert all(q(J[i],J[j],zero)==1 for i,j in base)
counts=[len(x) for x in trials(J,zero)]
assert min(counts)==1
print("Diameter counts:",counts)

# Integer polynomials in x, where x>0 and 4032*x^4+545*x^2-7=0.
# Use the entire quotient. All coordinate and general-position checks
# below test that no forbidden polynomial shares a root with the quartic.
import sympy as sp
x=sp.Symbol("x")
f=4032*x**4+545*x**2-7
assert f.subs(x,0)<0 and f.subs(x,1)>0
def hyper(t):return (sp.Integer(1)*t,1/(sp.Integer(1)*t))
def nonzero(a):
    p,b=sp.cancel(a).as_numer_denom()
    return sp.gcd(p,f)==1 and sp.gcd(b,f)==1
def same(a,b):
    p,d=sp.cancel(a-b).as_numer_denom()
    assert sp.gcd(d,f)==1
    return sp.rem(p,f,x)==0
J=[hyper(t) for t in (1,2,3,4)]+[(sp.Integer(0),sp.Integer(2))]
assert V(J)!=0
for t in (x,-x):
    K=J+[hyper(t)]
    assert all(nonzero(area(T)) for T in combinations(K,3))
    assert all(nonzero(D(T)) for T in combinations(K,4))
    assert V(K[:4]+[K[-1]])==0
r={I:sp.factor(q(*T)) for I,T in enumerate(
    combinations(J[:4]+[hyper(x)],3))}
pairs=[]
for a,b in combinations(r,2):
    if same(r[a],r[b]): pairs.append((a,b))
    else: assert nonzero(r[a]-r[b])
assert pairs==[(2,9)]   # abP, cdP only
for a,b in combinations(J[:4],2):
    assert same(q(a,b,hyper(x)),q(a,b,hyper(-x)))
assert all(nonzero(q(a,J[4],hyper(x))-q(a,J[4],hyper(-x))) for a in J[:4])
print("H control: only abP=cdP. All six D entries agree at the antipode.")
print("All four e entries distinguish that antipode. GP checked separately.")

