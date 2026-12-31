"""Exclude ten supporting curves when none uses the radius of a Pasch system."""

import argparse
from functools import lru_cache
from itertools import combinations, combinations_with_replacement, product

import z3

from Erdos827EightMagnitudeOrderCheck import order_check
from Erdos827PairedNineWitnessCheck import FOURS, MATCHINGS, PAIRS, TRIPLES
from Erdos827PairedNineWitnessCheck import four_sets_for_circle, opposite_sign_components, opposite_signs
from Erdos827PairedPaschCheck import radius_score
from Erdos827SevenMagnitudeCheck import check_cvc5, linear_problem


TRIPLE_CLASSES = tuple(triples for triples in combinations(TRIPLES, 3)
                       if all(len(set(a) & set(b)) == 1 for a, b in combinations(triples, 2)))
SIGNED_TACTIC = z3.Then("simplify", "solve-eqs", z3.With(z3.Tactic("sat"), euf=True))


def satisfiable(problem, *assumptions):
    result = problem.check(*assumptions)
    if result == z3.unknown:
        raise ArithmeticError(problem.reason_unknown())
    return result == z3.sat


def reciprocal_mask(mask):
    reversed_bits = [FOURS.index(tuple(5 - i for i in reversed(four))) for four in FOURS]
    return sum((1 - ((mask >> bit) & 1)) << i for i, bit in enumerate(reversed_bits))


def old_problem(mask):
    problem = linear_problem(mask, count=6)
    logs = z3.Reals("s0 s1 s2 s3 s4 s5")
    for four in combinations_with_replacement(range(6), 4):
        if max(four.count(i) for i in four) <= 2:
            problem.add(sum(logs[i] for i in four) != 0)
    return problem


def exact_radius_class(scores, radius_class):
    common = scores[radius_class[0]]
    return z3.And(*(common == scores[t] for t in radius_class[1:]),
                  *(common != scores[t] for t in TRIPLES if t not in radius_class))


def old_radius_profiles(mask):
    """Find the maximal compatible sets of exact three-triangle radius classes."""
    problem = old_problem(mask)
    scores = {triangle: radius_score(triangle) for triangle in TRIPLES}

    admissible = {}
    for radius_class in TRIPLE_CLASSES:
        exact = exact_radius_class(scores, radius_class)
        if satisfiable(problem, exact):
            flag = z3.Bool(f"class_{len(admissible)}")
            admissible[radius_class] = flag
            problem.add(flag == exact)

    profiles = []
    while satisfiable(problem):
        model = problem.model()
        active = {flag for flag in admissible.values() if z3.is_true(model.eval(flag))}
        problem.push()
        problem.add(*active)
        for flag in admissible.values():
            if flag not in active and satisfiable(problem, flag):
                active.add(flag)
                problem.add(flag)
        problem.pop()
        profiles.append(frozenset(cls for cls, flag in admissible.items() if flag in active))
        # All subsets of this maximal profile have already been covered.
        problem.add(z3.Or(*(flag for flag in admissible.values() if flag not in active)))
    return profiles


def unsigned_problem(profiles, matching):
    problem = z3.SolverFor("QF_LIA")
    triples = {tri: z3.Int(f"triple_{i}") for i, tri in enumerate(TRIPLES)}
    circles = {}
    active = {}
    for radius_class in sorted(set().union(*profiles)):
        counts = []
        for base in PAIRS:
            if all(len(set(base) & set(t)) == 1 for t in radius_class):
                count = z3.Int(f"circle_{len(circles)}")
                circles[base, radius_class] = count
                problem.add(count <= (2 if base in matching else 1))
                counts.append(count)
        active[radius_class] = z3.Sum(counts) > 0
    problem.add(z3.Or(*(z3.And(*(z3.Not(flag) for cls, flag in active.items() if cls not in profile))
                       for profile in profiles)))

    variables = list(triples.values()) + list(circles.values())
    problem.add(*(n >= 0 for n in variables))
    problem.add(z3.Sum(variables) == 10)
    enforce_windows(problem, triples, circles, matching, max_witnesses=2)
    return problem, triples, circles


