"""Build the small-rank Pasch candidate divisors on the modular old curve.

The polynomial windows are stored by generator, without expanding the
curve-wide norms. The sample selects the window indices and the Bezout weights.
Run with assertions, SymPy and python-flint.
"""

import argparse
from collections import Counter
from itertools import combinations, product
from math import gcd
import json
from pathlib import Path
from unittest.mock import patch

from flint import fq_default_ctx, fq_default_poly_ctx, nmod_mpoly_ctx

from Erdos827IsoscelesPaschComponent import windows
import Erdos827PaschFamilyProjection as geometry
from Erdos827PaschFamilyProjection import dot, sub
from Erdos827PaschGapPolynomial import centre_polynomial
from Erdos827PaschSliceCandidates import BLOCKS, CORE, PRIME, recover


def quotient_value(terms, modulus, ring):
    value = ring.one()
    for factor, _ in terms:
        value = (value*factor) % modulus
        if not value:
            break
    return value


def bezout_rows(modulus, rows, order, ring):
    """Select a small exact identity 1=sum(weight*window) in the quotient."""
    g = modulus.monic()
    weights = {}
    for index in order:
        value = quotient_value(rows[index], modulus, ring)
        if not value:
            continue
        divisor, a, b = g.xgcd(value)
        if divisor.degree() == g.degree():
            continue
        weights = {k: w*a % modulus for k, w in weights.items()}
        weights[index] = b % modulus
        g = divisor
        if g.degree() == 0:
            break
    assert g == 1 and weights
    assert sum(weights[j]*quotient_value(rows[j], modulus, ring)
               for j in weights) % modulus == 1
    return weights


def encode(poly):
    return [list(map(int, entry.to_list())) for entry in poly.coeffs()]


def blocked_factors(start, support, endpoints, old_apex, circle):
    quartet, signs = start
    if not all(signs.get(label) == support[label] for label in endpoints):
        return ()
    if circle is None:
        if old_apex in quartet:
            return ()
        return tuple(
            12+3*l+m
            for l, tri in enumerate(combinations(quartet, 3))
            for m, apex in enumerate(tri)
            if set(tri)-{apex} == set(endpoints)
        )
    old_remaining = set(CORE)-set(endpoints)
    new_remaining = set(quartet)-set(endpoints)
    if len(old_remaining & new_remaining) != 1:
        return ()
    return tuple(2*l+m for l, pair in enumerate(combinations(quartet, 2))
                 for m, label in enumerate(pair)
                 if pair == endpoints and label == old_apex)


def check_seed(xyz, data, circle, ring, support, endpoints, old_apex):
    rows = list(windows(xyz, data, circle, map_degree=2))
    labels = [(qu, dict(zip(qu, signs))) for qu in geometry.QUARTETS
              for signs in product((1, -1), repeat=4)]
    assert len(rows) == len(labels) == 240
    full = [i for i, row in enumerate(rows) if all(p.degree() == d for p, d in row)]
    ruled_out = {i: blocked_factors(labels[i], support, endpoints, old_apex, circle)
                 for i in full}
    first = max(full, key=lambda index: len(ruled_out[index]))
    order = tuple(i for i in range(len(rows)) if i != first)
    factors = []
    for index, (polynomial, degree) in enumerate(rows[first]):
        assert 0 < degree <= 12
        if index in ruled_out[first]:
            factors.append({"degree": degree, "windows": [], "weights": []})
            continue
        weights = bezout_rows(polynomial, rows, order, ring)
        second_order = tuple(j for j in reversed(order) if j not in weights)
        second = bezout_rows(polynomial, rows, second_order, ring)
        assert weights.keys().isdisjoint(second)
        factors.append({
            "degree": degree, "windows": list(weights),
            "weights": [encode(w) for w in weights.values()],
            "second_windows": list(second),
            "second_weights": [encode(w) for w in second.values()],
        })
    assert len(factors) == 27
    return {"start": first, "factors": factors}


def seed_stream(field, third, z):
    ring = fq_default_poly_ctx(field)
    rho = field(2), field(3), field(third)
    means = recover(rho, z)
    squares = [None]*6
    for (a, b), r, w in zip(BLOCKS, rho, means):
        squares[a], squares[b] = w/r, w*r
    roots = tuple(q.sqrt() for q in squares)

    def point(label, sign):
        u = sign*roots[label]
        return u, 1/u

    def radius(labels):
        a, b, c = (squares[j] for j in labels)
        return (1+a*b)*(1+a*c)*(1+b*c)/(4*a*b*c)

    with patch.multiple(geometry, FIELD=field, RING=ring, T=ring.gen(),
                        point=point, radius_squared=radius):
        lengths = [dot(sub(b, a), sub(b, a)) for _, a, b, _ in geometry.circles(CORE)]
        assert all(lengths)
        data = [(tuple(geometry.circles(q)), tuple(geometry.coedges(q)))
                for q in geometry.QUARTETS]
        point_labels = {str(point(j, e)): j for j in CORE for e in (1, -1)}
        for support, a, b, c, coeff in geometry.coedges(CORE):
            assert dot(sub(a, b), sub(a, b)) != dot(sub(a, c), sub(a, c))
            ends = tuple(sorted(point_labels[str(p)] for p in (b, c)))
            xyz = geometry.coedge_projection(a, b, c, coeff)
            yield ring, data, roots, xyz, None, support, ends, point_labels[str(a)]
        for ix, (support, a, b, r) in enumerate(geometry.circles(CORE)):
            ends = tuple(support)
            apex = ends[ix % 2]
            assert r == radius((apex, *(j for j in CORE if j not in ends)))
            for center in geometry.circle_centers(a, b, r):
                circle = center, dot(center, center)-r
                xyz = geometry.circle_projection(a, center)
                yield ring, data, roots, xyz, circle, support, ends, apex


