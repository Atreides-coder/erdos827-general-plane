"""Check eleven standard witnesses with few circular witnesses."""

import argparse
from collections import Counter
from functools import lru_cache
from itertools import combinations, combinations_with_replacement, permutations, product

import z3

from Erdos827EightMagnitudeOrderCheck import order_check
from Erdos827PairedNineWitnessCheck import FIRST_PASCH, FOURS, MATCHINGS, PAIRS, SECOND_PASCH, TRIPLES
from Erdos827PairedNineWitnessCheck import four_sets_for_circle, missing_pairs, opposite_signs
from Erdos827PairedPaschCheck import radius_score
from Erdos827PairedTenIncidenceCheck import TRIPLE_WINDOWS, matching_can_cover, opposite_capacities
from Erdos827PairedTenOnlyPaschCheck import PASCH
from Erdos827PairedTenPaschCheck import high_profiles
from Erdos827PairedTenWitnessCheck import TRIPLE_CLASSES, exact_radius_class, old_problem
from Erdos827PairedTenWitnessCheck import reciprocal_mask, satisfiable, signed_problem
from Erdos827SevenMagnitudeCheck import check_cvc5


PERMUTATIONS = tuple(permutations(range(6)))
LOCAL_PERMUTATIONS = tuple(permutations(range(4)))
PRIMARY = ((0, 5), ((0, 1, 2), (0, 3, 4), (1, 3, 5)))
PRIMARY_PASCH = ((0, 1), PASCH)
RADIUS_CLASSES = (*((t,) for t in TRIPLES),
                  *(pair for pair in combinations(TRIPLES, 2) if len(set(pair[0]) & set(pair[1])) < 2),
                  *TRIPLE_CLASSES)
OMITTED = tuple(tuple(i for i in range(6) if i not in four) for four in FOURS)
EDGE_PARITIES = tuple((1 << a) | (1 << b) for a, b in OMITTED)
EDGE_TRIANGLES = tuple(tuple(index for index, tri in enumerate(TRIPLES) if i in TRIPLE_WINDOWS[tri])
                       for i in range(len(FOURS)))
TRIANGLE_EDGES = tuple(TRIPLE_WINDOWS[tri] for tri in TRIPLES)
SUPPORT_MASKS = {support: sum(1 << label for label in support) for support in (*PAIRS, *TRIPLES)}


@lru_cache(maxsize=32768)
def relabel(labels, permutation):
    return tuple(sorted(permutation[i] for i in labels))


@lru_cache(maxsize=65536)
def relabel_circle(circle, permutation):
    base, cls = circle
    return relabel(base, permutation), tuple(sorted(relabel(t, permutation) for t in cls))


@lru_cache(None)
def normalizations(circle, primary):
    return tuple(p for p in PERMUTATIONS if relabel_circle(circle, p) == primary)


@lru_cache(None)
def circle_signature(circle):
    base, cls = circle
    labels = frozenset().union(*map(frozenset, cls))
    touched = tuple(edge for edge in PAIRS if labels.intersection(edge))
    return base, tuple(sorted(four_sets_for_circle(base, cls))), touched


def incidence_signature(group):
    """Exactly the circle information used by the incidence and sign checks."""
    classes = {}
    for circle in group:
        classes.setdefault(circle[1], []).append(circle_signature(circle))
    return tuple(sorted(tuple(sorted(circles)) for circles in classes.values()))


def circle_groups(circles, circle_total, doubled):
    if not doubled:
        options = sorted(circles, key=lambda circle: -circles[circle])
        for index, circle in enumerate(options):
            if circles[circle] != 3:
                break
            for rest in combinations_with_replacement(options[index:], circle_total - 1):
                if sum(3 - circles[c] for c in rest) <= 3:
                    yield circle, *rest
        return
    for repeated, capacity in circles.items():
        if capacity < 2:
            continue
        for other in circles:
            if other != repeated:
                yield repeated, repeated, other


@lru_cache(maxsize=65536)
def triangle_decompositions(counts):
    """Decompose a multigraph on six vertices into triangles."""
    if not any(counts):
        return frozenset({()})
    active = [i for i, multiplicity in enumerate(counts) if multiplicity]
    choices = min(([tri for tri in EDGE_TRIANGLES[i] if all(counts[e] for e in TRIANGLE_EDGES[tri])]
                   for i in active), key=len)
    result = set()
    for tri in choices:
        remainder = tuple(count - (i in TRIANGLE_EDGES[tri]) for i, count in enumerate(counts))
        result.update(tuple(sorted((tri, *tail))) for tail in triangle_decompositions(remainder))
    return frozenset(result)


@lru_cache(maxsize=8192)
def common_edge_profiles(required, number):
    """Complete the required omitted-pair multigraph, then enumerate the triangles."""
    slack = 3 * number - sum(required)
    if slack < 0:
        return frozenset()
    parity = 0
    for count, mask in zip(required, EDGE_PARITIES):
        if count % 2:
            parity ^= mask
    results = set()
    for extra in parity_completions(slack).get(parity, ()):
        counts = list(required)
        for i in extra:
            counts[i] += 1
        results.update(triangle_decompositions(tuple(counts)))
    return frozenset(results)


@lru_cache(maxsize=8)
def parity_completions(slack):
    completions = {}
    for extra in combinations_with_replacement(range(len(FOURS)), slack):
        parity = 0
        for i in extra:
            parity ^= EDGE_PARITIES[i]
        completions.setdefault(parity, []).append(extra)
    return completions


@lru_cache(None)
def circle_windows(circle):
    return frozenset(FOURS.index(four) for four in four_sets_for_circle(*circle))


def required_coverage(group):
    counts = Counter(i for circle in group for i in circle_windows(circle))
    return tuple(max(0, 2 - counts[i]) for i in range(len(FOURS)))


@lru_cache(maxsize=8192)
def unit_ordinary_support_exists(pasch_circles, ordinary_windows, edge_count):
    # Ignore the ordinary circles' bottom edges. A sign contradiction on the
    # remaining witnesses then excludes every ordinary circle on these windows.
    circle_sources = tuple((circle[0], circle_windows(circle)) for circle in pasch_circles)
    anonymous = tuple(((), windows) for windows in ordinary_windows)
    sources = (*circle_sources, *anonymous)
    counts = Counter(i for _, windows in sources for i in windows)
    required = tuple(max(0, 2 - counts[i]) for i in range(len(FOURS)))
    for indices in common_edge_profiles(required, edge_count):
        edges = tuple((TRIPLES[i], TRIPLE_WINDOWS[TRIPLES[i]]) for i in indices)
        if opposite_signs((*sources, *edges), range(len(FOURS))) is not None:
            return True
    return False