def enforce_windows(problem, triples, circles, matching, *, max_witnesses):
    """Impose the tight sign slices and the upper bounds for opposite-edge comparisons."""
    for base in PAIRS:
        counts = [n for (pair, _), n in circles.items() if pair == base]
        problem.add(z3.Sum(counts) <= 4, z3.Sum([z3.If(n == 2, 1, 0) for n in counts]) <= 1)

    windows = {key: four_sets_for_circle(*key) for key in circles}
    for four in FOURS:
        labels = set(four)
        here = {tri: n for tri, n in triples.items() if set(tri) <= labels}
        circles_here = [(base, n) for (base, cls), n in circles.items() if four in windows[base, cls]]
        triple_count = z3.Sum(list(here.values()))
        circle_count = z3.Sum([n for _, n in circles_here])
        total = triple_count + circle_count
        problem.add(total >= 2, total <= max_witnesses)
        diagonals_here = [pair for pair in matching if set(pair) <= labels]
        for i in four:
            if any(i not in pair for pair in diagonals_here):
                continue
            fixed_triples = z3.Sum([n for tri, n in here.items() if i in tri])
            fixed_circles = z3.Sum([n for base, n in circles_here if i in base])
            problem.add(z3.Implies(z3.And(total == 2, triple_count == 2), fixed_triples != 1))
            problem.add(z3.Implies(z3.And(total == 2, triple_count == 1, fixed_circles == 1),
                                   fixed_triples == 1))

        capacities = []
        for base in combinations(four, 2):
            opposite = tuple(sorted(labels - set(base)))
            if base > opposite:
                continue
            bounds = []
            for left, right in ((base, opposite), (opposite, base)):
                if right not in diagonals_here:
                    unmatched = [z3.If(circles.get((right, cls), z3.IntVal(0)) == 0, n, 0)
                                 for (pair, cls), n in circles.items()
                                 if pair == left and any(set(right) & set(t) for t in cls)]
                    bounds.append(4 - z3.Sum(unmatched))
            if not bounds:
                capacities.append(z3.IntVal(6))
            elif len(bounds) == 1:
                capacities.append(bounds[0])
            else:
                capacities.append(z3.If(bounds[0] <= bounds[1], bounds[0], bounds[1]))
        problem.add(z3.Sum(capacities) + 2 * triple_count + 4 * circle_count >= 16)


@lru_cache(maxsize=1)
def signed_score_variables():
    radius = z3.DeclareSort("Radius")
    scores = {(base, bits): z3.Const(f"r_{base[0]}_{base[1]}_{bits[0]}_{bits[1]}", radius)
              for base in PAIRS for bits in product(range(2), repeat=2)}
    opposite = {}
    for four in FOURS:
        disjoint = [(base, complement) for base in combinations(four, 2)
                    if base < (complement := tuple(sorted(set(four) - set(base))))]
        for bits in product(range(2), repeat=4):
            assignment = dict(zip(four, bits))
            opposite[four, bits] = z3.Or(*(scores[e, tuple(assignment[i] for i in e)]
                                          == scores[f, tuple(assignment[i] for i in f)]
                                          for e, f in disjoint))
    return radius, scores, opposite


@lru_cache(None)
def absent_common_edge_constraints(triangle):
    _, scores, _ = signed_score_variables()
    edges = tuple(combinations(triangle, 2))
    constraints = []
    for bits in product(range(2), repeat=3):
        assignment = dict(zip(triangle, bits))
        constraints.append(z3.Distinct(
            *(scores[edge, tuple(assignment[i] for i in edge)] for edge in edges)))
    return tuple(constraints)


@lru_cache(maxsize=1024)
def matching_edge_pairs(choices):
    return frozenset(frozenset(pair) for matching in choices for pair in combinations(matching, 2))


