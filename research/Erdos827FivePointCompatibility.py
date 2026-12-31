"""Exact extension graph of a fixed five-point Eisenstein configuration.

Requires Python >=3.10 and python-flint 0.9.0. Run without -O.
Outputs all algebraic vertices and the simultaneous-extension counts as JSON.
"""

import argparse
import json
from collections import Counter
from fractions import Fraction
from functools import cache
from itertools import combinations
from math import comb
from pathlib import Path
from typing import NamedTuple

from flint import arb, ctx, fmpq_mpoly_ctx, fmpq_poly, fmpz_mpoly_ctx, fmpz_poly

if not __debug__:
    raise RuntimeError("Run without -O: the assertions are part of this certificate.")

BASE = ((1, 0), (0, 1), (-1, -1), (4, 1), (-1, 3))
SHEARS = (17, 19, 23, 29)
SCALE = 2**42
ctx.prec = 200


class Geometry:
    """Eisenstein coordinates, with field operations or enclosing intervals."""

    def __init__(self, points):
        self.points = points
        self.distance = cache(self._distance)
        self.area = cache(self._area)
        self.circle = cache(self._circle)
        self.score = cache(self._score)

    def _distance(self, i, j):
        a, b = self.points[i], self.points[j]
        x, y = a[0] - b[0], a[1] - b[1]
        return x*x - x*y + y*y

    def _area(self, i, j, k):
        a, b, c = (self.points[n] for n in (i, j, k))
        return (a[0]-c[0])*(b[1]-c[1]) - (a[1]-c[1])*(b[0]-c[0])

    def _circle(self, i, j, k, l):
        return (self.distance(i, l)*self.area(j, k, l)
                - self.distance(j, l)*self.area(i, k, l)
                + self.distance(k, l)*self.area(i, j, l))

    def score_parts(self, i, j, k):
        # Score is 1/(3 R^2), where R is the Euclidean circumradius.
        return self.area(i, j, k)**2, self.distance(i, j)*self.distance(i, k)*self.distance(j, k)

    def _score(self, i, j, k):
        n, d = self.score_parts(i, j, k)
        return n/d

    def general(self, ids):
        return (all(self.area(*t) != 0 for t in combinations(ids, 3))
                and all(self.circle(*t) != 0 for t in combinations(ids, 4)))

    def bad(self, ids):
        scores = [self.score(*t) for t in combinations(ids, 3)]
        return any(a == b for a, b in combinations(scores, 2))

    def admissible(self):
        ids = range(len(self.points))
        return self.general(ids) and all(self.bad(t) for t in combinations(ids, 5))


def factor_windows():
    ring = fmpz_mpoly_ctx.get(("X", "Y"))
    x, y = ring.gens()
    geo = Geometry([tuple(map(ring.constant, p)) for p in BASE] + [(x, y)])
    forbidden = set()
    for size, test in ((2, geo.distance), (3, geo.area), (4, geo.circle)):
        for indices in combinations(range(6), size):
            p = test(*indices)
            assert p
            forbidden.update(str(h) for h, _ in p.factor()[1])
    groups, polynomials = [], {}
    for four in combinations(range(5), 4):
        values = [geo.score_parts(*t) for t in combinations((*four, 5), 3)]
        group = set()
        for (a, b), (c, d) in combinations(values, 2):
            p = a*d - b*c
            assert p  # With these anchors no window is identically bad.
            for h, _ in p.factor()[1]:
                key = str(h)
                if key not in forbidden:
                    polynomials[key] = h
                    group.add(key)
        groups.append(group)
    return x, y, groups, polynomials


