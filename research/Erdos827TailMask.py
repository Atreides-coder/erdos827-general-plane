"""Test the three-table obstruction on a control from Erdos827HitControl.
Arb certifies the input and the old-coordinate resultants. The combinatorial
test reads three restricted partitions, never a comparison using all of XYZ.
"""
from collections import Counter
from itertools import combinations
from Erdos827HitControl import classes, p, radii
from flint import arb, arb_poly, arb_mat

if not __debug__:
    raise SystemExit("Run without -O")


def partition_without(label):
    # Reassign names separately in each copy; never compare two tables' class ids.
    names = {}
    return {frozenset(t): names.setdefault(key, len(names))
            for t, key in classes.items() if label not in t}


def excess(vertices, edges):
    # Any partial permutation has at most |C| edges on each component C.
    unseen = set(vertices)
    result = 0
    while unseen:
        stack = [unseen.pop()]
        component = set(stack)
        while stack:
            v = stack.pop()
            for e in edges:
                if v in e:
                    for w in e & unseen:
                        unseen.remove(w)
                        component.add(w)
                        stack.append(w)
        result += max(0, sum(e <= component for e in edges) - len(component))
    return result


def sub(a, b):
    return a[0] - b[0], a[1] - b[1]


def dot(a, b):
    return a[0] * b[0] + a[1] * b[1]


def norm(a):
    return dot(a, a)


def perp(a):
    return -a[1], a[0]


def times(k, a):
    return k * a[0], k * a[1]


def centers(y, z, r2):
    mid = times(arb(1)/2, sub(y, times(-1, z)))
    e = sub(y, z)
    delta = r2 / norm(e) - arb(1)/4
    if delta < 0:
        return []
    # Strictly non-diametral in this control. Abort on any unsure comparison.
    assert delta > 0
    g = delta.sqrt()
    return [sub(mid, times(s*g, perp(e))) for s in (1, -1)]


def terms(c, y, z, a, b, line, diameter=False):
    # At X = 2C-Y, the rays have directions C-Y and 2C-Y-Z.
    # For diameter YZ, the directions are perpendicular.
    if diameter:
        m = perp(line)
        scale2 = 1
    else:
        k = sub(sub(times(2, c), y), z)
        v = sub(c, y)
        alpha = dot(k, v)
        beta = dot(k, perp(v))
        scale2 = alpha**2 + beta**2
        m = (alpha*line[0] - beta*line[1], beta*line[0] + alpha*line[1])

    def distance(t):
        return norm(sub(y,t))*norm(line) + 4*dot(line,sub(c,y))*dot(line,sub(c,t))

    left = distance(a)*norm(sub(y,a))*dot(perp(m),sub(b,z))**2
    right = scale2*distance(b)*norm(sub(z,b))*dot(perp(line),sub(a,y))**2
    return left, right


def form(c, y, z, a, b):
    # Affine coefficients of the homogeneous quartic, including zero leading terms.
    line = arb_poly([1]), arb_poly([0, 1])
    left, right = terms(c, y, z, a, b, line)
    return left - right


def resultant(f, g):
    # Fixed degrees 4,4 test the point at infinity as well.
    return arb_mat([[w[j-i] if i <= j <= i+4 else 0 for j in range(8)]
                    for w in (f, g) for i in range(4)]).det()


def check_formula():
    # Integer cross-products against the original circumradius formula.
    c, y = (0, 0), (3, -4)
    a, b = (1, 6), (-2, 1)
    checks = 0
    for z in [(0, -5), (-3, 4)]:
        for x in [(3, 4), (-4, -3), (5, 0)]:
            line = sub(x, y)
            left, right = terms(c, y, z, a, b, line, z == (-3, 4))

            def ratio(u, v):
                num = norm(sub(x,u))*norm(sub(x,v))*norm(sub(u,v))
                den = dot(perp(sub(x,u)),sub(v,u))**2
                return num, den

            na, da = ratio(y,a)
            nb, db = ratio(z,b)
            assert da*db*left*right and left*da*nb == right*db*na
            checks += 1
    t = arb_poly([0, 1])
    assert resultant(t**3, t**3+1).is_zero()  # share [0:1] when homogenized to degree 4
    assert abs(resultant(t**4, t**3+1)) > 0
    print("Exact checks including vertical and diameter:", checks)