def old_cases(has_pasch):
    if has_pasch:
        for pasch in (FIRST_PASCH, SECOND_PASCH):
            for mask in order_check(6, [frozenset(pasch)])[1]:
                yield pasch, mask
    else:
        for mask in order_check(6)[1]:
            if mask <= reciprocal_mask(mask):
                yield None, mask


def circles_one_radius(circles, number):
    yield from combinations(circles, number)
    if number >= 2:
        for distinct in combinations(circles, number - 1):
            for repeated in distinct:
                yield *distinct, repeated


def selected_groups(circles, circle_total, doubled, pasch, pasch_count, one_radius):
    number = circle_total - pasch_count
    if one_radius and doubled:
        yield from circle_groups(circles, number, True)
        return
    if pasch:
        bases = missing_pairs(pasch)
        for high in high_profiles(pasch, bases, pasch_count):
            primary = tuple((base, pasch) for base, count in zip(bases, high) for _ in range(count))
            ordinary_groups = (circles_one_radius(circles, number) if one_radius else
                               combinations_with_replacement(circles, number))
            for ordinary in ordinary_groups:
                yield *primary, *ordinary
    elif one_radius:
        yield from circles_one_radius(circles, number)
    else:
        yield from circle_groups(circles, circle_total, doubled)


def radius_pools(circles, one_radius):
    if not one_radius:
        return (circles,)
    by_radius = {}
    for circle, capacity in circles.items():
        if len(circle[1]) >= 2:  # At least one ordinary circle must serve two subsets.
            by_radius.setdefault(circle[1], {})[circle] = capacity
    return by_radius.values()


@lru_cache(maxsize=32768)
def circle_degrees_possible(group, edge_count):
    degrees = Counter((cls, label) for base, cls in group for label in base)
    # Each label has two signed anchors of degree at most two. Each excess
    # incidence past the first two forces a common-edge witness at that label.
    return (all(degree <= 4 for degree in degrees.values())
            and sum(max(degree - 2, 0) for degree in degrees.values()) <= edge_count)


def compatible_radius_sets(options, count, feasible, min_tied, prefix=(), capacities=None,
                           minimum_capacity=0):
    """Choose exact classes, dropping incompatible prefixes before any base choices."""
    # When a capacity bound is used, options are ordered by decreasing capacity.
    cumulative = [0]
    if capacities is not None:
        for cls in options:
            cumulative.append(cumulative[-1] + capacities[cls])

    def extend(prefix, start, remaining, tied, capacity):
        if not remaining:
            if tied >= min_tied and capacity >= minimum_capacity:
                yield prefix
            return
        for i in range(start, len(options) - remaining + 1):
            if capacities is not None and capacity + cumulative[i + remaining] - cumulative[i] < minimum_capacity:
                break
            cls = options[i]
            next_tied = tied + (len(cls) >= 2)
            if next_tied + remaining - 1 < min_tied:
                continue
            chosen = (*prefix, cls)
            if feasible(frozenset(chosen)):
                next_capacity = capacity + (capacities[cls] if capacities is not None else 0)
                yield from extend(chosen, i + 1, remaining - 1, next_tied, next_capacity)

    initial = sum(capacities[cls] for cls in prefix) if capacities is not None else 0
    yield from extend(prefix, 0, count - len(prefix), sum(len(cls) >= 2 for cls in prefix), initial)


@lru_cache(maxsize=32768)
def packet_incidence(group):
    one = two = 0
    for circle in group:
        windows = sum(1 << i for i in circle_windows(circle))
        two |= one & windows
        one |= windows
    return one, two


@lru_cache(maxsize=32768)
def omitted_degree_parity(window_mask):
    if not window_mask:
        return 0
    bit = window_mask & -window_mask
    return EDGE_PARITIES[bit.bit_length() - 1] ^ omitted_degree_parity(window_mask ^ bit)


def packets_with_enough_coverage(options, needed, *, edge_count=None):
    """Combine packets while retaining only the first two incidences per window."""
    options = sorted(options, key=len)
    if any(not choices for choices in options):
        return
    covered_options = [tuple((group, *packet_incidence(group)) for group, _ in choices)
                       for choices in options]
    remaining = [0] * (len(options) + 1)
    for i in reversed(range(len(options))):
        remaining[i] = remaining[i + 1] + max(
            one.bit_count() + two.bit_count() for _, one, two in covered_options[i])

    def extend(index, group, one, two):
        covered = one.bit_count() + two.bit_count()
        if covered + remaining[index] < needed:
            return
        if index == len(options):
            if edge_count is not None:
                slack = 3 * edge_count + covered - 2 * len(FOURS)
                # Each extra omitted edge can correct at most two odd degrees.
                if omitted_degree_parity(one ^ two).bit_count() > 2 * slack:
                    return
            yield group
            return
        for packet, first, second in covered_options[index]:
            yield from extend(index + 1, (*group, *packet), one | first, two | second | (one & first))

    yield from extend(0, (), 0, 0)


