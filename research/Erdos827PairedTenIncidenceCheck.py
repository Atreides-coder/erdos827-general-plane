"""Check ten-witness configurations by indexing the ordinary circles by incidence."""

import argparse
from collections import Counter
from functools import lru_cache
from itertools import combinations, combinations_with_replacement, product

from Erdos827EightMagnitudeOrderCheck import order_check
from Erdos827PairedNineWitnessCheck import FIRST_PASCH, FOURS, MATCHINGS, PAIRS, SECOND_PASCH
from Erdos827PairedNineWitnessCheck import TRIPLES, four_sets_for_circle, missing_pairs, opposite_signs
from Erdos827PairedPaschCheck import radius_score
from Erdos827PairedTenPaschCheck import high_profiles, low_radius_options
from Erdos827PairedTenWitnessCheck import exact_radius_class, old_problem, satisfiable, signed_problem
from Erdos827SevenMagnitudeCheck import check_cvc5


FOUR_LABELS = tuple(map(frozenset, FOURS))
TRIPLE_WINDOWS = {tri: frozenset(i for i, four in enumerate(FOUR_LABELS) if set(tri) <= four)
                  for tri in TRIPLES}
OPPOSITE = [tuple((base, opposite) for base in combinations(four, 2)
                  if base < (opposite := tuple(sorted(labels - set(base)))))
            for four, labels in zip(FOURS, FOUR_LABELS)]
COMPLETE_MATCHINGS = tuple(matching for matching in MATCHINGS if len(matching) == 3)


def ordinary_groups(allowed_classes, compatible, number, deficit_limit):
    circle_windows = {}
    for cls in allowed_classes:
        for base in PAIRS:
            windows = four_sets_for_circle(base, cls)
            if windows and not any(set(base) <= set(tri) for tri in cls):
                circle_windows[base, cls] = frozenset(FOURS.index(four) for four in windows)
    options = sorted(circle_windows, key=lambda key: -len(circle_windows[key]))

    def groups(prefix, first, remaining, budget):
        if not remaining:
            yield prefix
            return
        active = {cls for _, cls in prefix}
        for index in range(first, len(options)):
            key = options[index]
            cost = 3 - len(circle_windows[key])
            if remaining * cost > budget:
                break
            if prefix.count(key) == 2 or any(cls != key[1] and frozenset((cls, key[1])) not in
                                              compatible for cls in active):
                continue
            yield from groups((*prefix, key), index, remaining - 1, budget - cost)

    return circle_windows, list(groups((), 0, number, deficit_limit))


