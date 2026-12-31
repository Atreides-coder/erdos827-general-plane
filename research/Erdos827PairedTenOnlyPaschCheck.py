"""Exclude ten or eleven standard witnesses with few non-Pasch circles."""

import argparse
from itertools import combinations, permutations, product

import z3

from Erdos827PairedNineWitnessCheck import MATCHINGS, PAIRS, TRIPLES, four_sets_for_circle
from Erdos827PairedNineWitnessCheck import missing_pairs, opposite_signs
from Erdos827PairedTenWitnessCheck import enforce_windows, satisfiable, signed_problem, witness_sources
from Erdos827SevenMagnitudeCheck import check_cvc5


PASCH = ((0, 2, 4), (0, 3, 5), (1, 2, 5), (1, 3, 4))


def ordinary_circle_types():
    seen = set()
    remaining = [tri for tri in TRIPLES if tri not in PASCH]
    for size in (1, 2, 3):
        for cls in combinations(remaining, size):
            overlaps = [len(set(a) & set(b)) for a, b in combinations(cls, 2)]
            if any(n > 1 or (size == 3 and n == 0) for n in overlaps):
                continue
            labels = set().union(*map(set, cls))
            for base in PAIRS:
                meets = [len(set(base) & set(tri)) for tri in cls]
                if max(meets) > 1 or not sum(meets):
                    continue
                key = base, four_sets_for_circle(base, cls), frozenset(e for e in PAIRS if set(e) & labels)
                if key not in seen:
                    seen.add(key)
                    yield base, cls


def circle_type(base, cls):
    labels = set().union(*map(set, cls))
    return base, tuple(sorted(four_sets_for_circle(base, cls))), tuple(sorted(labels)) if len(labels) <= 4 else ()


def paired_symmetries(high):
    for order in permutations(range(3)):
        if any(high[i] != high[order[i]] for i in range(3)):
            continue
        for flips in product(range(2), repeat=3):
            if sum(flips) % 2 == 0:
                yield tuple(2 * order[i] + (j ^ flips[i]) for i in range(3) for j in range(2))


def ordinary_orbits(high, matchings):
    types = {circle_type(base, cls): (base, cls) for base, cls in ordinary_circle_types()}
    symmetries = list(paired_symmetries(high))
    for matching in matchings:
        for kind, (base, cls) in types.items():
            representative = True
            for symmetry in symmetries:
                def mapped(labels):
                    return tuple(sorted(symmetry[i] for i in labels))

                image = (tuple(sorted(map(mapped, matching))),
                         circle_type(mapped(base), tuple(sorted(map(mapped, cls)))))
                if image < (matching, kind):
                    representative = False
                    break
            if representative:
                yield matching, (base, cls)


def check_profile(high, matching, use_cvc5, ordinary=None, witness_total=10):
    circle_sources = [(base, PASCH) for base, n in zip(missing_pairs(PASCH), high) for _ in range(n)]
    if ordinary:
        circle_sources.append(ordinary)
    return check_fixed_circles(circle_sources, matching, use_cvc5, witness_total)


def check_fixed_circles(circle_sources, matching, use_cvc5, witness_total):
    problem = z3.SolverFor("QF_LIA")
    triples = {tri: z3.Int(f"triple_{i}") for i, tri in enumerate(TRIPLES)}
    circles = {key: z3.IntVal(circle_sources.count(key)) for key in set(circle_sources)}
    problem.add(*(n >= 0 for n in triples.values()),
                z3.Sum(list(triples.values())) == witness_total - len(circle_sources))
    incidence_limit = 3 * (witness_total - len(circle_sources))
    incidence_limit += sum(len(four_sets_for_circle(*key)) for key in circle_sources)
    enforce_windows(problem, triples, circles, matching,
                    max_witnesses=incidence_limit - 28)

    odd_cycles = signed_cases = 0
    while satisfiable(problem):
        model = problem.model()
        counts = {tri: model.eval(var, model_completion=True).as_long() for tri, var in triples.items()}
        problem.add(z3.Or(*(var != counts[tri] for tri, var in triples.items())))
        triple_sources = [tri for tri, n in counts.items() for _ in range(n)]
        if opposite_signs(witness_sources(triple_sources, circle_sources)) is None:
            odd_cycles += 1
            continue
        signed = signed_problem(matching, triple_sources, circle_sources)
        if satisfiable(signed) or (use_cvc5 and check_cvc5(signed, "QF_UF") != "unsat"):
            raise ArithmeticError(f"No sign contradiction for {circle_sources}, {matching}, {counts}.")
        signed_cases += 1
    if use_cvc5 and check_cvc5(problem, "QF_LIA") != "unsat":
        raise ArithmeticError(f"Could not independently check exhaustion for {circle_sources}, {matching}.")
    return odd_cycles, signed_cases


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cvc5", action="store_true", help="cross-check exhaustion with cvc5")
    parser.add_argument("--one-ordinary", action="store_true",
                        help="check exactly one other circle")
    parser.add_argument("--witness-total", type=int, choices=(10, 11), default=10)
    parser.add_argument("--pasch-circles", type=int, choices=range(1, 5))
    args = parser.parse_args()
    pairs = missing_pairs(PASCH)
    profiles = ((1, 1, 1), (2, 1, 0), (2, 1, 1)) if args.witness_total == 10 else (
        (1, 0, 0), (1, 1, 0), (2, 0, 0), (1, 1, 1), (2, 1, 0), (2, 1, 1))
    for high in profiles:
        if args.pasch_circles is not None and sum(high) != args.pasch_circles:
            continue
        matchings = [matching for matching in MATCHINGS if len(matching) == 3 and
                     all(n != 2 or base in matching for base, n in zip(pairs, high))]
        cases = ordinary_orbits(high, matchings) if args.one_ordinary else ((m, None) for m in matchings)
        results = [check_profile(high, m, args.cvc5, ordinary, args.witness_total)
                   for m, ordinary in cases]
        print(f"{high}: {len(results)} cases, {sum(a for a, _ in results)} odd-cycle exclusions, "
              f"{sum(b for _, b in results)} signed exclusions.")


if __name__ == "__main__":
    main()