def build():
    field = fq_default_ctx(PRIME, 4, "v", fq_type="FQ_NMOD")
    assert recover((field(2), field(3), field(17)), field(4016)) == tuple(
        field(x) for x in (6295, 8004, 7328))
    certificates = []
    kinds = Counter()
    for ring, data, roots, xyz, circle, support, ends, apex in seed_stream(field, 17, field(4016)):
        certificates.append(check_seed(xyz, data, circle, ring, support, ends, apex))
        kinds["coedge" if circle is None else "circle"] += 1
    assert kinds == {"coedge": 96, "circle": 96}
    factors = [factor for seed in certificates for factor in seed["factors"]]
    degrees = Counter(f["degree"] for f in factors)
    first_counts = Counter(len(f["windows"]) for f in factors)
    second_counts = Counter(len(f.get("second_windows", [])) for f in factors)
    assert first_counts[0] == second_counts[0] == 288
    assert len(factors) == 5184 and degrees == {4: 3456, 8: 1440, 12: 288}
    print(f"{len(certificates)} seed sheets; {len(factors)} starting factors.")
    print("Quotient dimensions:", sorted(degrees.items()))
    print("First window counts:", sorted(first_counts.items()))
    print("Second window counts:", sorted(second_counts.items()), flush=True)
    return {
        "prime": PRIME, "field_modulus": list(map(int, field.modulus().coeffs())),
        "sample_old_anchor_parameters": [list(map(int, root.to_list())) for root in roots],
        "factor_window_counts": dict(first_counts),
        "second_window_counts": dict(second_counts),
        "seed_sheets": certificates,
    }


def full_affine_gcd(rows, ring, g):
    for terms in rows:
        if not g:
            if all(f for f, _ in terms):
                g = ring.one()
                for f, _ in terms:
                    g *= f
        elif g.degree():
            g = g.gcd(quotient_value(terms, g, ring))
        else:
            break
    return g


def audit_seed(xyz, data, circle, ring, recipe, embedding):
    rows = list(windows(xyz, data, circle, 2))
    first = rows[recipe["start"]]
    lead_drop = any(f.degree() != d for f, d in first)
    assert not lead_drop or any(all(f.degree() == d for f, d in row) for row in rows)
    counts = Counter()
    counts["missing-direction checks"] += int(lead_drop)

    def decode(poly):
        return ring([sum(c*embedding**j for j,c in enumerate(coeff)) for coeff in poly])

    for (f, degree), rule in zip(first, recipe["factors"]):
        assert degree == rule["degree"]
        if not rule["windows"]:
            continue
        if not f:
            counts["zero starting factors"] += 1
            assert full_affine_gcd(rows, ring, f).degree() == 0
            continue
        if f.degree() == 0:
            continue

        def combination(indices, weights):
            return sum(decode(weight)*quotient_value(rows[j], f, ring)
                       for j, weight in zip(indices, weights)) % f

        g = f.gcd(combination(rule["windows"], rule["weights"]))
        if g.degree() == 0:
            continue
        counts["first determinant zeros"] += 1
        other = f.gcd(combination(rule["second_windows"], rule["second_weights"]))
        if other.degree() == 0:
            continue
        counts["both determinant zeros"] += 1
        common = g.gcd(other)
        if common.degree() == 0:
            continue
        counts["common parameter candidates"] += 1
        assert full_affine_gcd(rows, ring, common).degree() == 0
    return counts


def audit_fibre(certificate):
    old_ring = nmod_mpoly_ctx.get(("r", "z"), PRIME)
    r, z = old_ring.gens()
    old = centre_polynomial((old_ring.constant(2), old_ring.constant(3), r), z)
    pieces = old.subs({"r": 17}).factor()[1]
    total = Counter()
    points = 0
    for f, m in pieces:
        assert m == 1
        degree = f.degrees()[1]
        field = fq_default_ctx(PRIME, 4*degree, "v", fq_type="FQ_NMOD")
        ring = fq_default_poly_ctx(field)
        basis = ring(certificate["field_modulus"]).roots()[0][0]
        coefficients = f.to_dict()
        roots = ring([coefficients.get((0,j), 0) for j in range(degree+1)]).roots()
        assert len(roots) == degree
        # Frobenius^4 fixes the Bezout coefficient field; choose one root per orbit.
        remaining = [root for root, _ in roots]
        count = 0
        while remaining:
            root = remaining[0]
            orbit = [root**(PRIME**(4*j)) for j in range(degree//gcd(4,degree))]
            remaining = [value for value in remaining if value not in orbit]
            result = Counter()
            for seed, recipe in zip(seed_stream(field, 17, root), certificate["seed_sheets"], strict=True):
                _, data, _, xyz, circle, _, _, _ = seed
                result.update(audit_seed(xyz, data, circle, ring, recipe, basis))
            count += 1
            total.update(result)
        assert count == gcd(4,degree)
        points += count
        print(f"{f}: checked {count} orbits over the coefficient field.", flush=True)
    assert points == 8
    print("Fibre totals by chosen representatives:", dict(total), flush=True)


def main():
    assert __debug__
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--audit-fibre", action="store_true")
    args = parser.parse_args()
    certificates = build()
    if args.audit_fibre:
        audit_fibre(certificates)
    if args.output:
        args.output.write_text(json.dumps(certificates, separators=(",", ":"))+"\n")


if __name__ == "__main__":
    main()
