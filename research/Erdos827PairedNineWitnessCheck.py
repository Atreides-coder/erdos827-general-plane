"""Exclude nine supporting curves for a supplement to six paired magnitudes."""

import argparse
from itertools import combinations, product

import z3

from Erdos827EightMagnitudeOrderCheck import order_check
from Erdos827PairedPaschCheck import radius_score
from Erdos827SevenMagnitudeCheck import check_cvc5, linear_problem


PAIRS = tuple(combinations(range(6), 2))
TRIPLES = tuple(combinations(range(6), 3))
FOURS = tuple(combinations(range(6), 4))
FIRST_PASCH = ((0, 1, 2), (0, 4, 5), (1, 3, 5), (2, 3, 4))
SECOND_PASCH = ((0, 1, 4), (0, 2, 5), (1, 3, 5), (2, 3, 4))
SECOND_RADIUS = ((0, 2, 3), (1, 2, 5), (1, 3, 4))
SECOND_BASES = ((0, 1), (2, 4), (3, 5))
TRIPLE_SUPPORTS = ((0, 1, 4), (0, 3, 5), (2, 4, 5))
MATCHINGS = tuple(matching for size in range(4) for matching in combinations(PAIRS, size)
                  if len(set(sum(matching, ()))) == 2 * size)


def missing_pairs(system):
    return tuple(pair for pair in PAIRS if not any(set(pair) <= set(tri) for tri in system))


def four_sets_for_circle(pair, radius_class):
    return frozenset(tuple(sorted(set(pair) | set(tri))) for tri in radius_class
                     if len(set(pair) & set(tri)) == 1)


def high_profiles(pasch, diagonals):
    yield (1, 1, 1)
    for index, pair in enumerate(missing_pairs(pasch)):
        if pair in diagonals:
            for others in ((0, 1), (1, 0), (1, 1)):
                profile = list(others)
                profile.insert(index, 2)
                yield tuple(profile)


def unsigned_problem(pasch, mask, diagonals, high):
    problem = linear_problem(mask, count=6)
    scores = {tri: radius_score(tri) for tri in TRIPLES}
    problem.add(*(scores[pasch[0]] == scores[tri] for tri in pasch[1:]))
    triples = {tri: z3.Real(f"triple_support_{i}") for i, tri in enumerate(TRIPLES)}
    for count in triples.values():
        problem.add(z3.Or(*(count == i for i in range(sum(high)))))

    variable_circles = {}
    circles = [(pair, four_sets_for_circle(pair, pasch), z3.RealVal(count))
               for pair, count in zip(missing_pairs(pasch), high) if count]
    sizes = (3,) if sum(high) == 3 else (2, 3)
    for pair in PAIRS:
        base = set(pair)
        eligible = [tri for tri in TRIPLES if len(base & set(tri)) == 1 and tri not in pasch]
        for size in sizes:
            for radius_class in combinations(eligible, size):
                if any(len(set(a) & set(b)) > 1 or (size == 3 and not (set(a) & set(b)))
                       for a, b in combinations(radius_class, 2)):
                    continue
                count = z3.Real(f"circle_{len(variable_circles)}")
                variable_circles[pair, radius_class] = count
                circles.append((pair, four_sets_for_circle(pair, radius_class), count))
                limit = 2 if pair in diagonals else 1
                problem.add(z3.Or(*(count == i for i in range(limit + 1))))
                radius = scores[radius_class[0]]
                problem.add(z3.Implies(count > 0, z3.And(
                    *(radius == scores[tri] for tri in radius_class[1:]),
                    *(radius != scores[tri] for tri in TRIPLES if base <= set(tri)
                      or (tri in eligible and tri not in radius_class)))))

    problem.add(z3.Sum(list(triples.values()) + list(variable_circles.values())) == 9 - sum(high))
    two_use = [n for (_, radius_class), n in variable_circles.items() if len(radius_class) == 2]
    problem.add(z3.Sum(two_use) <= sum(high) - 3)

    for pair in PAIRS:
        problem.add(z3.Sum([n for base, _, n in circles if base == pair]) <= 4)

    for four in FOURS:
        triple_counts = {tri: n for tri, n in triples.items() if set(tri) <= set(four)}
        circle_counts = [(base, n) for base, windows, n in circles if four in windows]
        triple_total = z3.Sum(list(triple_counts.values()))
        total = triple_total + z3.Sum([n for _, n in circle_counts])
        problem.add(total >= 2, total <= sum(high) - 1)
        for i in four:
            if any(set(pair) <= set(four) - {i} for pair in diagonals):
                continue
            fixed_on_i = z3.Sum([n for tri, n in triple_counts.items() if i in tri])
            circle_fixed_on_i = z3.Sum([n for base, n in circle_counts if i in base])
            problem.add(z3.Implies(z3.And(total == 2, triple_total == 2), fixed_on_i != 1))
            problem.add(z3.Implies(z3.And(total == 2, triple_total == 1, circle_fixed_on_i == 1),
                                   fixed_on_i == 1))
    return problem, triples, variable_circles