def signed_problem(matching, triple_sources, circle_sources, windows=FOURS, *, matching_choices=()):
    """Full signed model, or its relaxation on the selected four-label windows."""
    labels = tuple(map(frozenset, windows))
    bases = tuple(base for base in PAIRS if any(q.issuperset(base) for q in labels))
    triples = tuple(tri for tri in TRIPLES if any(q.issuperset(tri) for q in labels))
    sources = [(base, four_sets_for_circle(base, cls)) for base, cls in circle_sources]
    sources.extend((tri, tuple(four for four in FOURS if set(tri) <= set(four)))
                   for tri in triple_sources)
    problem = SIGNED_TACTIC.solver()
    components = opposite_sign_components([(base, frozenset(served)) for base, served in sources],
                                         windows)
    if components is None:
        problem.add(z3.BoolVal(False))
        return problem
    parities, roots, _ = components
    # Fixing one label leaves eight windows. The three opposite-edge
    # pairings cover at most seven, since only one can have a doubled
    # radius on the edge opposite the fixed label.
    for four in windows:
        available = [i for i, (_, served) in enumerate(sources) if four in served]
        for label in four:
            if available and all(label in roots[i] for i in available):
                values = {(roots[i][label], parities[i][label]) for i in available}
                if len(values) == 1:
                    problem.add(z3.BoolVal(False))
                    return problem
    first = {i: next((n for n, (support, _) in enumerate(sources) if i in support), None)
             for i in range(6)}
    free = {(r, i): z3.Bool(f"sign_{r}_{i}")
            for entries in roots for i, r in entries.items() if r != first[i]}
    signs, hits = [], []
    false = z3.BoolVal(False)
    for (support, _), parity, root in zip(sources, parities, roots):
        flags = {}
        table = {}
        for i in support:
            variable = free.get((root[i], i))
            flags[i] = z3.BoolVal(bool(parity[i])) if variable is None else (
                z3.Not(variable) if parity[i] else variable)
        for bits in product(range(2), repeat=len(support)):
            if any(root[i] == first[i] and parity[i] != bit for i, bit in zip(support, bits)):
                table[bits] = false
            else:
                table[bits] = z3.And(*(flags[i] if bit else z3.Not(flags[i])
                                      for i, bit in zip(support, bits) if root[i] != first[i]))
        signs.append(flags)
        hits.append(table)
    number_circles = len(circle_sources)
    choices = [z3.Bools(f"apex_{i}_0 apex_{i}_1 apex_{i}_2") for i in range(len(triple_sources))]

    radius, new_scores, opposite = signed_score_variables()
    old_classes = sorted({cls for _, cls in circle_sources})
    old_scores = {cls: z3.Const(f"old_{i}", radius) for i, cls in enumerate(old_classes)}
    if len(old_scores) > 1:
        problem.add(z3.Distinct(*old_scores.values()))

    def hit(source, assignment):
        return hits[source][tuple(assignment[i] for i in signs[source])]

    def new_score(base, assignment):
        return new_scores[base, tuple(assignment[i] for i in base)]

    for group in choices:
        problem.add(z3.Or(*group), *(z3.Not(z3.And(a, b)) for a, b in combinations(group, 2)))

    diagonals = {}
    no_diagonal = {}
    for base in bases:
        a, b, c, d = [new_scores[base, bits] for bits in product(range(2), repeat=2)]
        problem.add(a != b, a != c, d != b, d != c)
        if base in matching:
            problem.add(z3.Or(a != d, b != c))
            diagonals[base] = ((a, d), (b, c))
            no_diagonal[base] = z3.And(a != d, b != c)
        else:
            problem.add(a != d, b != c)
    allowed_pairs = matching_edge_pairs(tuple(matching_choices)) if matching_choices else None
    for left, right in combinations(diagonals, 2):
        if allowed_pairs is not None and frozenset((left, right)) not in allowed_pairs:
            # Two disjoint edges on six labels determine their full matching.
            problem.add(z3.Or(no_diagonal[left], no_diagonal[right]))
        else:
            # A doubled radius uses both circles of that radius through q and -q.
            for (a, d), (b, c) in product(diagonals[left], diagonals[right]):
                problem.add(z3.Or(a != d, b != c, a != b))
    for i, j in combinations(range(number_circles), 2):
        if circle_sources[i][0] == circle_sources[j][0]:
            problem.add(z3.Or(*(signs[i][lab] != signs[j][lab] for lab in signs[i])))
    for i, j in combinations(range(len(triple_sources)), 2):
        if triple_sources[i] == triple_sources[j]:
            a, b = signs[number_circles + i], signs[number_circles + j]
            problem.add(z3.Or(*(a[lab] != b[lab] for lab in a),
                              *(x != y for x, y in zip(choices[i], choices[j]))))

    for (base, bits), score in new_scores.items():
        if base not in bases:
            continue
        assignment = dict(zip(base, bits))
        for cls, old_score in old_scores.items():
            if not any(set(base) & set(tri) for tri in cls):
                continue
            possible = [hit(i, assignment) for i, source in enumerate(circle_sources) if source == (base, cls)]
            problem.add((score == old_score) == z3.Or(False, *possible))
    comparisons_by_edge = {}
    comparisons_by_opponents = {}
    repeated_support_equalities = {}
    for tri in triples:
        relevant = [i for i, support in enumerate(triple_sources) if support == tri]
        if not relevant:
            problem.add(*absent_common_edge_constraints(tri))
            continue
        for bits in product(range(2), repeat=3):
            assignment = dict(zip(tri, bits))
            equalities = []
            for apex, (a, b) in enumerate(combinations(combinations(tri, 2), 2)):
                possible = [z3.And(choices[i][apex], hit(number_circles + i, assignment)) for i in relevant]
                left, right = new_score(a, assignment), new_score(b, assignment)
                equality = left == right
                problem.add(equality == z3.Or(False, *possible))
                equalities.append(equality)
                if len(relevant) >= 2:
                    repeated_support_equalities[tri, bits, apex] = equality
                shared = next(iter(set(a) & set(b)))
                for score in (left, right):
                    comparisons_by_edge.setdefault((shared, score), []).append(equality)
                opponents = tuple((i, assignment[i]) for i in tri if i != shared)
                comparisons_by_opponents.setdefault(opponents, []).append(equality)
            # Off the old hyperbola no signed triple can give two common-edge equalities.
            if len(relevant) >= 2:
                problem.add(*(z3.Or(z3.Not(a), z3.Not(b)) for a, b in combinations(equalities, 2)))
    # At fixed q, anchor and radius there are at most two circles, each with one more old point.
    for equalities in comparisons_by_edge.values():
        problem.add(*(z3.Or(z3.Not(a), z3.Not(b)) for a, b in combinations(equalities, 2)))
    # A fixed signed opponent pair admits at most one old common apex.
    for equalities in comparisons_by_opponents.values():
        problem.add(*(z3.Or(z3.Not(a), z3.Not(b)) for a, b in combinations(equalities, 2)))

    # Two antipodal witness pairs with the same relative signs on two common
    # labels force distinct lines through the origin, so q cannot be on both.
    antipodal = []
    for (tri, bits, apex), equality in repeated_support_equalities.items():
        if bits[0] == 0:
            opposite_bits = tuple(1 - bit for bit in bits)
            other = repeated_support_equalities[tri, opposite_bits, apex]
            antipodal.append((dict(zip(tri, bits)), z3.And(equality, other)))
    for (left, left_event), (right, right_event) in combinations(antipodal, 2):
        differences = [left[i] != right[i] for i in left.keys() & right.keys()]
        if differences.count(False) >= 2 or differences.count(True) >= 2:
            problem.add(z3.Or(z3.Not(left_event), z3.Not(right_event)))

    for four in windows:
        available = [i for i, (_, served) in enumerate(sources) if four in served]
        for bits in product(range(2), repeat=4):
            assignment = dict(zip(four, bits))
            problem.add(z3.Or(opposite[four, bits], *(hit(i, assignment) for i in available)))
    return problem


