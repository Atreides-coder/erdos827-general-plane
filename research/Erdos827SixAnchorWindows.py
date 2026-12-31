"""Exact auxiliary checks for the six-anchor notes, Python 3 standard library.
This checks envelope counts and polynomial identities, not the field-theoretic
arguments that justify their use. No general-position test or numeric tolerances.
"""
from itertools import combinations, product

if not __debug__:
    raise SystemExit("Enable assertions")
V = range(6)
edges = tuple(combinations(V, 2))
triples = tuple(map(set, combinations(V, 3)))

def coverage(F):
    return sum(any(T.issuperset(e) for e in F) for T in triples)

def forest_size(F):
    p = list(V)
    for a, b in F:
        x, y = p[a], p[b]
        p = [x if z == y else z for z in p]
    return len(p) - len(set(p))

caps = [max(coverage(F) for F in combinations(edges, i)) for i in range(6)]
assert caps == [0, 4, 8, 12, 14, 17], caps
rank = min(forest_size(F) for F in combinations(edges, 7))
assert rank == 4
print("max windows, 0..5 marked edges:", caps, "min forest size, 7 edges:", rank)

# O at 0 with opposite 1. For 23 and 45 the old antipodal pairs, all
# four transversal edges have the same radius. They enter as a unit.
cross = {(2,4), (2,5), (3,4), (3,5)}
def O_allowed(F):
    return (not cross.intersection(F) or cross.issubset(F)) and all(
        sum(i in edge for edge in F) <= 2 for i in range(1,6))
Ocap = max(n for n in range(11) if any(O_allowed(F) for F in
           combinations(list(combinations(range(1,6), 2)), n)))
assert Ocap == 4
mx, mn = 0, 100
for a,b,c,d in product(range(2), repeat=4):
    for o,nx,ny in product(range(3), repeat=3):
        if c+o+nx > 2 or d+o+ny > 2:
            continue
        base = caps[a+b+c+d]
        if o+nx+ny:
            # Active nontrivial hit forces a matching on the opposite side.
            # Any C (or D in the opposite argument) excludes its start.
            mcap = min(2 if c and o+nx else 3, 2 if d and o+ny else 3)
            mx = max(mx, base + mcap-a + nx+ny + Ocap*o)
        else:
            mn = min(mn, 20-base+a)
assert mx <= 19 and mn == 7
print("O cap:", Ocap, "with O or N at most", mx, "without O or N need m >=", mn)

# Exact Cartesian interpolation. Each difference has individual degree
# at most 6 in any indeterminate (by inspection), so 7 values suffice.
for r,B,s in product(range(-3,4), repeat=3):
    D = B*B+s*s
    p = r*D-s*(1+r*r)*B
    q = D-s*s*(1+r*r)
    h = B-r*s
    assert p == (r*B-s)*h and q == (B+r*s)*h
    assert (1+r*r)*p*D*h == (p*p+q*q)*(r*h+s*(r*r-1))
    assert (1+r*r)*q*D*h == (p*p+q*q)*(h+2*r*s)
for r,u,v,s in product(range(-3,4), repeat=4):
    h = v*(1-r*r)+2*r*u
    assert -v*(r*h+s*(r*r-1))+u*(h+2*r*s) == (-v*r+u+s)*h
# D=(l+h*b)^2-c*(1+b*b) in the companion note.
for l,h,c in product(range(-3,4), repeat=3):
    assert (2*l*h)**2-4*(h*h-c)*(l*l-c) == 4*c*(l*l+h*h-c)
# Product of circle powers in perpendicular coordinates, R = radius squared
for x,y,s,R in product(range(-3,4), repeat=4):
    assert ((x-s)**2+y*y-R)*((x+s)**2+y*y-R) == (
        (x*x+y*y-R-s*s)**2 + 4*s*s*y*y-4*s*s*R)
print("parallel-C leading terms and chord discriminant: exact polynomial checks OK")