def witness_sources(pasch, high, triples, circles):
    bases_and_classes = [(pair, pasch) for pair, count in zip(missing_pairs(pasch), high)
                         for _ in range(count)]
    bases_and_classes.extend((pair, radius_class) for (pair, radius_class), count in circles.items()
                             for _ in range(count))
    sources = [(pair, four_sets_for_circle(pair, radius_class))
               for pair, radius_class in bases_and_classes]
    sources.extend((tri, frozenset(four for four in FOURS if set(tri) <= set(four)))
                   for tri, count in triples.items() for _ in range(count))
    return sources


def opposite_sign_components(witnesses, fours=FOURS):
    """A witness's sign differs from its component root by its recorded parity."""
    tight = {four for four in fours if sum(four in windows for _, windows in witnesses) == 2}
    signs = [{} for _ in witnesses]
    roots = [{} for _ in witnesses]
    components = []
    for label in range(6):
        relevant = [i for i, (support, _) in enumerate(witnesses) if label in support]
        overlaps = {i: [j for j in relevant if j != i and witnesses[i][1] & witnesses[j][1] & tight]
                    for i in relevant}
        count = 0
        for root in relevant:
            if label in signs[root]:
                continue
            count += 1
            signs[root][label] = 0
            roots[root][label] = root
            pending = [root]
            while pending:
                i = pending.pop()
                for j in overlaps[i]:
                    opposite = 1 - signs[i][label]
                    if label in signs[j]:
                        if signs[j][label] != opposite:
                            return None
                    else:
                        signs[j][label] = opposite
                        roots[j][label] = root
                        pending.append(j)
        components.append(count)
    return signs, roots, components


def opposite_signs(witnesses, fours=FOURS):
    result = opposite_sign_components(witnesses, fours)
    return None if result is None else (result[0], result[2])


def signed_witnesses():
    witnesses = witness_sources(FIRST_PASCH, (1, 1, 1), dict.fromkeys(TRIPLE_SUPPORTS, 1),
                                {(p, SECOND_RADIUS): 1 for p in SECOND_BASES})
    result = opposite_signs(witnesses)
    if result is None or result[1] != [1] * 6:
        raise ArithmeticError("The residual sign graph should be connected for each label.")
    signs, _ = result
    return [(support, windows, sign) for (support, windows), sign in zip(witnesses, signs)]


def collision_cover(options, forced, forbidden, edge_count):
    def merge(classes, a, b):
        return tuple(a if c == b else c for c in classes)

    def visit(classes):
        blocked = {(min(classes[a], classes[b]), max(classes[a], classes[b]))
                   for a, b in forbidden}
        if any(a == b for a, b in blocked):
            return False
        remaining = []
        for row in options:
            comparisons = {(min(classes[a], classes[b]), max(classes[a], classes[b])) for a, b in row}
            if any(a == b for a, b in comparisons):
                continue
            available = comparisons - blocked
            if not available:
                return False
            remaining.append(available)
        if not remaining:
            return True
        return any(visit(merge(classes, a, b)) for a, b in min(remaining, key=len))

    classes = tuple(range(edge_count))
    for a, b in forced:
        classes = merge(classes, classes[a], classes[b])
    return visit(classes)


