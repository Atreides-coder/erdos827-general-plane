"""Classify one-point general-position extensions of the four-pair IVT core 0,1,2,4.

Run with python-flint 0.9.0, Python assertions enabled. The integer and rational
polynomial calculations give the candidate parameters. Arb intervals certify
all real projective boxes and the isolation of the candidate points.
"""

import argparse
from collections import Counter
from fractions import Fraction
from itertools import combinations, combinations_with_replacement, product

from flint import arb, fmpq, fmpq_mpoly_ctx

from Erdos827TwelvePlaneSaturation import Certificate, cell, charts, six_squared_magnitudes


CORE = (0, 1, 2, 4)


def radius_factors(perturbed=False):
    """Factor restricted score differences with the relevant old magnitudes symbolic."""
    if perturbed:
        ring = fmpq_mpoly_ctx.get(("a", "b", "c", "d", "y"))
        a, b, c, d, y = ring.gens()
        old = [a, b, c, d]
    else:
        ring = fmpq_mpoly_ctx.get(("b", "y"))
        b, y = ring.gens()
        old = [ring.constant(fmpq(1, 16)), b, ring.constant(fmpq(1, 2)), ring.constant(4)]
    parameters = [*old, y]
    triples = list(combinations(range(4), 3)) + [(*p, 4) for p in combinations(range(4), 2)]
    fractions = []
    for triple in triples:
        a, d, c = (parameters[i] for i in triple)
        fractions.append(((1+a*d)*(1+a*c)*(1+d*c), a*d*c))
    factors, links = {}, {}
    constants = {}
    for i, j in combinations(range(10), 2):
        n, d = fractions[i]
        m, e = fractions[j]
        numerator = n*e-m*d
        assert numerator
        for factor, _ in numerator.factor()[1]:
            if factor.degrees()[-1] > 0 and factor != y:
                key = str(factor)
                factors[key] = factor
                links.setdefault(key, set()).add((i, j))
            elif factor != y:
                constants[str(factor)] = factor
    return old, y, factors, links, constants.values()


def candidate_roots(magnitudes, perturbed=False):
    old, y, factors, links, constants = radius_factors(perturbed)
    intervals = [magnitudes[i] for i in CORE] if perturbed else [magnitudes[1]]

    def coefficients(factor):
        result = [arb(0) for _ in range(3)]
        for exponents, coefficient in factor.to_dict().items():
            term = arb(coefficient)
            for value, power in zip(intervals, exponents[:-1]):
                term *= value**power
            result[exponents[-1]] += term
        return result

    for h in constants:
        assert not coefficients(h)[0].contains(0)
    roots = []
    statuses = Counter()
    for key, factor in factors.items():
        c, slope, a = coefficients(factor)
        if factor.degrees()[-1] == 1:
            assert not slope.contains(0)
            values = [-c/slope]
        else:
            assert factor.degrees()[-1] == 2 and not a.contains(0)
            delta = slope*slope-4*a*c
            assert not delta.contains(0)
            if delta < 0:
                values = []
            elif slope.contains(0):
                values = [(-slope + s*delta.sqrt())/(2*a) for s in (1, -1)]
            else:
                signed_root = delta.sqrt() if slope > 0 else -delta.sqrt()
                large_numerator = -(slope + signed_root)/2
                values = [large_numerator/a, c/large_numerator]
        for value in values:
            assert not value.contains(0)
            if value < 0:
                continue
            assert all(not value.overlaps(previous) for previous, _ in roots)
            roots.append((value, links[key]))
            if perturbed:
                continue
            # Test the exact identity for each possible coincidence flagged by an interval.
            matches = [i for i in range(4) if value.overlaps(magnitudes[CORE[i]])]
            if matches:
                assert len(matches) == 1
                assert any(str(h) == key for h, _ in (y-old[matches[0]]).factor()[1])
                statuses["old"] += 1
                continue
            forbidden = False
            for i, j, k in combinations_with_replacement(range(4), 3):
                if i == k:
                    continue
                q = magnitudes[CORE[i]]*magnitudes[CORE[j]]*magnitudes[CORE[k]]
                if (value*q).contains(1):
                    assert any(str(h) == key for h, _ in (y*old[i]*old[j]*old[k]-1).factor()[1])
                    forbidden = True
            statuses["concyclic" if forbidden else "admissible"] += 1
    assert len(roots) == 29
    if not perturbed:
        assert statuses == {"old": 4, "concyclic": 4, "admissible": 21}
    return roots


def local_alternatives(proof, rows, chart, u, v, equalities):
    values = proof.actual_score_derivatives(chart, u, v)
    alternatives = []
    for j in rows:
        _, old, pairs = proof.windows[j]
        scores = [(n, arb(0), arb(0)) for n in old]+[values[k] for k in pairs]
        if any(s is None or s[0].contains(0) for s in scores):
            continue
        possible = [(a, b) for a, b in combinations(range(10), 2)
                    if scores[a][0].overlaps(scores[b][0])]
        if possible and set(possible) <= equalities:
            alternatives.append([(scores[a][1]-scores[b][1], scores[a][2]-scores[b][2])
                                 for a, b in possible])
    return alternatives