def few_circle_groups(circles, circle_total, pasch, pasch_count, feasible, pasch_pattern=None,
                      required_circle=None, known_class_sets=None):
    """Select the old radius classes jointly before selecting their ordinary bases."""
    number = circle_total - pasch_count
    needed = 30 - 4 * pasch_count - 3 * (11 - circle_total)
    by_class = {}
    for circle in circles:
        by_class.setdefault(circle[1], []).append(circle)
    max_cap = {cls: max(circles[circle] for circle in pool) for cls, pool in by_class.items()}

    @lru_cache(None)
    def packets(cls, n):
        return tuple((group, sum(circles[circle] for circle in group))
                     for group in circles_one_radius(by_class[cls], n)
                     if cls not in prefix or required_circle in group)

    if pasch:
        bases = missing_pairs(pasch)
        high_choices = [
            tuple((base, pasch) for base, n in zip(bases, high) for _ in range(n))
            for high in high_profiles(pasch, bases, pasch_count)
            if pasch_pattern is None or (2 in high) == (pasch_pattern == "doubled")]
    else:
        high_choices = [()]
    if (circle_total, pasch_count) in ((5, 2), (6, 3)) and pasch_pattern == "doubled":
        # With only four incidences, the doubled Pasch block gives a sign contradiction.
        needed = 5
    if (circle_total, pasch_count) == (6, 3) and pasch_pattern == "three-bases":
        # Three ordinary circles with only one incidence each are excluded.
        needed = 4
    min_tied = 2 if (circle_total == 5 and pasch_count <= 1 or
                     circle_total == 6 and pasch_count <= 2) else 0
    six_ordinary = circle_total == 6 and not pasch_count
    prefix = (required_circle[1],) if required_circle is not None else ()
    options = tuple(cls for cls in by_class if cls not in prefix)
    if six_ordinary:
        options = tuple(sorted(options, key=lambda cls: -max_cap[cls]))
    for class_count in range(2, number + 1):
        multiplicities = [ns for ns in product(range(1, number - class_count + 2), repeat=class_count)
                          if sum(ns) == number]
        if known_class_sets is not None:
            class_choices = known_class_sets[class_count]
        elif six_ordinary:
            # A singleton costs two of the at most three lost incidences.
            class_choices = compatible_radius_sets(
                options, class_count, feasible, max(min_tied, class_count - 1), prefix,
                max_cap, needed - 3 * (number - class_count))
        else:
            class_choices = (compatible_radius_sets(options, class_count, feasible, min_tied, prefix)
                             if min_tied else combinations(options, class_count))
        for classes in class_choices:
            capacities = tuple(max_cap[cls] for cls in classes)
            if sum(capacities) + max(capacities) * (number - class_count) < needed:
                continue
            if known_class_sets is None:
                if not all(feasible(frozenset(pair)) for pair in combinations(classes, 2)):
                    continue
                if not feasible(frozenset(classes)):
                    continue
            for ns in multiplicities:
                if sum(n * cap for n, cap in zip(ns, capacities)) < needed:
                    continue
                choices = [packets(cls, n) for cls, n in zip(classes, ns)]
                if six_ordinary:
                    ordinary_groups = packets_with_enough_coverage(choices, needed, edge_count=5)
                else:
                    ordinary_groups = (tuple(circle for group, _ in selected for circle in group)
                                       for selected in product(*choices)
                                       if sum(cap for _, cap in selected) >= needed)
                for ordinary in ordinary_groups:
                    for high in high_choices:
                        yield *high, *ordinary


def use_class_first(circle_total, pasch_count, one_ordinary_radius, multiple_ordinary_radii):
    return not one_ordinary_radius and ((circle_total == 4 and pasch_count <= 1)
                                       or (circle_total - pasch_count >= 3 and multiple_ordinary_radii))