def disjoint_test(y, z, reference, edges):
    # Only the old coordinates and the radius of one old triangle are used.
    assert 12 not in reference and 12 not in {y,z}
    r2 = radii[classes[tuple(sorted(reference))]] / 4
    circles = centers(p[y],p[z],r2)
    audits['circle pairs' if circles else 'too long'] += 1
    for cen in circles:
        oriented = [(a,b) for e in edges for a,b in (tuple(e),tuple(e)[::-1])]
        F = {(a,b):form(cen,p[y],p[z],p[a],p[b]) for a,b in oriented}
        for a,b in combinations(F,2):
            if set(a).isdisjoint(b):
                det = resultant(F[a],F[b])
                assert det>0 or det<0
                audits['nonzero'] += 1


def bound(x, y, z, L, without_x, without_y, without_z):
    """Checks hypotheses directly on three separate partitions."""
    B = set(range(13)) - {x, y, z}
    assert L <= B
    pilot = {without_x[frozenset(t)]: frozenset(t) for t in combinations(B, 3)}
    def old(*t):
        return without_x[frozenset(t)]
    assert all(old(y,a,b) != old(z,a,b) for a,b in combinations(L,2))
    rows = Counter(old(y,z,a) for a in L)
    colors = {}
    for a,b in combinations(L,2):
        values = {old(*t) for t in combinations((y,z,a,b),3)}
        if len(values) == 4:
            assert values <= pilot.keys()
            colors[frozenset((a,b))] = values
    # No requirement that Xab values for different pairs be distinct.
    representatives = [pilot[v] for v in set().union(*colors.values())]
    for label, table in [(y, without_z), (z, without_y)]:
        spokes = [table[frozenset((x, label, a))] for a in L]
        links = {table[e | {x}] for e in colors}
        assert len(set(spokes)) == len(spokes) and links.isdisjoint(spokes)
        assert (set(spokes) | links).isdisjoint(table[t] for t in representatives)
    # All possible deletions from the direction constraint.
    old_bound, fresh_bound, joint = 45, 45, 45
    checked = set()
    for star in [set()] + [{a} for a in L]:
        for radius in set().union(*colors.values()):
            if rows[radius] >= 2:
                continue  # forbidden third observer on yz
            E = [e for e,c in colors.items() if not (e & star) and radius not in c]
            local = excess(L - star, E)
            old_bound = min(old_bound, local)
            if local < 3:
                if radius not in checked:
                    base = [e for e,c in colors.items() if radius not in c]
                    disjoint_test(y, z, pilot[radius], base)
                    checked.add(radius)
                local = max(local,len(E)-3)
            joint = min(joint, local)
        for d in range(3):
            for direct in combinations(L - star, d):
                V = L - star - set(direct)
                E = [e for e in colors if e <= V]
                # With a direct spoke, the same radius cannot also equal an Xab.
                # If no direct spoke, an Xab value may even repeat on a cycle.
                fresh_bound = min(fresh_bound, max(0, excess(V,E) - (0 if d else len(V))))
    return len(colors), old_bound, fresh_bound, min(joint,fresh_bound)


check_formula()
X = 12
tables = {i:partition_without(i) for i in range(13)}
audits = Counter()
data = Counter()
for Y,Z in combinations(range(12),2):
    if Y//2 == Z//2:
        continue
    L = set(range(12)) - {Y, Z, Y^1, Z^1}
    result = bound(X,Y,Z,L,tables[X],tables[Y],tables[Z])
    data[result] += 1
print("Three independently relabelled deletion tables per test")
print("(old pairs, old color, fresh color, with geometry), count:", sorted(data.items()))
assert data == Counter({(24,7,3,3):48, (24,0,3,3):12})
print("Additional checks on the 12 undecided tables:",sorted(audits.items()))
assert audits == Counter({'circle pairs':10,'too long':2,'nonzero':1600})
print("Three or more good windows forced, without using the coordinates of X:",60)
