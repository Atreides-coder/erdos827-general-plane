"""All fifth points supporting a nondegenerate rectangular hyperbola of sixth points."""
import json
from fractions import Fraction
from itertools import combinations

from flint import fmpq_poly, fmpz_poly

import Erdos827ExceptionalCircleProjection as circles
from Erdos827FivePointCompatibility import Element, Field, Vertex, real_roots

if not __debug__:
    raise RuntimeError("The assertions must be enabled.")

A, BASE = circles.A, circles.ANCHORS


def multiplication(z, w):
    return z[0]*w[0]-z[1]*w[1], z[0]*w[1]+z[1]*w[0]


def difference(z, w):
    return z[0]-w[0], z[1]-w[1]


def hyperbola_data():
    curves = {}
    for i, j in combinations(A, 2):
        for k in (n for n in A if n != i and n != j):
            a, b, c = [BASE[n] for n in (i, j, k)]
            variables = (circles.fixed.X, circles.fixed.Y)
            u = multiplication(difference(variables, a), difference(variables, b))
            v = multiplication(difference(c, a), difference(c, b))
            p = u[1]*v[0] - u[0]*v[1]
            factors = circles.fixed.factors(p)
            if len(factors) != 1:
                assert all(h.total_degree() == 1 for h in factors.values())
                continue
            [(name, h)] = factors.items()
            assert h.total_degree() == 2
            coeff = h.to_dict()
            a2, b2, c2, d2, e2, f2 = [coeff.get(m, 0) for m in ((2,0),(1,1),(0,2),(1,0),(0,1),(0,0))]
            assert a2+c2 == 0 and b2*b2 > 4*a2*c2
            assert circles.fixed.determinant3(((2*a2,b2,d2),(b2,2*c2,e2),(d2,e2,2*f2)))
            assert name not in curves
            curves[name] = (i, j, k, h)
    return curves


def rational_vertex(p, shear):
    t = p[0]-shear*p[1]
    h = fmpz_poly([-t, 1])
    [r] = real_roots({str(h):h})
    return Vertex(r, Field(h), fmpq_poly([p[0]]), fmpq_poly([p[1]]))


def evaluate_curve(h, field, z):
    x, y = (q.val for q in z)
    return sum((x**i*y**j*c) for (i,j), c in h.to_dict().items()) % field.mod


def classify(v, curves):
    pts = [tuple(Element(v.field, n) for n in p) for p in BASE]
    pts.append((Element(v.field, v.x), Element(v.field, v.y)))
    geo = circles.EuclideanGeometry(pts)
    if not geo.general(range(5)) or not geo.bad(range(5)):
        return []
    good = [four for four in circles.FOURS if not geo.bad(four)]
    result = []
    for name, (i, j, k, h) in curves.items():
        on = [n for n in range(5) if evaluate_curve(h, v.field, pts[n]) == 0]
        assert set(on) & set(A) == {i,j,k}
        center2 = [BASE[i][t]+BASE[j][t] for t in range(2)]
        antipodes = [(a,b) for a,b in combinations(on, 2)
                     if all(pts[a][t]+pts[b][t] == center2[t] for t in range(2))]
        if all(len(set(on) & set(four)) >= 3 and
               any(a in four and b in four for a,b in antipodes) for four in good):
            result.append(name)
    return sorted(result)


def compute(shear):
    curves = hyperbola_data()
    vertices, _, _ = circles.all_intersections(shear)
    from_intersections = len(vertices)
    for i, j, k, _ in curves.values():
        p = tuple(BASE[i][t]+BASE[j][t]-BASE[k][t] for t in range(2))
        v = rational_vertex(p, shear)
        vertices[circles.vertex_key(v)] = v
    rows = []
    for v in vertices.values():
        selected = classify(v, curves)
        if selected:
            if v.rational():
                data = dict(point=[str(z/6) for z in v.rational_point()])
            else:
                data = dict(scaled_algebraic=v.json())
            rows.append(dict(**data, hyperbolas=selected))
    assert all("point" in row for row in rows)
    rows.sort(key=lambda r: tuple(map(Fraction, r["point"])))
    return dict(non_degenerate_anchor_hyperbolas=len(curves),
                from_intersections=from_intersections,
                all_candidates=len(vertices), fifths=rows)


if __name__ == "__main__":
    report = compute(37)
    assert report == compute(41)
    assert (report["non_degenerate_anchor_hyperbolas"], report["all_candidates"]) == (11,325)
    geometric = []
    for i, j, k, _ in hyperbola_data().values():
        geometric.append(tuple(Fraction(BASE[i][t]+BASE[j][t]-BASE[k][t], 6) for t in range(2)))
    opposite = {tuple(Fraction(-c, 6) for c in p) for p in BASE}
    assert len(set(geometric)) == 11 and set(geometric).isdisjoint(opposite)
    assert {tuple(map(Fraction,row["point"])) for row in report["fifths"]} == set(geometric) | opposite
    for row in report["fifths"]:
        if tuple(map(Fraction,row["point"])) in opposite:
            continue
        details = circles.fiber_components(dict(point=row["point"], circles=[], count=0))
        assert not details["lines"] and not details["circular_rational_factors"]
        assert details["hyperbolas"] == row["hyperbolas"] and len(row["hyperbolas"]) == 1
        row["good_quads"] = details["good_quads"]
    print(json.dumps(report, indent=2, sort_keys=True))