def witness_sources(triple_sources, circle_sources):
    sources = [(base, four_sets_for_circle(base, cls)) for base, cls in circle_sources]
    sources.extend((tri, frozenset(four for four in FOURS if set(tri) <= set(four)))
                   for tri in triple_sources)
    return sources


def check_matching(profiles, matching, use_cvc5):
    problem, triples, circles = unsigned_problem(profiles, matching)
    variables = list(triples.values()) + list(circles.values())
    odd_cycles = signed_cases = 0
    while satisfiable(problem):
        model = problem.model()
        counts = {v: model.eval(v, model_completion=True).as_long() for v in variables}
        problem.add(z3.Or(*(v != count for v, count in counts.items())))
        triple_sources = [t for t, var in triples.items() for _ in range(counts[var])]
        circle_sources = [key for key, var in circles.items() for _ in range(counts[var])]
        if opposite_signs(witness_sources(triple_sources, circle_sources)) is None:
            odd_cycles += 1
            continue
        signed = signed_problem(matching, triple_sources, circle_sources)
        if satisfiable(signed) or (use_cvc5 and check_cvc5(signed, "QF_UF") != "unsat"):
            raise ArithmeticError(f"Unexpected signed configuration: {matching, triple_sources, circle_sources}.")
        signed_cases += 1
    return odd_cycles, signed_cases


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cvc5", action="store_true", help="cross-check the signed cases with cvc5")
    args = parser.parse_args()
    matchings = [m for m in MATCHINGS if len(m) == 3]
    masks = [m for m in order_check(6)[1] if m <= reciprocal_mask(m)]
    if (len(masks), len(matchings)) != (6, 15):
        raise ArithmeticError("Unexpected number of reciprocal order or matching types.")
    for mask in masks:
        profiles = old_radius_profiles(mask)
        cases = [check_matching(profiles, matching, args.cvc5) for matching in matchings]
        print(f"Order {mask}: {len(profiles)} maximal profiles, "
              f"{sum(n for n, _ in cases)} odd cycles, {sum(n for _, n in cases)} signed cases excluded.",
              flush=True)
    print("Ten curves without a Pasch-radius circle are impossible.")


if __name__ == "__main__":
    main()
