"""Exact audit of the regular F_10007-rational centres of the Pasch slice.

This scan does not enumerate centres over proper extensions of F_10007.
It tests the geometric seed parameter over the algebraic closure at every
rational centre by univariate polynomial gcds.
"""

import argparse
from collections import Counter
from itertools import combinations, combinations_with_replacement, product
import json
from math import prod
from pathlib import Path
from time import monotonic
from unittest.mock import patch

from flint import fq_default_ctx, fq_default_poly_ctx, nmod_mpoly_ctx, nmod_poly

import Erdos827PaschFamilyProjection as geometry
from Erdos827IsoscelesPaschComponent import radius_terms
from Erdos827PaschFamilyProjection import cmul, det, dot, sub
from Erdos827PaschGapPolynomial import centre_polynomial
from Erdos827PaschSliceCandidates import BLOCKS, CORE, PRIME, recover


SIGNS = tuple(product((1, -1), repeat=4))
PRIORITY_QUARTETS = ((0, 1, 2, 3), (2, 3, 4, 5), (0, 1, 4, 5))
SIGNED_WINDOWS = tuple(
    (q, signs) for signs in SIGNS
    for q in (*PRIORITY_QUARTETS,
              *(k for k in geometry.QUARTETS if k not in PRIORITY_QUARTETS)))
BAD_PRODUCTS = tuple(indices for indices in combinations_with_replacement(range(6), 4)
                     if max(indices.count(i) for i in indices) <= 2)
PAIRS = tuple(combinations(range(4), 2))


def old_curve():
    ring = nmod_mpoly_ctx.get(("r", "z"), PRIME)
    r, z = ring.gens()
    return centre_polynomial((ring.constant(2), ring.constant(3), r), z)