def index_groups(groups, windows):
    """Bitset j in each position records whether group j supplies one or two witnesses."""
    indexes = [[bytearray((len(groups) + 7) // 8) for _ in range(2)] for _ in FOURS]
    for index, group in enumerate(groups):
        counts = Counter(i for key in group for i in windows[key])
        for i, count in counts.items():
            for n in range(min(2, count)):
                indexes[i][n][index // 8] |= 1 << (index % 8)
    return [tuple(int.from_bytes(bits, "little") for bits in pair) for pair in indexes]


def residual_matches(left, right, can_double_left, can_double_right):
    """Maximum matches from the unprescribed entries of two opposite edges."""
    best = min(left, right)
    if can_double_left and left >= 2 and right:
        best = max(best, min(left, right + 1))
    if can_double_right and right >= 2 and left:
        best = max(best, min(left + 1, right))
    if can_double_left and can_double_right and min(left, right) >= 3:
        best = max(best, 1 + min(left, right))
    return best


@lru_cache(maxsize=256)
def opposite_capacity_tables(circles):
    """Bounds for each pair of diagonal-collision permissions on opposite edges."""
    counts = Counter(circles)
    masks = {cls: frozenset().union(*map(frozenset, cls)) for _, cls in circles}
    tables = []
    for opposite in OPPOSITE:
        window = []
        for a, b in opposite:
            both = [cls for cls, labels in masks.items() if labels.intersection(a) and labels.intersection(b)]
            a_counts = [counts[a, cls] for cls in both]
            b_counts = [counts[b, cls] for cls in both]
            known = sum(left * right for left, right in zip(a_counts, b_counts))
            a_left, b_left = 4 - sum(a_counts), 4 - sum(b_counts)
            a_cap, b_cap = (
                4 - sum(n for (base, cls), n in counts.items()
                        if base == left and not counts[right, cls] and masks[cls].intersection(right))
                for left, right in ((a, b), (b, a))
            )
            window.append((a, b, tuple(
                min(known + residual_matches(a_left, b_left, ad and 2 not in a_counts,
                                             bd and 2 not in b_counts),
                    a_cap + bd, b_cap + ad)
                for ad, bd in product(range(2), repeat=2))))
        tables.append(tuple(window))
    return tuple(tables)


@lru_cache(maxsize=4096)
def opposite_capacities(matching, circles):
    permitted = frozenset(matching)
    return tuple(sum(bounds[2 * (a in permitted) + (b in permitted)] for a, b, bounds in window)
                 for window in opposite_capacity_tables(circles))


def matching_can_cover(matching, sources, circles):
    capacities = opposite_capacities(tuple(matching), tuple(circles))
    for i, four in enumerate(FOUR_LABELS):
        available = [support for support, windows in sources if i in windows]
        circle_count = sum(i in windows for _, windows in sources[:len(circles)])
        triple_count = len(available) - circle_count
        if len(available) == 2:
            for label in four:
                if any(label not in pair and set(pair) <= four for pair in matching):
                    continue
                first, second = (label in support for support in available)
                if (triple_count == 2 and first != second) or (triple_count == 1 and first and not second):
                    return False
        if 2 * triple_count + 4 * circle_count + capacities[i] < 16:
            return False
    return True


def check_profile(pasch, high, number_triples, groups, windows, indexes, old, conditions, use_cvc5):
    highs = tuple((base, pasch) for base, n in zip(missing_pairs(pasch), high) for _ in range(n))
    hsources = tuple((base, windows[base, cls]) for base, cls in highs)
    high_counts = [sum(i in served for _, served in hsources) for i in range(len(FOURS))]
    all_groups = (1 << len(groups)) - 1
    feasible_classes = {}
    stats = Counter()
    for triples in combinations_with_replacement(TRIPLES, number_triples):
        tsources = tuple((tri, TRIPLE_WINDOWS[tri]) for tri in triples)
        counts = high_counts.copy()
        for _, served in tsources:
            for i in served:
                counts[i] += 1
        deficits = [(i, 2 - count) for i, count in enumerate(counts) if count < 2]
        if sum(n for _, n in deficits) > 3 * (10 - sum(high) - number_triples):
            continue
        candidates = all_groups
        for i, n in deficits:
            candidates &= indexes[i][n-1]
            if not candidates:
                break
        while candidates:
            bit = candidates & -candidates
            candidates ^= bit
            ordinary = groups[bit.bit_length()-1]
            circles = (*highs, *ordinary)
            sources = (*hsources, *((base, windows[base, cls]) for base, cls in ordinary), *tsources)
            if opposite_signs(sources, range(len(FOURS))) is None:
                stats["odd"] += 1
                continue
            multiplicities = Counter(circles)
            doubled = {base for (base, _), n in multiplicities.items() if n == 2}
            for matching in COMPLETE_MATCHINGS:
                if not doubled <= set(matching) or not matching_can_cover(matching, sources, circles):
                    continue
                classes = frozenset(cls for _, cls in ordinary)
                if classes not in feasible_classes:
                    feasible_classes[classes] = satisfiable(old, *(conditions[cls] for cls in classes))
                if not feasible_classes[classes]:
                    continue
                signed = signed_problem(matching, triples, circles)
                if satisfiable(signed):
                    raise ArithmeticError(f"Signed survivor: {matching}, {triples}, {circles}")
                if use_cvc5 and check_cvc5(signed, "QF_UF") != "unsat":
                    raise ArithmeticError("Could not independently exclude the signed configuration")
                stats["signed"] += 1
    return stats


def check_order(pasch, mask, high_count, circle_total, use_cvc5):
    scores = {tri: radius_score(tri) for tri in TRIPLES}
    old = old_problem(mask)
    old.add(exact_radius_class(scores, pasch))
    classes = low_radius_options(pasch, old, scores, high_count)
    conditions = {cls: exact_radius_class(scores, cls) for cls in classes}
    compatible = {frozenset((a, b)) for a, b in combinations(classes, 2)
                  if not set(a) & set(b) and satisfiable(old, conditions[a], conditions[b])}
    ordinary_count = circle_total - high_count
    # With two ordinary circles the extremal deficits were already excluded analytically.
    limit = high_count - (ordinary_count == 2)
    windows, groups = ordinary_groups(classes, compatible, ordinary_count, limit)
    windows.update({(base, pasch): frozenset(FOURS.index(four)
                                            for four in four_sets_for_circle(base, pasch))
                    for base in missing_pairs(pasch)})
    indexes = index_groups(groups, windows)
    profiles = sorted({high for matching in COMPLETE_MATCHINGS
                       for high in high_profiles(pasch, matching, high_count)})
    print(f"Order {mask}, {len(groups)} ordinary circle groups.", flush=True)
    for high in profiles:
        stats = check_profile(pasch, high, 10-circle_total, groups, windows, indexes, old,
                              conditions, use_cvc5)
        print(f"  {high}: {stats['odd']} odd cycles, {stats['signed']} signed cases excluded.",
              flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pasch-circles", type=int, choices=(3, 4), required=True)
    parser.add_argument("--circle-total", type=int, choices=(5, 6, 7), required=True)
    parser.add_argument("--order", type=int, choices=(32736, 32752, 32760), action="append")
    parser.add_argument("--cvc5", action="store_true")
    args = parser.parse_args()
    if args.circle_total < args.pasch_circles + 2:
        parser.error("at least two ordinary circles are required")
    for pasch in (FIRST_PASCH, SECOND_PASCH):
        for mask in order_check(6, [frozenset(pasch)])[1]:
            if not args.order or mask in args.order:
                check_order(pasch, mask, args.pasch_circles, args.circle_total, args.cvc5)


if __name__ == "__main__":
    main()
