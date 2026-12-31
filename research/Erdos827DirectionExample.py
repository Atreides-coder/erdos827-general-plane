"""An abstract nine-point direction certificate for Erdos #827.

Standard library only. Run with Python 3, assertions enabled.
Gaussian rational arithmetic for all construction and comparisons. The
optional reduction in the last section is redundant, for short hand checks.
"""
from fractions import Fraction as F
from itertools import combinations, permutations

if not __debug__:
    raise RuntimeError("Run without -O")
ONE = (F(1), F(0))


def mul(a, b):
    return a[0]*b[0]-a[1]*b[1], a[0]*b[1]+a[1]*b[0]


def sub(a, b):
    return a[0]-b[0], a[1]-b[1]


def conj(a):
    return a[0], -a[1]


def div(a, b):
    d = b[0]**2+b[1]**2
    assert d
    return mul(a, (b[0]/d, -b[1]/d))


def square(a):
    return mul(a, a)


def total(seq):
    x, y = F(0), F(0)
    for u, v in seq:
        x, y = x+u, y+v
    return x, y


anchors = (1,-1,2,-2,3,-3,4,-4)
V = anchors+(0,)  # 0 is the label of X, never a choice of coordinates.
t = {i: F((2,3,5,7)[abs(i)-1]) * (1 if i > 0 else -1) for i in anchors}
P = {i: (s, 1/s) for i, s in t.items()}


def h(i, j):
    # h_ij=exp(2 I theta_ij), with theta_ij mod pi.
    d = sub(P[i], P[j])
    return div(d, conj(d))


# H(a;b,c) says R(Xab)=R(Xac). The first seven edges (b,c)
# form a tree on the anchors. The last edge closes an odd cycle.
L = [(-2,1,3),(1,3,2),(-1,3,-4),(-1,2,4),
     (2,-4,-3),(-3,-4,-2),(-2,4,-1),(1,-3,4)]


def rhs(a, b, c):
    return mul(h(a,b), h(a,c))


# Write h_Xj = coef[j]*U^eps[j]. Each tree edge adds one vertex.
coef = {1:ONE}
eps = {1:1}
for a,b,c in L[:-1]:
    assert b in coef and c not in coef
    coef[c] = div(rhs(a,b,c), coef[b])
    eps[c] = -eps[b]
a,b,c = L[-1]
assert eps[b] == eps[c] and len(coef) == 8
r = div(rhs(a,b,c), mul(coef[b],coef[c]))
if eps[b] == -1:
    r = div(ONE, r)
# U^2=r, so write all h_Xj = w[j]*U. U and -U have unit modulus.
w = {j: coef[j] if eps[j] == 1 else div(coef[j],r) for j in anchors}
assert all(mul(z,conj(z)) == ONE for z in (r,*w.values()))
for a,b,c in L:
    assert mul(r,mul(w[b],w[c])) == rhs(a,b,c)


# Un-squared direction products. Canonical pair (Gaussian rational, exponent
# of U in {0,1}). All claimed identities below use the same exponent on both sides.
def direction(i, j):
    assert i != j
    return (h(i,j), 0) if i*j else (w[i+j], 1)


def product(ij, kl):
    a,m = direction(*ij)
    b,n = direction(*kl)
    c = mul(a,b)
    return (mul(c,r),0) if m+n == 2 else (c,m+n)


# Abstract colors of all 84 triangles. Old triangles of the same unsigned
# triple have equal radius on xy=1. Only the eight specified H comparisons
# identify colors among triangles using X. Old and new colors are disjoint.
colors = {}
for T in combinations(anchors,3):
    colors[frozenset(T)] = ('old',*sorted(map(abs,T)))
old_classes = {}
for a,b,c in combinations(anchors,3):
    x,y,z = tuple(t[j]**2 for j in (a,b,c))
    r4 = (1+x*y)*(1+x*z)*(1+y*z)/(x*y*z)
    kind = colors[frozenset((a,b,c))]
    assert old_classes.setdefault(r4,kind) == kind
assert len(old_classes)==16
for label,(a,b,c) in enumerate(L):
    for d in (b,c):
        tri = frozenset((0,a,d))
        assert tri not in colors
        colors[tri] = ('H',label)
for T in combinations(V,3):
    colors.setdefault(frozenset(T), ('single',*T))
assert len(colors) == 84


def R(a,b,c):
    return colors[frozenset((a,b,c))]


# For a nonzero difference one can also square products and reduce mod 509.
# Equality is always checked directly with h, not inferred from squares.
def residue(z):
    def component(q):
        return q.numerator * pow(q.denominator,-1,509) % 509
    return (component(z[0]) + 208*component(z[1])) % 509


def reduced_square(d):
    z,e = d
    return residue(mul(square(z),r) if e else square(z))


def different(d, e):
    if d[1] == e[1]:
        assert d[0] != e[0]
    else:
        def coeff_squared(a):
            return square(a[0]) if not a[1] else mul(square(a[0]),r)
        assert coeff_squared(d) != coeff_squared(e)
    assert reduced_square(d) != reduced_square(e)


for i in V:
    for j,k in combinations([a for a in V if a != i],2):
        different(direction(i,j), direction(i,k))
for a,b,c,d in combinations(V,4):
    pairings = [product((a,b),(c,d)), product((a,c),(b,d)), product((a,d),(b,c))]
    for l1,l2 in combinations(pairings,2):
        different(l1,l2)

count = old = new = 0
for i,j in combinations(V,2):
    for k,l in combinations([a for a in V if a not in (i,j)],2):
        left, right = product((i,k),(i,l)), product((j,k),(j,l))
        if R(i,j,k) == R(i,j,l):
            assert left == right
            if 0 in (i,j,k,l):
                new += 1
            else:
                old += 1
        else:
            different(left,right)
        count += 1
assert (count,old,new) == (756,60,8)

# Check the forbidden pattern directly, allowing additional equalities.
for a,b,c,d,e,f in permutations(V,6):
    assert not (R(a,b,c) == R(a,b,d) == R(a,c,e)
                and R(a,b,f) == R(b,d,f) and R(a,c,f) == R(c,e,f))

windows = transverse = 0
for W in combinations(V,5):
    marks = [Q for Q in combinations(W,4)
             if len({R(*T) for T in combinations(Q,3)}) < 4]
    assert marks
    windows += 1
    if 0 in W and len(set(map(abs,W))) == 5:
        transverse += 1
        assert len(marks) == 1 and 0 in marks[0]
assert (windows,transverse) == (126,16)

# A common X requires X-P[i] = w[i]*U*(conj(X)-conj(P[i])).
# Sum after multiplying by w[j]-w[k] cyclically. This yields A = U B.
cyc = ((1,2,3),(2,3,1),(3,1,2))
A = total(mul(sub(w[j],w[k]),P[i]) for i,j,k in cyc)
B = total(mul(sub(w[j],w[k]),mul(w[i],conj(P[i]))) for i,j,k in cyc)
D = sub(square(A), mul(r,square(B)))
assert D != (0,0)
assert (208**2+1)%509 == 0
row = tuple(residue(w[i]) for i in anchors)
assert row == (1,328,457,493,28,230,486,211)
assert tuple(map(residue,(r,A,B,D))) == (228,422,455,349)
print("direction comparisons:", count, "old:", old, "new:", new)
print("covered five-sets:", windows, "transverse:", transverse, "forbidden six-tuples: 0")
print("mod 509, w:", row, "r, A, B, A^2-rB^2:", tuple(map(residue,(r,A,B,D))))
print("No X produces these eight H marks on the stated anchors.")