def project(shear, x, y, groups, polynomials):
    moved = {k: p.compose(x + shear*y, y) for k, p in polynomials.items()}
    assert all(p.degrees()[1] == p.total_degree() for p in moved.values())

    @cache
    def resultant(key1, key2):
        p = moved[key1].resultant(moved[key2], 1)
        assert p and p.degrees()[1] <= 0
        return fmpz_poly([p.to_dict().get((i, 0), 0) for i in range(p.degrees()[0]+1)])

    first = min(groups, key=len)
    result = {}
    for key in sorted(first):
        remaining = None
        for group in sorted(groups, key=lambda g: len(g & first)):
            if key in group:
                continue  # A shared curve imposes no new projection constraint.
            next_factors = {}
            for other in group:
                p = resultant(*sorted((key, other)))
                if remaining is None:
                    next_factors.update((str(h), h) for h, _ in p.factor()[1])
                else:
                    next_factors.update((k, h) for k, h in remaining.items()
                                        if k not in next_factors and not p % h)
            remaining = next_factors
            if not remaining:
                break
        assert remaining is not None  # In particular no curve is common to all five.
        result.update(remaining)
    return result


class Root(NamedTuple):
    lo: int
    hi: int
    box: arb
    polynomial: fmpz_poly


def real_roots(polynomials):
    result = []
    for p in polynomials.values():
        roots = p.complex_roots()
        assert sum(mult for _, mult in roots) == p.degree()
        for z, mult in roots:
            assert mult == 1
            if not z.imag.is_zero():
                assert not z.imag.contains(0)
                continue
            box = z.real
            lo = int((box.lower()*SCALE).floor().unique_fmpz())
            hi = int((box.upper()*SCALE).ceil().unique_fmpz())
            result.append(Root(lo, hi, box, p))
    result.sort(key=lambda r: r.lo)
    assert all(a.hi < b.lo for a, b in zip(result, result[1:]))
    return result


def locate(roots, lo, hi):
    # All isolators are disjoint. Verify the uniqueness of this match separately.
    hits = [r for r in roots if r.lo <= hi and lo <= r.hi]
    assert len(hits) <= 1
    return hits[0] if hits else None


def trim(coefficients):
    while coefficients and not coefficients[-1]:
        coefficients.pop()
    return coefficients


class Field:
    """Q[t]/(m), and Euclidean algorithms for the additional variable S."""

    def __init__(self, p):
        self.mod = fmpq_poly(p.coeffs())
        self.t = fmpq_poly([0, 1]) % self.mod

    def mul(self, a, b):
        return (a*b) % self.mod

    def inv(self, a):
        d, u, _ = a.xgcd(self.mod)
        assert d == 1
        return u % self.mod

    def divrem(self, a, b):
        a = list(a)
        quotient = [fmpq_poly() for _ in a]
        inv = self.inv(b[-1])
        while len(a) >= len(b):
            d = len(a)-len(b)
            u = self.mul(a[-1], inv)
            quotient[d] = u
            for i, c in enumerate(b):
                a[d+i] -= self.mul(u, c)
            trim(a)
        return trim(quotient), a

    def gcd(self, a, b):
        while b:
            a, b = b, self.divrem(a, b)[1]
        return [self.mul(c, self.inv(a[-1])) for c in a] if a else []

    def transformed(self, p, k, l):
        # Coefficients of p(k*S+l*t) in S.
        coeffs = [fmpq_poly() for _ in range(p.degree()+1)]
        for i, c in enumerate(p.coeffs()):
            for j in range(i+1):
                coeffs[j] += (self.t**(i-j)*c*comb(i,j)*k**j*l**(i-j)) % self.mod
        return trim(coeffs)


def evaluate(poly, x):
    ans = arb(0)
    for c in reversed(poly.coeffs()):
        ans = ans*x + arb(c)
    return ans


class Element:
    def __init__(self, field, val):
        self.field = field
        self.val = val if isinstance(val, fmpq_poly) else fmpq_poly([val])

    def __add__(self, b):
        return Element(self.field, self.val + b.val)

    def __sub__(self, b):
        return Element(self.field, self.val - b.val)

    def __mul__(self, b):
        return Element(self.field, self.field.mul(self.val, b.val))

    def __truediv__(self, b):
        return Element(self.field, self.field.mul(self.val, self.field.inv(b.val)))

    def __eq__(self, b):
        return self.val == (b.val if isinstance(b, Element) else b)

    def __pow__(self, n):
        assert n == 2
        return self*self


