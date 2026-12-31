"""All fifth points admitting an arc of sixth points on a circle for four anchors.

Run next to Erdos827ExceptionalFifth.py and Erdos827FivePointCompatibility.py.
Coordinates are Euclidean and scaled by 6; python-flint 0.9.0 is required.
"""
import json
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations

from flint import fmpq_poly, fmpz_poly

import Erdos827ExceptionalFifth as fixed
from Erdos827FivePointCompatibility import Element, Field, Geometry, Vertex, real_roots, trim

if not __debug__:
    raise RuntimeError("The assertions must be enabled.")

A = tuple(range(4))
ANCHORS = fixed.FIXED[:4]
FOURS = list(combinations(range(5), 4))


class EuclideanGeometry(Geometry):
    def _distance(self, i, j):
        a, b = self.points[i], self.points[j]
        u, v = a[0]-b[0], a[1]-b[1]
        return u*u + v*v


def groups():
    forbidden = {}
    for size, test in ((1, fixed.norm), (2, fixed.area), (3, fixed.circle)):
        for t in combinations(A, size):
            forbidden.update(fixed.factors(test(*t, fixed.MOVING)))
    result = []
    for i in A:
        tris = combinations(tuple(j for j in A if j != i)+(fixed.MOVING,), 3)
        factors = {}
        for t1, t2 in combinations(tris, 2):
            n, d = fixed.radius(t1)
            m, e = fixed.radius(t2)
            factors.update(fixed.factors(n*e-m*d))
        kept = {k: f for k, f in factors.items() if k not in forbidden}
        assert len(kept) == 6
        result.append(kept)
    return result


def in_field(p, k):
    """Write p(T,Y) as a polynomial in Y with coefficients in Q[T]/(k)."""
    terms = p.to_dict()
    deg_x, deg_y = p.degrees()
    return trim([fmpq_poly([terms.get((i, j), 0) for i in range(deg_x+1)]) % k.mod
                 for j in range(deg_y+1)])


def intersection(f, g, shear):
    result = f.resultant(g, 1)
    assert result and result.degrees()[1] <= 0
    coeffs = result.to_dict()
    p = fmpz_poly([coeffs.get((i, 0), 0) for i in range(result.degrees()[0]+1)])
    for h, _ in p.factor()[1]:
        field = Field(h)
        d = field.gcd(in_field(f, field), in_field(g, field))
        assert len(d) >= 2
        deriv = trim([c*i for i, c in enumerate(d) if i])
        repeated = field.gcd(d, deriv)
        d, rem = field.divrem(d, repeated)
        assert not rem and len(d) == 2 and d[1] == 1
        y = -d[0]
        x = field.t + shear*y
        for r in real_roots({str(h): h}):
            yield Vertex(r, field, x, y)


def vertex_key(v):
    return (str(v.root.polynomial), v.root.lo, v.root.hi, str(v.x), str(v.y))


def all_intersections(shear):
    by_anchor = groups()
    polynomials = {k: p.compose(fixed.X + shear*fixed.Y, fixed.Y)
                   for group in by_anchor for k, p in group.items()}
    assert all(f.degrees()[1] == f.total_degree() for f in polynomials.values())
    vertices, possible_pairs = {}, defaultdict(set)
    counts = {}
    for i, j in combinations(A, 2):
        assert set(by_anchor[i]).isdisjoint(by_anchor[j])
        keys = set()
        for a in by_anchor[i]:
            for b in by_anchor[j]:
                for v in intersection(polynomials[a], polynomials[b], shear):
                    key = vertex_key(v)
                    vertices[key] = v
                    possible_pairs[key].add((i, j))
                    keys.add(key)
        counts[str((i, j))] = len(keys)
    return vertices, possible_pairs, counts


def find_circles(v, pairs):
    k = v.field
    geo = EuclideanGeometry([tuple(Element(k, c) for c in a) for a in ANCHORS]
                            + [(Element(k, v.x), Element(k, v.y))])
    if not geo.general(range(5)):
        return None
    tris = {t: geo.score(*t).val for t in combinations(range(5), 3)}
    good = []
    for four in FOURS:
        scores = [tris[t] for t in combinations(four, 3)]
        if all(a != b for a, b in combinations(scores, 2)):
            good.append((four, scores))
    assert good and good[0][0] == A
    assert geo.bad(range(5))  # Any general intersection forces a bad four-set.
    circles = []
    for i, j in pairs:
        if any(i not in four or j not in four for four, _ in good):
            continue
        chord = sum((a-b)**2 for a, b in zip(ANCHORS[i], ANCHORS[j]))
        for score in good[0][1]:
            assert score.degree() == 0
            r = 1 / Fraction(str(score[0]))  # 4R² in the scaled coordinates.
            count = int(r >= chord) + int(r > chord)
            if not count or any(score not in scores for _, scores in good):
                continue
            unavailable = sum(tris[tuple(sorted((i,j,h)))] == score
                              for h in range(5) if h != i and h != j)
            assert unavailable <= count
            if count > unavailable:
                circles.append((i, j, str(r/36), count-unavailable))
    return sorted(circles)