def check_signed_case():
    witnesses = signed_witnesses()
    edges = tuple(((a, sa), (b, sb)) for a, b in PAIRS for sa, sb in product(range(2), repeat=2))
    edge_index = {edge: i for i, edge in enumerate(edges)}

    def signed_edge(pair, sign):
        return edge_index[tuple((i, sign[i]) for i in pair)]

    circle_edges = [signed_edge(pair, sign) for pair, _, sign in witnesses[:6]]
    radius_classes = [circle_edges[:3], circle_edges[3:]]
    forced = [(part[0], i) for part in radius_classes for i in part[1:]]
    radius_forbidden = {(part[0], i) for part in radius_classes
                        for i in range(len(edges)) if i not in part}
    base_forbidden, adjacent = set(), set()
    for (i, old), (j, new) in combinations(enumerate(edges), 2):
        if tuple(t for t, _ in old) == tuple(t for t, _ in new):
            base_forbidden.add((i, j))
        elif set(old) & set(new):
            adjacent.add((i, j))

    choices = []
    for tri, _, sign in witnesses[6:]:
        indices = sorted(signed_edge(pair, sign) for pair in combinations(tri, 2))
        choices.append(tuple(combinations(indices, 2)))

    options = []
    for four in FOURS:
        disjoint = [(a, tuple(sorted(set(four) - set(a)))) for a in combinations(four, 2)
                    if a < tuple(sorted(set(four) - set(a)))]
        for bits in product(range(2), repeat=4):
            sign = dict(zip(four, bits))
            if any(four in windows and all(sign[i] == value for i, value in target.items())
                   for _, windows, target in witnesses):
                continue
            options.append([(signed_edge(a, sign), signed_edge(b, sign)) for a, b in disjoint])

    checked = 0
    for matching in MATCHINGS:
        for orientations in product(range(2), repeat=len(matching)):
            diagonal = {(signed_edge(pair, {pair[0]: 0, pair[1]: bit}),
                         signed_edge(pair, {pair[0]: 1, pair[1]: 1 - bit}))
                        for pair, bit in zip(matching, orientations)}
            forbidden = radius_forbidden | (base_forbidden - diagonal)
            for h in product(*choices):
                checked += 1
                if collision_cover(options, forced + list(diagonal) + list(h),
                                   forbidden | (adjacent - set(h)), len(edges)):
                    raise ArithmeticError("Unexpected signed radius assignment.")
    print(f"All {checked} signed radius cases excluded.")


def check_unsigned_case(pasch, mask, diagonals, high, cross_check):
    problem, triples, circles = unsigned_problem(pasch, mask, diagonals, high)
    variables = list(triples.values()) + list(circles.values())
    accepted = 0
    odd_cycles = 0
    while True:
        result = problem.check()
        if result == z3.unsat:
            if cross_check and check_cvc5(problem) != "unsat":
                raise ArithmeticError("The second solver did not verify this exhaustive enumeration.")
            return accepted, odd_cycles
        if result != z3.sat:
            raise ArithmeticError(f"Unexpected solver result: {result}.")
        model = problem.model()
        values = {v: model.eval(v, model_completion=True).numerator_as_long() for v in variables}
        selected_triples = {tri: values[v] for tri, v in triples.items() if values[v]}
        selected_circles = {key: values[v] for key, v in circles.items() if values[v]}
        problem.add(z3.Or(*(v != values[v] for v in variables)))
        witnesses = witness_sources(pasch, high, selected_triples, selected_circles)
        if opposite_signs(witnesses) is None:
            odd_cycles += 1
            continue
        if (pasch != FIRST_PASCH or mask != 32752 or high != (1, 1, 1)
                or selected_triples != dict.fromkeys(TRIPLE_SUPPORTS, 1)
                or selected_circles != {(p, SECOND_RADIUS): 1 for p in SECOND_BASES}):
            raise ArithmeticError(f"Unexpected support configuration: {mask, diagonals, high}.")
        accepted += 1


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cvc5", action="store_true", help="cross-check the unsigned stage with cvc5")
    args = parser.parse_args()

    cases = accepted = odd_cycles = 0
    for pasch, expected_masks in [(FIRST_PASCH, [32752, 32760]), (SECOND_PASCH, [32736])]:
        _, masks = order_check(6, [frozenset(pasch)])
        if masks != expected_masks:
            raise ArithmeticError("Unexpected ordered Pasch sign patterns.")
        for mask in masks:
            for diagonals in MATCHINGS:
                for high in high_profiles(pasch, diagonals):
                    ok, rejected = check_unsigned_case(pasch, mask, diagonals, high, args.cvc5)
                    cases += 1
                    accepted += ok
                    odd_cycles += rejected
            print(f"Finished order pattern {mask}.", flush=True)
    print(f"{cases} unsigned problems: {odd_cycles} sign-cycle contradictions, "
          f"{accepted} copies of the canonical configuration.")
    check_signed_case()


if __name__ == "__main__":
    main()