def one_nonsingleton_groups(circles, feasible, pasch, circle_total, pasch_count):
    """Choose one ordinary class with ties and singleton classes at other radii."""
    tied = {}
    singletons = []
    for circle in circles:
        cls = circle[1]
        if len(cls) >= 2:
            tied.setdefault(cls, []).append(circle)
        else:
            singletons.append(circle)
    ordinary_count = circle_total - pasch_count
    needed = 30 - 4 * pasch_count - 3 * (11 - circle_total)
    if pasch:
        bases = missing_pairs(pasch)
        high_choices = [tuple((base, pasch) for base, n in zip(bases, high) for _ in range(n))
                        for high in high_profiles(pasch, bases, pasch_count)]
    else:
        high_choices = [()]
    for cls, pool in tied.items():
        maximum = max(circles[circle] for circle in pool)
        if maximum < 2:
            continue
        minimum = max(1, (needed - ordinary_count + maximum - 2) // (maximum - 1))
        compatible = [c for c in singletons if feasible(frozenset((cls, c[1])))]
        for count in range(minimum, ordinary_count):
            other = ordinary_count - count
            for group in circles_one_radius(pool, count):
                if sum(circles[circle] for circle in group) + other < needed:
                    continue
                for tail in combinations_with_replacement(compatible, other):
                    if feasible(frozenset((cls, *(c[1] for c in tail)))):
                        for high in high_choices:
                            yield *high, *group, *tail


def partition_index(old, scores, conditions, allowed, *, min_tied=0, require_three=True):
    """Index all feasible complete old-radius partitions as sets of bits."""
    if require_three:
        old.add(z3.Or(*(conditions[cls] for cls in sorted(allowed) if len(cls) == 3)))
    if min_tied:
        tied = [conditions[cls] for cls in sorted(allowed) if len(cls) >= 2]
        old.add(z3.AtLeast(*tied, min_tied) if len(tied) >= min_tied else z3.BoolVal(False))
    equalities = []
    for a, b in combinations(TRIPLES, 2):
        equal = scores[a] == scores[b]
        if len(set(a) & set(b)) >= 2:
            old.add(z3.Not(equal))
        elif satisfiable(old, equal):
            equalities.append(equal)
    index = {}
    bit = 1
    while satisfiable(old):
        model = old.model()
        classes = {}
        for tri in TRIPLES:
            score = model.eval(scores[tri], model_completion=True).as_fraction()
            classes.setdefault(score, []).append(tri)
        for members in classes.values():
            cls = tuple(members)
            if cls in allowed:
                index[cls] = index.get(cls, 0) | bit
        bit <<= 1
        old.add(z3.Or(*(z3.Not(eq) if z3.is_true(model.eval(eq)) else eq for eq in equalities)))
    return index, bit.bit_length() - 1


def doubled_circles_possible(group):
    counts = Counter(group)
    if max(counts.values()) > 2:
        return False
    doubled = [(base, cls) for (base, cls), count in counts.items() if count == 2]
    return (len({cls for _, cls in doubled}) == len(doubled)
            and len(set().union(*(set(base) for base, _ in doubled))) == 2 * len(doubled))


def recorded_partitions(index, count):
    partitions = [set() for _ in range(count)]
    for cls, bits in index.items():
        while bits:
            bit = bits & -bits
            partitions[bit.bit_length() - 1].add(cls)
            bits ^= bit
    return partitions


def six_ordinary_radius_sets(partitions, circles, primary=None):
    """Join only radius classes that actually occur together in an old partition."""
    max_cap = {}
    for (_, cls), capacity in circles.items():
        max_cap[cls] = max(max_cap.get(cls, 0), capacity)
    prefix = (primary,) if primary is not None else ()
    choices = [set() for _ in range(7)]
    for partition in partitions:
        tied = tuple(sorted(cls for cls in partition if cls != primary and len(cls) >= 2 and cls in max_cap))
        singletons = tuple(sorted(cls for cls in partition if len(cls) == 1 and cls in max_cap))
        for n in range(2 - len(prefix), min(len(tied), 6 - len(prefix)) + 1):
            for addition in combinations(tied, n):
                classes = (*prefix, *addition)
                if not any(max_cap[cls] == 3 for cls in classes):
                    continue
                count = len(classes)
                capacity = sum(max_cap[cls] for cls in classes) + 3 * (6 - count)
                if capacity >= 15:
                    choices[count].add(classes)
                if count < 6 and capacity >= 17:
                    for singleton in singletons:
                        choices[count + 1].add((*classes, singleton))
    return tuple(tuple(sorted(parts)) for parts in choices)


def normalized_six_ordinary_groups(old_order=None):
    """Normalize an obligatory three-incidence circle before combining bases."""
    scores = {triangle: radius_score(triangle) for triangle in TRIPLES}
    conditions = {cls: exact_radius_class(scores, cls) for cls in RADIUS_CLASSES}
    partitions = set()
    cases = tuple((pasch, mask) for pasch, mask in old_cases(False)
                  if old_order is None or mask == old_order)
    if not cases:
        raise ValueError(f"No eligible old order with mask {old_order}")
    for _, mask in cases:
        old = old_problem(mask)
        allowed = {cls for cls, condition in conditions.items() if satisfiable(old, condition)}
        index, count = partition_index(old, scores, conditions, allowed, min_tied=2)
        for partition in recorded_partitions(index, count):
            for cls in partition:
                if len(cls) != 3:
                    continue
                for base in PAIRS:
                    for permutation in normalizations((base, cls), PRIMARY):
                        partitions.add(frozenset(
                            tuple(sorted(relabel(t, permutation) for t in other))
                            for other in partition))
        print(f"Normalized {count} old radius partitions for order {mask}.", flush=True)

    print(f"{len(partitions)} normalized old radius partitions.", flush=True)
    circles = {}
    for cls in sorted(set().union(*partitions)):
        for base in PAIRS:
            if any(set(base) <= set(triangle) for triangle in cls):
                continue
            capacity = len(circle_windows((base, cls)))
            if capacity:
                circles[base, cls] = capacity
    choices = six_ordinary_radius_sets(partitions, circles, primary=PRIMARY[1])
    print(f"{sum(map(len, choices))} jointly feasible radius sets before choosing bases.", flush=True)
    for group in few_circle_groups(circles, 6, None, 0, None, required_circle=PRIMARY,
                                   known_class_sets=choices):
        if not doubled_circles_possible(group) or not circle_degrees_possible(group, 5):
            continue
        if not common_edge_profiles(required_coverage(group), 5):
            continue
        yield min(tuple(sorted(relabel_circle(c, p) for c in group))
                  for circle in group if circles[circle] == 3
                  for p in normalizations(circle, PRIMARY))


def normalized_three_pasch_groups(old_order=None):
    """Fix the three Pasch bases before joining compatible ordinary classes."""
    scores = {triangle: radius_score(triangle) for triangle in TRIPLES}
    cases = tuple((pasch, mask) for pasch, mask in old_cases(True)
                  if old_order is None or mask == old_order)
    if not cases:
        raise ValueError(f"No eligible old order with mask {old_order}")
    partitions = set()
    for pasch, mask in cases:
        old = old_problem(mask)
        old.add(exact_radius_class(scores, pasch))
        conditions = {cls: exact_radius_class(scores, cls) for cls in RADIUS_CLASSES
                      if not set(cls) & set(pasch)}
        allowed = {cls for cls, condition in conditions.items() if satisfiable(old, condition)}
        index, count = partition_index(old, scores, conditions, allowed, min_tied=1, require_three=False)
        permutations_to_pasch = tuple(p for base in missing_pairs(pasch)
                                      for p in normalizations((base, pasch), PRIMARY_PASCH))
        for partition in recorded_partitions(index, count):
            for permutation in permutations_to_pasch:
                partitions.add(frozenset(
                    tuple(sorted(relabel(t, permutation) for t in cls)) for cls in partition))
        print(f"Normalized {count} old radius partitions for order {mask}.", flush=True)

    circles = {}
    for cls in sorted(set().union(*partitions)):
        for base in PAIRS:
            if any(set(base) <= set(triangle) for triangle in cls):
                continue
            capacity = len(circle_windows((base, cls)))
            if capacity:
                circles[base, cls] = capacity
    usable = {cls for _, cls in circles}
    choices = [set() for _ in range(4)]
    for partition in partitions:
        active = sorted(partition & usable)
        for count in (2, 3):
            choices[count].update(classes for classes in combinations(active, count)
                                  if any(len(cls) >= 2 for cls in classes))
    known = tuple(tuple(sorted(sets)) for sets in choices)
    print(f"{len(partitions)} normalized partitions and {sum(map(len, known))} radius sets.", flush=True)

    maps = tuple(p for base in missing_pairs(PASCH)
                 for p in normalizations((base, PASCH), PRIMARY_PASCH))
    codes = {circle: i for i, circle in enumerate(sorted(circles))}
    permuted_codes = tuple(
        tuple(codes[relabel_circle(circle, permutation)] for circle in sorted(circles))
        for permutation in maps)
    for group in few_circle_groups(circles, 6, PASCH, 3, None, "three-bases",
                                   known_class_sets=known):
        # The three Pasch circles are fixed as a set. Every relabelled ordinary
        # group occurs because the recorded partitions include all Pasch automorphisms.
        ordinary = tuple(sorted(codes[circle] for circle in group[3:]))
        if any(tuple(sorted(permutation[i] for i in ordinary)) < ordinary
               for permutation in permuted_codes):
            continue
        if not doubled_circles_possible(group) or not circle_degrees_possible(group, 5):
            continue
        if not common_edge_profiles(required_coverage(group), 5):
            continue
        yield tuple(sorted(group))


def possible_groups(circle_total, doubled=False, all_capacity_three=False, pasch_count=0,
                    ordinary_capacity_one=False, one_ordinary_radius=False,
                    multiple_ordinary_radii=False, pasch_pattern=None,
                    one_nonsingleton_radius=False, old_order=None):
    """Use actual old half-space constraints before discarding the order of the labels."""
    scores = {triangle: radius_score(triangle) for triangle in TRIPLES}
    cases = tuple(old_cases(pasch_count > 0))
    if old_order is not None:
        cases = tuple((pasch, mask) for pasch, mask in cases if mask == old_order)
        if not cases:
            raise ValueError(f"No eligible old order with mask {old_order}")
    for pasch, mask in cases:
        old = old_problem(mask)
        if pasch:
            old.add(exact_radius_class(scores, pasch))
        conditions = {cls: exact_radius_class(scores, cls) for cls in RADIUS_CLASSES
                      if not pasch or not set(cls) & set(pasch)}
        allowed = {cls for cls, condition in conditions.items() if satisfiable(old, condition)}
        five_few_pasch = circle_total == 5 and pasch_count <= 1 and multiple_ordinary_radii
        six_few_pasch = circle_total == 6 and pasch_count <= 2 and multiple_ordinary_radii and not one_nonsingleton_radius
        indexed = (not pasch and circle_total == 4 and not one_ordinary_radius) or five_few_pasch or six_few_pasch
        if indexed:
            index, count = partition_index(old, scores, conditions, allowed,
                                           min_tied=2 if five_few_pasch or six_few_pasch else 0,
                                           require_three=not pasch or (six_few_pasch and pasch_count == 1))
            allowed = set(index)
            print(f"Indexed {count} old radius partitions for order {mask}.", flush=True)
        circles = {}
        for cls in sorted(allowed):
            for base in PAIRS:
                if any(set(base) <= set(triangle) for triangle in cls):
                    continue
                capacity = len(four_sets_for_circle(base, cls))
                if capacity and (not all_capacity_three or capacity == 3) and (
                        not ordinary_capacity_one or capacity == 1):
                    circles[base, cls] = capacity
        if not pasch and 3 not in circles.values():
            continue
        @lru_cache(None)
        def feasible(classes):
            if indexed:
                matching_partitions = (1 << count) - 1
                for cls in classes:
                    matching_partitions &= index[cls]
                    if not matching_partitions:
                        return False
                return True
            return (sum(map(len, classes)) == len(set().union(*classes))
                    and satisfiable(old, *(conditions[c] for c in sorted(classes))))

        expanded_four = circle_total == 4 and pasch_count <= 1 and not one_ordinary_radius
        if one_nonsingleton_radius:
            groups = one_nonsingleton_groups(circles, feasible, pasch, circle_total, pasch_count)
        elif use_class_first(circle_total, pasch_count, one_ordinary_radius, multiple_ordinary_radii):
            known = None
            if circle_total == 6 and not pasch:
                known = six_ordinary_radius_sets(recorded_partitions(index, count), circles)
            groups = few_circle_groups(circles, circle_total, pasch, pasch_count, feasible,
                                       pasch_pattern, known_class_sets=known)
            print(f"Generating circular configurations for old order {mask}.", flush=True)
        else:
            groups = (group for pool in radius_pools(circles, one_ordinary_radius)
                      for group in selected_groups(pool, circle_total, doubled, pasch, pasch_count,
                                                   one_ordinary_radius))
        for group in groups:
            if pasch_pattern is not None:
                repeated = len(set(group[:pasch_count])) != pasch_count
                if repeated != (pasch_pattern == "doubled"):
                    continue
            if not pasch and not any(circles[circle] == 3 for circle in group):
                continue
            if multiple_ordinary_radii and len({cls for _, cls in group[pasch_count:]}) < 2:
                continue
            if not one_ordinary_radius and circle_total == 4 and pasch_count <= 1:
                # The single ordinary radius case has already been excluded.
                if len({cls for _, cls in group[pasch_count:]}) < 2:
                    continue
                if not circle_degrees_possible(group, 7):
                    continue
            if one_ordinary_radius and not circle_degrees_possible(group, 11 - circle_total):
                continue
            if ordinary_capacity_one:
                windows = tuple(sorted((circle_windows(circle) for circle in group[pasch_count:]),
                                       key=min))
                if not unit_ordinary_support_exists(group[:pasch_count], windows, 11 - circle_total):
                    continue
            else:
                if not common_edge_profiles(required_coverage(group), 11 - circle_total):
                    continue
            classes = frozenset(cls for _, cls in group if cls != pasch)
            if not feasible(classes):
                continue
            if not doubled_circles_possible(group):
                continue
            if pasch:
                maps = {p for circle in set(group[:pasch_count])
                        for p in normalizations(circle, PRIMARY_PASCH)}
            else:
                maps = {p for circle in group if circles[circle] == 3
                        for p in normalizations(circle, PRIMARY)}
            if not maps:
                raise ArithmeticError(f"No normalization for {group}")
            yield min(tuple(sorted(relabel_circle(c, p) for c in group)) for p in maps)


def compatible_matchings(group):
    doubled = {base for (base, _), count in Counter(group).items() if count == 2}
    return (matching for matching in MATCHINGS if len(matching) == 3 and doubled <= set(matching))


@lru_cache(maxsize=32768)
def local_circle_data(group, four):
    labels = frozenset(four)
    bases = tuple(base for base in PAIRS if labels.issuperset(base))
    local = tuple(circle for circle in group if labels.issuperset(circle[0]))
    by_color = {}
    for base, cls in local:
        by_color.setdefault(cls, []).append((base, four in four_sets_for_circle(base, cls)))
    signature = []
    for cls, witnesses in by_color.items():
        touched = frozenset().union(*map(frozenset, cls))
        signature.append(
            (tuple(sorted((local_labels(base, four), served) for base, served in witnesses)),
             tuple(local_labels(base, four) for base in bases if touched.intersection(base))))
    return local, tuple(sorted(signature))


@lru_cache(None)
def local_labels(support, four):
    return tuple(four.index(label) for label in support)


@lru_cache(maxsize=8192)
def local_triple_pattern(triples, four):
    i = FOURS.index(four)
    local = tuple(tri for tri in triples if i in TRIPLE_WINDOWS[tri])
    return local, tuple(local_labels(tri, four) for tri in local)


@lru_cache(None)
def local_matching_pattern(matching, four):
    labels = frozenset(four)
    local = tuple(base for base in matching if labels.issuperset(base))
    return local, tuple(local_labels(base, four) for base in local)


def canonical_local_signature(triples, matching, classes):
    def permuted(permutation):
        return (tuple(sorted(relabel(tri, permutation) for tri in triples)),
                tuple(sorted(relabel(base, permutation) for base in matching)),
                tuple(sorted(
                    (tuple(sorted((relabel(base, permutation), served) for base, served in witnesses)),
                     tuple(sorted(relabel(base, permutation) for base in touched)))
                    for witnesses, touched in classes)))

    return min(permuted(permutation) for permutation in LOCAL_PERMUTATIONS)


def local_window_possible(group, matching, triples, four, cache, use_cvc5):
    local_triples, triple_pattern = local_triple_pattern(triples, four)
    local_matching, matching_pattern = local_matching_pattern(matching, four)
    circles, signature = local_circle_data(group, four)
    # The fixed four-label model depends only on relabelled supports and
    # on each old radius class's coverage and contact with those supports.
    key = triple_pattern, matching_pattern, signature
    if key not in cache:
        canonical = canonical_local_signature(*key)
        if canonical not in cache:
            problem = signed_problem(local_matching, local_triples, circles, windows=(four,))
            cache[canonical] = satisfiable(problem)
            if not cache[canonical] and use_cvc5 and check_cvc5(problem, "QF_UF") != "unsat":
                raise ArithmeticError(f"Could not independently exclude the local window {key}")
        cache[key] = cache[canonical]
    return cache[key]


def check_shape(group, matching, use_cvc5, local_cache=None, *, shared_anchor=None):
    if not circle_degrees_possible(group, 11 - len(group)):
        return 0, 0
    circle_sources = tuple((circle[0], circle_windows(circle)) for circle in group)
    counts = Counter(i for _, windows in circle_sources for i in windows)
    caps = opposite_capacities(matching, group)
    required = tuple(max(0, 2 - counts[i], (17 - caps[i] - 4 * counts[i]) // 2)
                     for i in range(len(FOURS)))
    odd = signed = 0
    for indices in common_edge_profiles(required, 11 - len(group)):
        triples = tuple(TRIPLES[i] for i in indices)
        if shared_anchor is not None:
            degrees = Counter(label for triangle in triples for label in triangle)
            if degrees[shared_anchor] != 5 or any(degrees[label] != 2 for label in range(6)
                                                   if label != shared_anchor):
                continue
        sources = (*circle_sources, *((tri, TRIPLE_WINDOWS[tri]) for tri in triples))
        if not matching_can_cover(matching, sources, group):
            continue
        if opposite_signs(sources, range(len(FOURS))) is None:
            odd += 1
            continue
        if local_cache is not None:
            order = sorted(range(len(FOURS)), key=lambda i: sum(i in windows for _, windows in sources))
            if any(not local_window_possible(group, matching, triples, FOURS[i], local_cache, use_cvc5)
                   for i in order):
                signed += 1
                continue
        problem = signed_problem(matching, triples, group)
        if satisfiable(problem):
            raise ArithmeticError(f"Signed survivor: {matching}, {triples}, {group}")
        if use_cvc5 and check_cvc5(problem, "QF_UF") != "unsat":
            raise ArithmeticError(f"Could not independently exclude {matching}, {triples}, {group}")
        signed += 1
    return odd, signed


@lru_cache(None)
def labels_without_opposite_double(matching):
    """Pack the four-label slices that have no doubled base opposite the fixed label."""
    return sum(1 << (6 * i + label)
               for i, four in enumerate(FOURS) for label in four
               if all(label in base for base in local_matching_pattern(matching, four)[0]))


def tight_slice_conflicts(circles, triples, circle_counts):
    """Pack the slices that would require an opposite double when two witnesses are available."""
    edge_supports = [[] for _ in FOURS]
    for tri in triples:
        for i in TRIPLE_WINDOWS[tri]:
            edge_supports[i].append(SUPPORT_MASKS[tri])
    conflicts = 0
    for i, edge_masks in enumerate(edge_supports):
        if len(edge_masks) + circle_counts[i] != 2:
            continue
        if len(edge_masks) == 2:
            conflicts |= (edge_masks[0] ^ edge_masks[1]) << (6 * i)
        elif edge_masks:
            base = next(base for base, windows in circles if i in windows)
            conflicts |= (SUPPORT_MASKS[base] & ~edge_masks[0]) << (6 * i)
    return conflicts


def check_group_matchings(group, matchings, use_cvc5, local_cache):
    """Reuse common-edge profiles and combine compatible matchings in one signed query."""
    n_edges = 11 - len(group)
    if not circle_degrees_possible(group, n_edges):
        return 0, 0
    circles = tuple((circle[0], circle_windows(circle)) for circle in group)
    counts_by_window = Counter(i for _, windows in circles for i in windows)
    counts = tuple(counts_by_window[i] for i in range(len(FOURS)))
    profiles = {}
    for matching in matchings:
        capacities = opposite_capacities(matching, group)
        required = tuple(max(0, 2 - counts[i], (17 - cap - 4 * counts[i]) // 2)
                         for i, cap in enumerate(capacities))
        for profile in common_edge_profiles(required, n_edges):
            profiles.setdefault(profile, []).append(matching)

    odd = signed = 0
    for profile, candidates in profiles.items():
        triples = tuple(TRIPLES[i] for i in profile)
        # Profile generation already enforced the total four-label capacity.
        # The remaining test concerns fixed-sign slices in tight windows.
        conflicts = tight_slice_conflicts(circles, triples, counts)
        candidates = [m for m in candidates if not conflicts & labels_without_opposite_double(m)]
        if not candidates:
            continue
        sources = (*circles, *((tri, TRIPLE_WINDOWS[tri]) for tri in triples))
        if opposite_signs(sources, range(len(FOURS))) is None:
            odd += len(candidates)
            continue
        signed += len(candidates)
        if local_cache is not None:
            order = sorted(range(len(FOURS)), key=lambda i: sum(i in windows for _, windows in sources))
            candidates = [m for m in candidates
                          if all(local_window_possible(group, m, triples, FOURS[i], local_cache, use_cvc5)
                                 for i in order)]
        if not candidates:
            continue
        if len(candidates) == 1:
            problem = signed_problem(candidates[0], triples, group)
        else:
            union = tuple(sorted(set().union(*candidates)))
            problem = signed_problem(union, triples, group, matching_choices=candidates)
        if satisfiable(problem):
            raise ArithmeticError(f"Signed survivor: {candidates}, {triples}, {group}")
        if use_cvc5 and check_cvc5(problem, "QF_UF") != "unsat":
            raise ArithmeticError(f"Could not independently exclude {candidates}, {triples}, {group}")
    return odd, signed


def rank_two_four_pasch_groups():
    """Six-circle rank-two cases after the four-label incidence reduction."""
    scores = {triangle: radius_score(triangle) for triangle in TRIPLES}

    def triangle(*labels):
        return tuple(sorted(labels))

    for pasch, mask in old_cases(True):
        old = old_problem(mask)
        old.add(exact_radius_class(scores, pasch))
        for a, b, c in permutations(missing_pairs(pasch)):
            x, y = a
            for b_other, (u, v) in product(b, (c, c[::-1])):
                anchor = next(label for label in b if label != b_other)
                left_base, right_base = triangle(x, u), triangle(y, v)
                left_pairs = ((triangle(y, u, v), triangle(x, b_other, v)),
                              (triangle(x, y, v), triangle(b_other, u, v)))
                right_pairs = ((triangle(x, u, v), triangle(y, b_other, u)),
                               (triangle(x, y, u), triangle(b_other, u, v)))
                for left, right in product(left_pairs, right_pairs):
                    if set(left) & set(right):
                        continue
                    left_score, right_score = scores[left[0]], scores[right[0]]
                    if not satisfiable(old, left_score == scores[left[1]],
                                       right_score == scores[right[1]], left_score != right_score):
                        continue
                    left_classes = [cls for cls in RADIUS_CLASSES if set(left) <= set(cls)
                                    and all(not set(left_base) <= set(t) for t in cls)]
                    right_classes = [cls for cls in RADIUS_CLASSES if set(right) <= set(cls)
                                     and all(not set(right_base) <= set(t) for t in cls)]
                    for left_class, right_class in product(left_classes, right_classes):
                        if satisfiable(old, exact_radius_class(scores, left_class),
                                       exact_radius_class(scores, right_class)):
                            yield ((a, pasch), (a, pasch), (b, pasch), (c, pasch),
                                   (left_base, left_class), (right_base, right_class)), anchor


def rank_two_sparse_pasch_groups(pasch_count):
    """Fill the circle incidence demands for a common signed anchor."""
    scores = {triangle: radius_score(triangle) for triangle in TRIPLES}
    for pasch, mask in old_cases(True):
        old = old_problem(mask)
        old.add(exact_radius_class(scores, pasch))
        conditions = {cls: exact_radius_class(scores, cls) for cls in RADIUS_CLASSES
                      if len(cls) >= 2 and not set(cls) & set(pasch)}
        pool = []
        for cls, condition in conditions.items():
            if not satisfiable(old, condition):
                continue
            for base in PAIRS:
                if any(set(base) <= set(t) for t in cls):
                    continue
                circle = base, cls
                windows = circle_windows(circle)
                if len(windows) >= 5 - pasch_count:
                    pool.append((circle, windows))
        options = tuple(tuple(i for i, (_, windows) in enumerate(pool) if q in windows)
                        for q in range(len(FOURS)))

        @lru_cache(maxsize=16384)
        def completions(required, left):
            if sum(required) > 3 * left:
                return frozenset()
            deficient = [q for q, n in enumerate(required) if n]
            if not deficient:
                return frozenset(combinations_with_replacement(range(len(pool)), left))
            q = min(deficient, key=lambda i: len(options[i]))
            result = set()
            for i in options[q]:
                windows = pool[i][1]
                remainder = tuple(max(0, n - (j in windows)) for j, n in enumerate(required))
                result.update(tuple(sorted((i, *tail))) for tail in completions(remainder, left - 1))
            return frozenset(result)

        @lru_cache(None)
        def feasible(classes):
            return satisfiable(old, *(conditions[cls] for cls in sorted(classes)))

        bases = missing_pairs(pasch)
        for pattern in high_profiles(pasch, bases, pasch_count):
            high = tuple((base, pasch) for base, n in zip(bases, pattern) for _ in range(n))
            covered = Counter(i for circle in high for i in circle_windows(circle))
            for anchor in range(6):
                required = tuple(max(0, (1 if anchor in four else 2) - covered[i])
                                 for i, four in enumerate(FOURS))
                for indices in completions(required, 6 - pasch_count):
                    ordinary = tuple(pool[i][0] for i in indices)
                    classes = frozenset(cls for _, cls in ordinary)
                    if len(classes) >= 2 and feasible(classes):
                        yield (*high, *ordinary), anchor


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--circle-total", type=int, choices=range(2, 12), required=True)
    parser.add_argument("--pasch-circles", type=int, choices=range(5), default=0)
    parser.add_argument("--doubled", action="store_true",
                        help="check the three-circle branch with two circles on one base at one radius")
    parser.add_argument("--all-capacity-three", action="store_true")
    parser.add_argument("--ordinary-capacity-one", action="store_true",
                        help="restrict each non-Pasch circle to a single four-label subset")
    parser.add_argument("--one-ordinary-radius", action="store_true",
                        help="restrict all ordinary circles to the same old radius class")
    parser.add_argument("--multiple-ordinary-radii", action="store_true",
                        help="restrict the circles to at least two non-Pasch old radius classes")
    parser.add_argument("--one-nonsingleton-radius", action="store_true",
                        help="restrict to one tied ordinary radius class and other singleton classes")
    parser.add_argument("--pasch-pattern", choices=("doubled", "two-bases", "three-bases"),
                        help="select a missing-base distribution for two or three Pasch circles")
    parser.add_argument("--cvc5", action="store_true")
    parser.add_argument("--local-precheck", action="store_true",
                        help="cache four-label relaxations before the full signed check")
    parser.add_argument("--batch-matchings", action="store_true",
                        help="combine compatible matchings for each common-edge profile")
    parser.add_argument("--rank-two", action="store_true",
                        help="check the rank-two reduction for six circles with two to four Pasch circles")
    parser.add_argument("--old-order", type=int, help="restrict the check to one old order mask")
    parser.add_argument("--skip-first", type=int, default=0,
                        help="reuse a previously verified prefix of this configuration order")
    parser.add_argument("--stop-after", type=int, help="last configuration to check in this run")
    parser.add_argument("--progress-every", type=int)
    args = parser.parse_args()
    if args.rank_two:
        if args.circle_total != 6 or args.pasch_circles < 2:
            parser.error("--rank-two requires six circles and at least two Pasch circles")
        groups = list(rank_two_four_pasch_groups() if args.pasch_circles == 4
                      else rank_two_sparse_pasch_groups(args.pasch_circles))
        cases = [check_shape(group, matching, args.cvc5, shared_anchor=anchor)
                 for group, anchor in groups for matching in compatible_matchings(group)]
        print(f"{len(groups)} rank-two circle groups and {len(cases)} matchings: "
              f"{sum(odd for odd, _ in cases)} odd-cycle exclusions, "
              f"{sum(signed for _, signed in cases)} signed exclusions.", flush=True)
        return
    if args.doubled and args.circle_total != 3:
        parser.error("--doubled requires three circles")
    if args.circle_total > 6 and not args.one_ordinary_radius:
        parser.error("more than six circles require the same ordinary radius")
    if args.one_nonsingleton_radius and (args.circle_total not in (5, 6)
                                        or args.pasch_circles > args.circle_total - 4
                                        or args.one_ordinary_radius):
        parser.error("--one-nonsingleton-radius requires five or six circles and at least four ordinary circles")
    if (not args.pasch_circles and args.circle_total > 4
            and not (args.one_ordinary_radius or args.one_nonsingleton_radius
                     or (args.circle_total in (5, 6) and args.multiple_ordinary_radii))):
        parser.error("the multi-radius no-Pasch checker handles at most six circles")
    ordinary_count = args.circle_total - args.pasch_circles
    if args.circle_total in (5, 6) and args.pasch_circles <= 2 and args.multiple_ordinary_radii:
        ordinary_limit = args.circle_total - 1
    else:
        ordinary_limit = 3 if use_class_first(args.circle_total, args.pasch_circles, args.one_ordinary_radius,
                                             args.multiple_ordinary_radii) else 2
    if args.pasch_circles and (ordinary_count < 1
                              or (ordinary_count > ordinary_limit and not (
                                  args.one_ordinary_radius or args.one_nonsingleton_radius))
                              or args.doubled or args.all_capacity_three):
        parser.error("unsupported number of ordinary circles")
    if args.ordinary_capacity_one and not args.pasch_circles:
        parser.error("without a Pasch circle the all-capacity-one branch is already excluded")
    if args.multiple_ordinary_radii and args.one_ordinary_radius:
        parser.error("ordinary radius restrictions are incompatible")
    valid_patterns = {2: {"doubled", "two-bases"}, 3: {"doubled", "three-bases"}}
    if args.pasch_pattern and args.pasch_pattern not in valid_patterns.get(args.pasch_circles, set()):
        parser.error("--pasch-pattern must match the declared number of Pasch circles")
    if args.progress_every is not None and args.progress_every <= 0:
        parser.error("--progress-every must be positive")
    shapes = {}
    if (args.circle_total == 6 and args.pasch_circles == 0 and args.multiple_ordinary_radii
            and not args.one_nonsingleton_radius and not args.all_capacity_three and args.old_order is None):
        groups = normalized_six_ordinary_groups(args.old_order)
    elif (args.circle_total == 6 and args.pasch_circles == 3 and args.multiple_ordinary_radii
          and args.pasch_pattern == "three-bases" and not args.ordinary_capacity_one):
        groups = normalized_three_pasch_groups(args.old_order)
    else:
        groups = possible_groups(args.circle_total, args.doubled, args.all_capacity_three,
                                 args.pasch_circles, args.ordinary_capacity_one, args.one_ordinary_radius,
                                 args.multiple_ordinary_radii, args.pasch_pattern,
                                 args.one_nonsingleton_radius, args.old_order)
    class_first = use_class_first(args.circle_total, args.pasch_circles, args.one_ordinary_radius,
                                 args.multiple_ordinary_radii)
    for group in groups if class_first else set(groups):
        shapes.setdefault(incidence_signature(group), group)
    count = sum(sum(1 for _ in compatible_matchings(group)) for group in shapes.values())
    stop = count if args.stop_after is None else args.stop_after
    if not 0 <= args.skip_first <= stop <= count:
        parser.error("require 0 <= --skip-first <= --stop-after <= total configurations")
    orbits = ((group, matching) for group in sorted(shapes.values()) for matching in compatible_matchings(group))
    print(f"{len(shapes)} circle groups and {count} matchings to check.", flush=True)
    interval = args.progress_every or min(10000, max(100, count // 10))
    local_cache = {} if args.local_precheck else None
    odd_cycles = signed_cases = 0
    if args.batch_matchings:
        index = 0
        next_report = (args.skip_first // interval + 1) * interval
        for group in sorted(shapes.values()):
            matchings = tuple(compatible_matchings(group))
            start, index = index, index + len(matchings)
            if index <= args.skip_first:
                continue
            selected = matchings[max(0, args.skip_first - start):max(0, stop - start)]
            odd, signed = check_group_matchings(group, selected, args.cvc5, local_cache)
            odd_cycles += odd
            signed_cases += signed
            checked = min(index, stop)
            if checked >= next_report:
                print(f"{checked}/{count} shapes, {odd_cycles} odd and {signed_cases} signed.", flush=True)
                next_report = (checked // interval + 1) * interval
            if index >= stop:
                break
        print(f"{stop - args.skip_first} configurations checked in this run: "
              f"{odd_cycles} odd-cycle exclusions, {signed_cases} signed exclusions.", flush=True)
        return
    for index, (group, matching) in enumerate(orbits, start=1):
        if index > stop:
            break
        if index <= args.skip_first:
            continue
        odd, signed = check_shape(group, matching, args.cvc5, local_cache)
        odd_cycles += odd
        signed_cases += signed
        if index % interval == 0:
            print(f"{index}/{count} shapes, {odd_cycles} odd and {signed_cases} signed.",
                  flush=True)
    print(f"{stop - args.skip_first} configurations checked in this run: "
          f"{odd_cycles} odd-cycle exclusions, {signed_cases} signed exclusions.", flush=True)


if __name__ == "__main__":
    main()