def compute(shear):
    vertices, pairs, counts = all_intersections(shear)
    viable = []
    general = 0
    for key, v in vertices.items():
        circles = find_circles(v, pairs[key])
        if circles is not None:
            general += 1
        if circles:
            assert v.rational(), v.json()
            point = [str(c/6) for c in v.rational_point()]
            viable.append(dict(point=point, circles=circles,
                               count=sum(n for _, _, _, n in circles)))
    viable.sort(key=lambda row: tuple(map(Fraction, row["point"])))
    return dict(fiber_intersections=counts, distinct_intersections=len(vertices),
                general_intersections=general, circle_fibers=viable)


def fiber_components(row):
    """Independent check: factor the moving-sixth-point equations for this fifth point."""
    fifth = [6*Fraction(c) for c in row["point"]]
    assert all(c.denominator == 1 for c in fifth)
    coords = [*ANCHORS, tuple(int(c) for c in fifth)]
    numeric = EuclideanGeometry([tuple(map(Fraction, p)) for p in coords])
    good = [t for t in FOURS if len({numeric.score(*s) for s in combinations(t, 3)}) == 4]
    ring = fixed.RING
    table = EuclideanGeometry([tuple(map(ring.constant, p)) for p in coords]+[(fixed.X, fixed.Y)])
    forbidden = set()
    for size, test in ((1, table.distance), (2, table.area), (3, table.circle)):
        for t in combinations(range(5), size):
            forbidden.update(fixed.factors(test(*t, 5)))
    polynomials, windows = {}, []
    for four in good:
        ratios = [table.score_parts(*t) for t in combinations((*four, 5), 3)]
        group = set()
        for (a, b), (c, d) in combinations(ratios, 2):
            factors = fixed.factors(a*d-c*b)
            polynomials.update(factors)
            group.update(factors)
        windows.append(group - forbidden)
    common = set.intersection(*windows)
    circular = set()
    for i, j, radius, _ in row["circles"]:
        r = 36*Fraction(radius)
        n, d = table.score_parts(i, j, 5)
        assert r > int(table.distance(i, j).coefficient(0))
        circular.update(set(fixed.factors(n*r.numerator-d*r.denominator)) - forbidden)
    assert circular <= common
    circle_degrees = Counter(int(polynomials[k].total_degree()) for k in circular)
    assert set(circle_degrees) <= {2, 4}
    # Each quadratic is one circle. Each quartic here consists of the two
    # distinct real circles on the chosen chord with the given radius.
    assert circle_degrees[2] + 2*circle_degrees[4] == row["count"]
    hyperbolas, lines = [], []
    for name in sorted(common-circular):
        p = polynomials[name]
        if p.total_degree() == 1:
            lines.append(name)
            continue
        assert p.total_degree() == 2
        coeff = p.to_dict()
        a, b, c, d, e, f = [coeff.get(key, 0) for key in ((2,0),(1,1),(0,2),(1,0),(0,1),(0,0))]
        assert a+c == 0 and b*b > 4*a*c
        assert fixed.determinant3(((2*a,b,d),(b,2*c,e),(d,e,2*f)))
        hyperbolas.append(name)
    return dict(good_quads=good, circular_rational_factors=dict(circle_degrees),
                hyperbolas=hyperbolas, lines=lines)


def main():
    report = compute(37)
    # Repeat the complete projection with a different shear and real isolators.
    assert compute(41) == report
    assert list(report["fiber_intersections"].values()) == [66,56,54,54,48,53]
    assert (report["distinct_intersections"], report["general_intersections"]) == (315,288)
    fifths = {tuple(row["point"]): row["count"] for row in report["circle_fibers"]}
    assert fifths == {("-3","-1/3"):15, ("-2","-1/2"):15,
                      ("-1","-1"):15, ("-1/2","-2"):15}
    for row in report["circle_fibers"]:
        row["components"] = fiber_components(row)
        c = row["components"]
        assert len(c["good_quads"]) == 2
        assert (len(c["hyperbolas"]), len(c["lines"])) == ((2,1) if row["point"][0] == "-3" else (3,0))
    print(json.dumps(report, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