class Vertex(NamedTuple):
    root: Root
    field: Field
    x: fmpq_poly
    y: fmpq_poly

    def rational(self):
        return max(self.x.degree(), self.y.degree()) <= 0

    def rational_point(self):
        assert self.rational()
        return tuple(Fraction(str(p[0])) for p in (self.x, self.y))

    def at_root(self):
        return tuple(evaluate(p, self.root.box) for p in (self.x, self.y))

    def json(self):
        return dict(m=[int(c) for c in self.root.polynomial.coeffs()],
                    t_bracket=[self.root.lo, self.root.hi],
                    x=[str(c) for c in self.x.coeffs()], y=[str(c) for c in self.y.coeffs()])


def lift_vertices(roots):
    vertices, rejects = [], Counter()
    paired = 0
    for a in roots[0]:
        for b in roots[1]:
            c = locate(roots[2], 3*b.lo-2*a.hi, 3*b.hi-2*a.lo)
            if c is None:
                continue
            d = locate(roots[3], 6*b.lo-5*a.hi, 6*b.hi-5*a.lo)
            if d is None:
                continue
            paired += 1
            field = Field(a.polynomial)
            g = field.gcd([fmpq_poly([v]) for v in b.polynomial.coeffs()],
                          field.transformed(c.polynomial, 3, -2))
            g = field.gcd(g, field.transformed(d.polynomial, 6, -5))
            assert len(g) == 2 and g[1] == 1
            w = -g[0]
            assert evaluate(w, a.box).overlaps(b.box)
            y = (field.t-w)/2
            x = field.t+17*y
            v = Vertex(a, field, x, y)
            geo = Geometry([tuple(Element(field, j) for j in p) for p in BASE]
                           + [(Element(field, x), Element(field, y))])
            if any(x == p and y == q for p, q in BASE):
                rejects["anchor"] += 1
            elif not geo.general(range(6)):
                rejects["degenerate"] += 1
            elif not all(geo.bad(t) for t in combinations(range(6), 5)):
                rejects["rainbow"] += 1
            else:
                vertices.append(v)
    return paired, dict(rejects), vertices


def polynomial_at_two(coeffs, u, v):
    val = arb(0)
    for coeff in reversed(coeffs):
        val = val*v + evaluate(coeff, u)
    return val


def zero_at_pair(p, left, right):
    """Exact zero test via gcd over the left field and real embedding selection."""
    field = left.field
    if p:
        grouped = [dict() for _ in range(p.degrees()[1]+1)]
        for (i, j), c in p.to_dict().items():
            grouped[j][i] = c
        coeffs = [fmpq_poly([g.get(i, 0) for i in range(max(g, default=-1)+1)]) % field.mod
                  for g in grouped]
    else:
        coeffs = []
    mod = [fmpq_poly([c]) for c in right.field.mod.coeffs()]
    g = field.gcd(mod, trim(coeffs))
    if len(g) == 1:
        return False
    if len(g) == len(mod):
        return True
    h, rem = field.divrem(mod, g)
    assert not rem
    g_val = polynomial_at_two(g, left.root.box, right.root.box)
    h_val = polynomial_at_two(h, left.root.box, right.root.box)
    assert not (g_val.contains(0) and h_val.contains(0))
    return not h_val.contains(0)


def rational_geometry(vertices):
    return Geometry([tuple(map(Fraction, p)) for p in BASE] +
                    [v.rational_point() for v in vertices])


