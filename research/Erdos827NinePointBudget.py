"""Nine-point budget tests for the two twelve-point obstructions and their inversions.

Run with Python 3, python-flint and SymPy. The inversion test encloses all possible
finite poles by intersecting two explicitly enumerated pencils for antipodal bases.
"""
from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import comb

from flint import arb, ctx, fmpq
import Erdos827TwelvePointCheck as contracted
import Erdos827TwelvePointIVT as ivt
from Erdos827TwelvePlaneSaturation import six_squared_magnitudes


def check_count():
    # Choose seven other vertices but take at most one from each matched pair.
    missed = []
    for d in range(6):
        r = 5-d
        missed.append(sum(comb(r,j)*2**j*comb(11-2*r,7-j)
                          for j in range(r+1) if 0 <= 7-j <= 11-2*r))
    assert missed == [0, 16, 52, 113, 204, 330]
    worst = [0]*9
    for budget in range(1,9):
        worst[budget] = max(worst[budget-d]+missed[d] for d in range(1,min(budget,5)+1))
    guaranteed = [comb(13,9)-worst[d]-comb(9,5)*(9-d)//2 for d in range(4,9)]
    assert guaranteed == [196,133,180,207,209]
    print("Certified nine-subset lower bounds, D0=4,...,8:", guaranteed)
    # If a base has zero matches, restrict the count to subsets omitting
    # at least one endpoint. Any four-set then has at most 126-35 extensions.
    cap_four = [0]*9
    for budget in range(1,9):
        cap_four[budget] = max(cap_four[budget-d]+missed[d] for d in range(1,min(budget,4)+1))
    improved = []
    for d in range(4,9):
        no_empty = 715-cap_four[d]-63*(9-d)
        if d >= 5:
            with_empty = 385-worst[d-5]-(126-35)*(9-d)//2
            improved.append(min(no_empty,with_empty))
        else:
            improved.append(no_empty)
    assert improved == [196,203,233,242,227]
    print("Conditioning on whether a base is empty:",improved)


def check_subsets():
    # Both original examples certify that four squared magnitudes never have
    # product one (distinct signed points). Thus common-base matches are
    # exactly opposite-parameter pairs. PASCH handles five distinct magnitudes.
    pasch = {tuple(t) for t in contracted.TRIANGLES}
    seen = Counter()
    for subset in combinations(range(12),9):
        extra = 0
        base_counts = Counter()
        for quad in combinations(subset,4):
            matches = []
            for a,b in combinations(quad,2):
                c,d = set(quad)-{a,b}
                if c//2 == d//2:
                    matches.append((a,b))
                    base_counts[a,b] += 1
            extra += max(len(matches)-1,0)
        bad = 0
        for five in combinations(subset,5):
            labels = [i//2 for i in five]
            if len(set(labels)) < 5 or sum(set(t)<=set(labels) for t in pasch)>=2:
                bad += 1
        seen[len(base_counts),extra,bad]+=1
    assert seen == {(36,3,126):160, (36,6,126):60}
    print("For either twelve-point set:", dict(seen))


def ball(q):
    q = Fraction(q)
    return arb(fmpq(q.numerator, q.denominator))


def contraction_magnitudes():
    # The original exact certificate proves H maps its box into itself and
    # Lip(H)<1/100. Enclose H^12(center) and then the distance to the fixed point.
    contracted.certify_zero()
    contracted.certify_geometry()
    reference = contracted.score(contracted.TRIANGLES[0])
    equations = []
    for t in contracted.TRIANGLES[1:]:
        f = contracted.score(t)
        equations.append({k:reference.get(k,0)-f.get(k,0) for k in reference.keys()|f.keys()})
    singleton = [(x,x) for x in contracted.CENTER]
    weights = contracted.inverse([[contracted.evaluate(contracted.derivative(f,i),singleton)[0]
                                  for i in range(3)] for f in equations])
    u = list(map(ball, contracted.CENTER))
    for _ in range(12):
        values = [sum(ball(v)*u[0]**i*u[1]**j*u[2]**k for (i,j,k),v in f.items()) for f in equations]
        u = [x-sum(ball(w)*v for w,v in zip(row,values)) for x,row in zip(u,weights)]
    radius = ball(contracted.RADIUS*Fraction(1,100)**12)
    b,c,z = [x+arb(0,radius) for x in u]
    return [z.sqrt()*ball(s)*b**i*c**j for s,i,j in contracted.BASE]


def dot(a,b):
    return a[0]*b[0]+a[1]*b[1]


def normal(v):
    return -v[1],v[0]


def scale(a,v):
    return a*v[0],a*v[1]


def minus(a,b):
    return a[0]-b[0],a[1]-b[1]


class Pencil:
    def __init__(self,j,anchors):
        a = anchors[j]
        self.q = dot(a,a)
        self.u = scale(1/self.q.sqrt(),a)
        self.n = normal(self.u)
        heights = []
        for i, p in enumerate(anchors):
            if i == j:
                continue
            h = (dot(p,p)-self.q)/(2*dot(self.n,p))
            heights.extend((h,-h))
        radii = [(self.q+h*h).sqrt() for h in heights]
        self.h = [arb(0)]  # the pole circle from an opposite pair
        for i,k in combinations(range(10),2):
            if i//2 == k//2:
                assert not heights[i].contains(0)
                continue
            for sign in (1,-1):
                denom = radii[k]-sign*radii[i]
                assert not denom.contains(0)
                self.h.append((heights[i]*radii[k]-sign*heights[k]*radii[i])/denom)
        self.centers = [scale(h,self.n) for h in self.h]

    def excludes(self,p,size):
        proj = 2*dot(p,self.n)
        if proj.contains(0):
            return False  # the radial line is still possible
        required = (size-self.q)/proj
        return all(not h.overlaps(required) for h in self.h)


def intersections(a,b):
    # Line / line gives exactly the origin since the two directions differ.
    assert not dot(a.n,b.u).contains(0)
    # Concentric circles belonging to the two bases are distinct.
    assert not (a.q-b.q).contains(0)
    for line,circle in ((a,b),(b,a)):
        for center in circle.centers:
            h = dot(line.u,center)
            root = (h*h+circle.q).sqrt()
            for z in (h-root,h+root):
                yield scale(z,line.u)
    for i,A in enumerate(a.centers):
        for j,B in enumerate(b.centers):
            if i == j == 0:
                continue
            delta = minus(B,A)
            length = dot(delta,delta).sqrt()
            assert length > 0
            u = scale(1/length,delta)
            v = normal(u)
            offset = scale((a.q-b.q)/(2*length),u)
            h = dot(v,A)
            discriminant = h*h-dot(offset,offset)+2*dot(A,offset)+a.q
            if discriminant < 0:
                continue
            root = discriminant.nonnegative_part().sqrt()
            for z in (h-root,h+root):
                yield (offset[0]+z*v[0], offset[1]+z*v[1])


def verify_poles(squared):
    anchors = [(x.sqrt(),1/x.sqrt()) for x in squared]
    pencils = [Pencil(i,anchors) for i in range(6)]
    count = 0
    for i,j in combinations(range(5),2):
        remaining = pencils[j+1:]
        for p in intersections(pencils[i],pencils[j]):
            size = dot(p,p)
            for pencil in remaining:
                assert pencil.excludes(p,size), (i,j,p)
                count += 1
    print("Non-origin intersection/third-pencil tests:",count)


def check_abstract_pattern():
    """These 36 pairs cover all fives combinatorially; their direction equations fail."""
    from sympy import Matrix, ZZ
    from sympy.polys.matrices.normalforms import smith_normal_decomp

    ids = range(9)
    bases = list(combinations(ids,2))
    triples = list(combinations(ids,3))
    colors = {t: i for i,t in enumerate(triples)}
    used = set()
    rows = []
    for step, (x,y) in enumerate(((2,3),(4,6),(2,8),(3,8)), 1):
        for a in ids:
            b,c,d = ((a+s)%9 for s in (step,x,y))
            t,u = (tuple(sorted((a,b,j))) for j in (c,d))
            assert t not in used and u not in used
            used.update((t,u))
            colors[u] = colors[t]
            row = [0]*len(bases)
            for i,j,sgn in ((a,c,1),(a,d,1),(b,c,-1),(b,d,-1)):
                row[bases.index(tuple(sorted((i,j))))] += sgn
            rows.append(row)
    for a,b in bases:
        opposite = [colors[tuple(sorted((a,b,c)))] for c in ids if c not in (a,b)]
        assert len(set(opposite)) == 6
    assert all(len({colors[t] for t in combinations(q,3)})>=3 for q in combinations(ids,4))
    assert all(len({colors[t] for t in combinations(q,3)})<10 for q in combinations(ids,5))

    matrix = Matrix(rows)
    diag,left,right = [m.to_Matrix() for m in smith_normal_decomp(matrix.to_DM().convert_to(ZZ))]
    assert left*matrix*right == diag and abs(left.det()) == abs(right.det()) == 1
    divisors = [abs(int(i)) for i in diag.diagonal()]
    assert divisors == [1]*27+[2]*6+[4,76,0]
    assert len(set(right.col(35))) == 1  # the continuous freedom is a common rotation
    finite = [(j,n) for j,n in enumerate(divisors) if n>1]
    columns = [[int(x)*76//n for x in right.col(j)] for j,n in finite]
    incident = [[j for j,pair in enumerate(bases) if a in pair] for a in ids]
    checked = 0
    for coeff in product(*(range(n) for _,n in finite)):
        angle = [sum(x*y for x,y in zip(coeff,row))%76 for row in zip(*columns)]
        assert any(len({angle[j] for j in star}) < 8 for star in incident)
        checked += 1
    print("Abstract pattern: 36 matched bases, E=0, 126 failed fives;",
          checked,"direction choices all force collinearity.")


if __name__ == "__main__":
    assert __debug__
    check_count()
    ivt.main()
    check_subsets()
    verify_poles(six_squared_magnitudes())
    ctx.prec = 256
    verify_poles(contraction_magnitudes())
    check_abstract_pattern()