def old_centres():
    raw = old_curve().to_dict()
    assert all(i % 2 == j % 2 == 0 for i, j in raw)
    coeffs = [nmod_poly([raw.get((2*i, 2*j), 0) for i in range(9)], PRIME)
              for j in range(7)]
    points = set()
    for r in range(2, (PRIME+1)//2):
        polynomial = nmod_poly([f(r*r % PRIME) for f in coeffs], PRIME)
        for squared, _ in polynomial.roots():
            if int(squared) == 0 or pow(int(squared), (PRIME-1)//2, PRIME) != 1:
                continue
            z = pow(int(squared), (PRIME+1)//4, PRIME)
            z = min(z, PRIME-z)
            rr, zz = pow(r, -1, PRIME), pow(z, -1, PRIME)
            points.add(min((r, z), (min(rr, PRIME-rr), min(zz, PRIME-zz))))
    assert len(points) == 1307
    return sorted(points)


def window_terms(xyz, points, radii, circle):
    x, y, z = xyz
    terms = {(a, b): radius_terms(xyz, points[a], points[b], circle)
             for a,b in PAIRS}
    zs = z*z if circle is None else z**0
    for (a,b),(n,d) in terms.items():
        for k in (a,b):
            base = tuple(j for j in range(4) if j == k or j not in (a,b))
            yield n-4*radii[base]*d*zs
    for a,b,c in combinations(range(4), 3):
        for i,j,k in ((a,b,c), (b,a,c), (c,a,b)):
            A,B,C = points[i],points[j],points[k]
            coeff = cmul(sub(A,B),sub(A,C))
            yield det(coeff, cmul((x-B[0]*z,y-B[1]*z),(x-C[0]*z,y-C[1]*z)))
    for j in range(1,4):
        other = tuple(k for k in range(1,4) if k != j)
        n,d = terms[0,j]
        nn,dd = terms[other]
        yield n*dd-nn*d


def remove(g, forbidden):
    if not forbidden:
        return g**0
    while (d := g.gcd(forbidden)).degree() > 0:
        g = g//d
    return g


def common_parameter(xyz, circle, ring, prepared, degree):
    x,y,z = xyz
    directions = tuple(f[degree] for f in xyz)
    # No finite affine point is hidden by a vanishing projective triple
    # on a nondegenerate quadratic chart or on the direct bisector.
    base = x.gcd(y).gcd(z)
    assert base.degree() == 0 and any(a != 0 for a in directions)
    at_infinity = directions[2] != 0 and directions[0]*directions[1] != directions[2]**2
    forbidden = z*(x*y-z*z)
    gcd = ring.zero()
    for points,radii in prepared:
        if at_infinity and all(w != 0 for w in window_terms(directions, points, radii, circle)):
            at_infinity = False
        if gcd.degree() or not gcd:
            value = ring.one()
            for w in window_terms(xyz, points, radii, circle):
                value *= w
                if gcd:
                    value %= gcd
                if not value:
                    break
            if gcd:
                gcd = gcd.gcd(value)
            elif value:
                gcd = value
        if 0 < gcd.degree() <= 32:
            gcd = remove(gcd, forbidden)
        if not at_infinity and gcd.degree() == 0:
            return False
    return at_infinity or (not gcd or remove(gcd, forbidden).degree() > 0)


def check_centre(field, third, center):
    ring = fq_default_poly_ctx(field)
    rho = field(2),field(3),field(third)
    try:
        means = recover(rho,field(center))
    except ZeroDivisionError:
        return "recovery pole", None
    squares = [None]*6
    for (a,b),r,w in zip(BLOCKS,rho,means):
        squares[a],squares[b] = w/r,w*r
    if any(squares[i] == squares[j] for i,j in combinations(range(6),2)):
        return "repeated old squared magnitude", None
    if any(prod(squares[i] for i in item) == 1 for item in BAD_PRODUCTS):
        return "old cocircularity", None
    roots = tuple(v.sqrt() for v in squares)

    def point(i,sign):
        t = sign*roots[i]
        return t,1/t

    scores = {}
    for triple in combinations(range(6),3):
        a,b,c = (squares[i] for i in triple)
        scores[triple] = (1+a*b)*(1+a*c)*(1+b*c)/(4*a*b*c)

    p = {(label,e):point(label,e) for label in range(6) for e in (1,-1)}
    prepared = [(tuple(p[i,e] for i,e in zip(labels,signs)),
                 {tri:scores[tuple(labels[i] for i in tri)]
                  for tri in combinations(range(4),3)})
                for labels,signs in SIGNED_WINDOWS]

    with patch.multiple(geometry, FIELD=field, RING=ring, T=ring.gen(),
                        point=point, radius_squared=lambda labels:scores[tuple(sorted(labels))]):
        for index,(support,a,b,c,coeff) in enumerate(geometry.coedges(CORE)):
            if support[min(support)] != 1:
                continue
            if dot(sub(a,b),sub(a,b)) != dot(sub(a,c),sub(a,c)):
                xyz, degree = geometry.coedge_projection(a,b,c,coeff),2
            else:
                # The other component is the forbidden old chord.
                dx,dy = sub(c,b)
                xyz = a[0]-dy*ring.gen(),a[1]+dx*ring.gen(),ring.one()
                degree = 1
            if common_parameter(xyz,None,ring,prepared,degree):
                return "shared roots", ("coedge",index)
        for index,(support,a,b,radius) in enumerate(geometry.circles(CORE)):
            if support[min(support)] != 1:
                continue
            for branch,c in enumerate(geometry.circle_centers(a,b,radius)):
                circle = c,dot(c,c)-radius
                if common_parameter(geometry.circle_projection(a,c),circle,ring,prepared,2):
                    return "shared roots", ("circle",index,branch)
    return "excluded",None


def audit(start=0, limit=None):
    field = fq_default_ctx(PRIME,4,"v",fq_type="FQ_NMOD")
    entries = []
    counts = Counter()
    started = monotonic()
    batch = old_centres()[start:] if limit is None else old_centres()[start:start+limit]
    for i,(r,z) in enumerate(batch,start+1):
        status, detail = check_centre(field,r,z)
        counts[status] += 1
        entries.append({"r":r, "Z":z, "status":status, "seed":detail})
        if i%25 == 0:
            print(i,round(monotonic()-started,1),dict(counts),flush=True)
    print("Counts:",dict(counts),flush=True)
    print("Exceptions:",[a for a in entries if a["status"] != "excluded"],flush=True)
    return entries


if __name__ == "__main__":
    assert __debug__
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--start", type=int, default=0)
    parser.add_argument("--limit", type=int)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    entries = audit(args.start, args.limit)
    if args.output:
        args.output.write_text(json.dumps(entries, ensure_ascii=False, separators=(",",":"))+"\n")