def pair_graph(vertices):
    base_ids = tuple(range(5))
    geom = Geometry([tuple(map(arb, p)) for p in BASE] + [v.at_root() for v in vertices])
    ids = range(len(geom.points))
    # Thus all vertices are distinct, and interval divisions exclude zero.
    assert all(geom.distance(i, j) > 0 for i, j in combinations(ids, 2))

    @cache
    def possibly_bad(indices):
        scores = [geom.score(*t) for t in combinations(indices, 3)]
        return any(a.overlaps(b) for a, b in combinations(scores, 2))

    ring = fmpq_mpoly_ctx.get(("u", "v"))

    def univ_to_bivar(poly, axis):
        return ring.from_dict({((i, 0) if axis == 0 else (0, i)): c
                               for i, c in enumerate(poly.coeffs()) if c})

    pairs_tested, edges = 0, []
    for i, j in combinations(range(len(vertices)), 2):
        global_ids = (*base_ids, 5+i, 5+j)
        if not all(possibly_bad(t) for t in combinations(global_ids, 5)):
            continue
        pairs_tested += 1
        left, right = vertices[i], vertices[j]
        if left.rational() and right.rational():
            if rational_geometry((left, right)).admissible():
                edges.append((i, j))
            continue
        # Every remaining pair with an irrational coordinate happens to be
        # degenerate. The interval filter only schedules exact equality tests.
        pts = [tuple(map(ring.constant, p)) for p in BASE]
        pts += [tuple(univ_to_bivar(z, k) for z in (v.x, v.y))
                for k, v in enumerate((left, right))]
        symbolic = Geometry(pts)

        def has_exact_degeneracy():
            for size, enclosure, polynomial in ((3, geom.area, symbolic.area),
                                                 (4, geom.circle, symbolic.circle)):
                for t in combinations(range(7), size):
                    if enclosure(*(global_ids[n] for n in t)).contains(0):
                        if zero_at_pair(polynomial(*t), left, right):
                            return True
            return False

        assert has_exact_degeneracy(), (i, j)
    return pairs_tested, edges


def compute():
    x, y, windows, factors = factor_windows()
    projections = [project(s, x, y, windows, factors) for s in SHEARS]
    roots = [real_roots(ps) for ps in projections]
    pairs, rejected, vertices = lift_vertices(roots)
    survivors, edges = pair_graph(vertices)
    edge_set = set(edges)
    # Enumerate graph triangles from their two smallest vertices.
    triangles = [(i, j, k) for i, j in edges for k in range(j+1, len(vertices))
                 if (i, k) in edge_set and (j, k) in edge_set]
    assert len(triangles) == 1  # Also rules out all cliques of size 4.
    assert rational_geometry([vertices[i] for i in triangles[0]]).admissible()
    degrees = Counter(v.root.polynomial.degree() for v in vertices)
    data = dict(base=BASE, primitive_element="t=x-17y", denominator=SCALE,
                window_factor_counts=list(map(len, windows)),
                projection_polynomial_counts=list(map(len, projections)),
                projection_root_counts=list(map(len, roots)), lifted=pairs, rejected=rejected,
                vertex_degrees=dict(sorted(degrees.items())), vertex_count=len(vertices),
                pair_count=comb(len(vertices), 2), interval_survivors=survivors,
                edge_count=len(edges), vertices=[v.json() for v in vertices],
                edges=edges, triangles=triangles)
    assert (data["vertex_count"], data["edge_count"]) == (217, 12)
    return data


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    target = parser.add_mutually_exclusive_group()
    target.add_argument("--write-json", type=Path)
    target.add_argument("--check-json", type=Path)
    args = parser.parse_args()
    data = compute()
    content = json.dumps(data, ensure_ascii=True, separators=(",", ":"), sort_keys=True) + "\n"
    if args.write_json:
        args.write_json.write_text(content, encoding="ascii")
    if args.check_json:
        assert content == args.check_json.read_text(encoding="ascii")
    print(json.dumps({k: v for k, v in data.items() if k != "vertices"},
                     ensure_ascii=False, sort_keys=True))


if __name__ == "__main__":
    main()
