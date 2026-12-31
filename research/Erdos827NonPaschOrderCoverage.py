"""Exhaust the sorted non-Pasch witness templates in the old linear relaxation.

The solver uses rational linear real arithmetic. A surviving template is an
explicit old polynomial system, and need not have any real realization.
Run with z3-solver, python-flint and SymPy, with assertions enabled.
"""

from collections import Counter
from itertools import combinations, combinations_with_replacement, permutations, product

import z3

from Erdos827BinaryWindowCertificate import INDEX, LABELS, TRIANGLES, order_templates
from Erdos827EightMagnitudeOrderCheck import order_check
from Erdos827PairedPaschCheck import pasch_systems, radius_score
from Erdos827SevenMagnitudeCheck import linear_problem
from Erdos827TernaryRadiusClasses import systems


FOURS = tuple(combinations(LABELS, 4))
ACTIONS = tuple(tuple(INDEX[tuple(sorted(p[i] for i in t))] for t in TRIANGLES)
                for p in permutations(LABELS))
EDGES = tuple((i, j) for i, j in combinations(range(len(TRIANGLES)), 2)
              if len(set(TRIANGLES[i]+TRIANGLES[j])) == 5)
OMITTED = {e: next(iter(set(LABELS)-set(TRIANGLES[e[0]]+TRIANGLES[e[1]]))) for e in EDGES}


def encode(edges):
    return tuple(sorted(tuple(sorted(pair)) for pair in edges))


def orbit_key(edges):
    return min(encode((p[i], p[j]) for i, j in edges) for p in ACTIONS)


def equality_edges(classes):
    return encode((INDEX[a], INDEX[b]) for cls in classes for a, b in combinations(cls, 2))


def closed_classes(edges):
    groups = []
    for i, j in edges:
        joined = {i, j}
        old_groups = []
        for group in groups:
            if group & joined:
                joined.update(group)
            else:
                old_groups.append(group)
        groups = [*old_groups, joined]
    return groups


def complementary_covers(edges):
    triples = [tuple(sorted(cls)) for cls in closed_classes(edges) if len(cls) == 3]
    for first, second in combinations(triples, 2):
        small = (*combinations(first, 2), *combinations(second, 2))
        if len({OMITTED[e] for e in small}) == 6:
            yield orbit_key(small)


def invert_mask(mask):
    reflected = [FOURS.index(tuple(5-i for i in reversed(quad))) for quad in FOURS]
    return sum((1-(mask >> j & 1)) << i for i, j in enumerate(reflected))


def profiles(mask):
    solver = linear_problem(mask, count=6)
    scores = tuple(radius_score(t) for t in TRIANGLES)
    tests = tuple(scores[i] == scores[j] for i, j in EDGES)
    logs = z3.Reals("s0 s1 s2 s3 s4 s5")
    for quad in combinations_with_replacement(LABELS, 4):
        if max(Counter(quad).values()) <= 2:
            solver.add(sum(logs[i] for i in quad) != 0)
    for cls in pasch_systems():
        solver.add(z3.Not(z3.And(*(scores[INDEX[cls[0]]] == scores[INDEX[t]]
                                   for t in cls[1:]))))
    while (answer := solver.check()) == z3.sat:
        model = solver.model()
        assignment = [z3.is_true(model.eval(t, model_completion=True)) for t in tests]
        yield tuple(edge for flag, edge in zip(assignment, EDGES) if flag)
        solver.add(z3.Or(*(z3.Not(t) if flag else t for flag, t in zip(assignment, tests))))
    assert answer == z3.unsat, solver.reason_unknown()


def cover(profile, binary, ternary):
    by_omitted = [[e for e in profile if OMITTED[e] == i] for i in LABELS]
    assert all(by_omitted)
    classes = closed_classes(profile)
    assert max(map(len, classes)) <= 3
    triples = [tuple(sorted(group)) for group in classes if len(group) == 3]
    if not triples:
        for edges in product(*by_omitted):
            assert len(set(sum(edges, ()))) == 12
            binary.add(encode(edges))
        return
    for triple in triples:
        forced = tuple(combinations(triple, 2))
        uncovered = set(LABELS) - {OMITTED[edge] for edge in forced}
        for others in product(*(by_omitted[i] for i in sorted(uncovered))):
            groups = closed_classes((*forced, *others))
            ternary.add(encode(pair for g in groups for pair in combinations(sorted(g), 2)))


def triangle_labels(edges):
    return " ".join("".join(map(str, TRIANGLES[i])) + "=" + "".join(map(str, TRIANGLES[j]))
                    for i, j in edges)


def main():
    assert __debug__
    _, masks = order_check(6)
    representatives = [mask for mask in masks if mask <= invert_mask(mask)]
    assert all(invert_mask(mask) in masks for mask in masks)
    assert len(masks) == 12 and len(representatives) == 6
    binary, ternary = set(), set()
    for mask in representatives:
        count = 0
        for profile in profiles(mask):
            count += 1
            cover(profile, binary, ternary)
        print(f"mask {mask}: {count} complete equality profiles", flush=True)
    binary = {orbit_key(t) for t in binary}
    ternary = {orbit_key(t) for t in ternary}
    old_ternary = {orbit_key(equality_edges(s)): Counter(map(len, s)) for s in systems()}
    binary.intersection_update(order_templates())
    assert len(binary) == 369
    histogram = Counter(tuple(sorted(old_ternary[t].items())) for t in ternary if t in old_ternary)
    assert histogram == {((2, 3), (3, 1)): 124, ((2, 1), (3, 2)): 17}
    redundant = ternary - old_ternary.keys()
    marked = [set(complementary_covers(t)) for t in redundant]
    assert len(redundant) == 20 and all(marked)
    minimal_complementary = set().union(*marked)
    assert len(minimal_complementary) == 2
    ternary.difference_update(redundant)
    ternary.update(minimal_complementary)
    assert len(ternary) == 143
    print(f"Binary orbits: {len(binary)}")
    print(f"Ternary covers: {len(ternary)} = 124 + 17 + 2 complementary cases")
    for name, catalog in (("binary", binary), ("ternary", ternary)):
        for row, t in enumerate(sorted(catalog), 1):
            print(f"{name} {row}: {triangle_labels(t)}")


if __name__ == "__main__":
    main()