def transverse(first, second):
    return not (first[0]*second[1]-first[1]*second[0]).contains(0)


def isolate_candidates(proof, rows, roots):
    rectangles = [[] for _ in range(3)]
    for value, equalities in roots:
        for sign in (1, -1):
            t = sign*value.sqrt()
            if abs(t) > 1:
                chart, u0, v0 = 1, 1/value, 1/t
            else:
                assert abs(t) < 1
                chart, u0, v0 = 2, value, t
            for exp in range(7, 27):
                margin = arb(0, fmpq(1, 1 << exp))
                u, v = u0+margin, v0+margin
                assert not v.contains(0)
                alts = local_alternatives(proof, rows, chart, u, v, equalities)
                # For each possible equality in one window find another window
                # all of whose possible equalities have transverse gradients.
                if any(all(any(all(transverse(g, h) for h in other) for other in alts)
                           for g in first) for first in alts):
                    rectangles[chart].append((u, v))
                    break
            else:
                raise AssertionError(f"Could not isolate candidate {value} of sign {sign}")
    assert sum(map(len, rectangles)) == 58
    return rectangles


def reflection_possible(points, first, second):
    """The two ordered cotangents must sum to zero away from concyclicity."""
    side = set(first) & set(second)
    if len(side) != 2:
        return True
    i, j = side
    a, = set(first)-side
    b, = set(second)-side

    def cot(vertex):
        u, v = points[vertex]
        ex, ey = points[i][0]-u, points[i][1]-v
        fx, fy = points[j][0]-u, points[j][1]-v
        return ex*fx+ey*fy, ex*fy-ey*fx

    ca, da = cot(a)
    cb, db = cot(b)
    return (ca*db+da*cb).contains(0)


def gp_window(proof, rows, triples, chart, u, v, values, z_squared):
    x, y, z = charts(chart, u, v)
    if z.contains(0):
        return False
    points = [*proof.points, (x/z, y/z)]
    for row in rows:
        _, old, pairs = proof.windows[row]
        moving = [values[k] for k in pairs]
        if any(t is None or t.contains(0) for t in moving):
            continue
        actual = old+[t*z_squared for t in moving]
        for a, b in combinations(range(10), 2):
            overlap = (moving[a-4].overlaps(moving[b-4]) if a >= 4
                       else actual[a].overlaps(actual[b]))
            if overlap and reflection_possible(points, triples[row][a], triples[row][b]):
                break
        else:
            return True
    return False


def verify(radius=None):
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    squared = six_squared_magnitudes()
    if radius is not None:
        assert radius > 0
        padding = arb(0, fmpq(radius.numerator, radius.denominator))
        for i in CORE:
            squared[i] += padding
    proof = Certificate(squared)
    rows = [j for j,(inds,_,_) in enumerate(proof.windows) if {i//2 for i in inds} == set(CORE)]
    assert len(rows) == 16
    triples = {j: list(combinations(proof.windows[j][0], 3)) +
               [(*proof.pairs[k][:2], 12) for k in proof.windows[j][2]] for j in rows}
    local = isolate_candidates(proof, rows, candidate_roots(squared, radius is not None))
    print("Isolated the 58 signed on-curve candidates.", flush=True)
    count = Counter()

    def cover(chart, i, j, depth):
        count["nodes"] += 1
        count["depth"] = max(count["depth"], depth)
        u, v = cell(i, depth), cell(j, depth)
        if any(a.contains(u) and b.contains(v) for a, b in local[chart]):
            count["local"] += 1
            return
        values, z = proof.moving_scores(chart, u, v)
        if next(proof.separated_windows(values, z, rows), None) is not None:
            count["regular"] += 1
            return
        if depth >= 11 and gp_window(proof, rows, triples, chart, u, v, values, z):
            count["general_position"] += 1
            return
        assert depth < 45, f"Unresolved box {(chart, i, j, depth)}"
        for di, dj in product((0,1), repeat=2):
            cover(chart, 2*i+di, 2*j+dj, depth+1)

    for chart in range(3):
        cover(chart, 0, 0, 0)
        print(f'Chart {chart} closed; {count["nodes"]} cumulative nodes.', flush=True)
    leaves = sum(count[k] for k in ("local", "regular", "general_position"))
    assert 4*leaves == 3*count["nodes"]+3
    print(f'{count["nodes"]} nodes, {leaves} leaves, depth {count["depth"]}.')
    print("Every admissible extension lies on the original rectangular hyperbola.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--radius", type=Fraction,
                        help="enlarge each of the four core magnitudes by this amount")
    verify(parser.parse_args().radius)
