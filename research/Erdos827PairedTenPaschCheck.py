"""Check ten supporting curves with a prescribed number of Pasch-radius circles."""

import argparse
from itertools import combinations, product

import z3

from Erdos827EightMagnitudeOrderCheck import order_check
from Erdos827PairedNineWitnessCheck import FIRST_PASCH, MATCHINGS, PAIRS, SECOND_PASCH, TRIPLES
from Erdos827PairedNineWitnessCheck import four_sets_for_circle, missing_pairs, opposite_signs
from Erdos827PairedPaschCheck import radius_score
from Erdos827PairedTenWitnessCheck import TRIPLE_CLASSES, enforce_windows, exact_radius_class
from Erdos827PairedTenWitnessCheck import old_problem, satisfiable, signed_problem, witness_sources
from Erdos827SevenMagnitudeCheck import check_cvc5


def low_radius_options(pasch, problem, scores, number_high):
    pairs = [pair for pair in combinations(TRIPLES, 2) if len(set(pair[0]) & set(pair[1])) <= 1]
    singles = [(tri,) for tri in TRIPLES] if number_high >= 2 else []
    return [cls for cls in singles + pairs + list(TRIPLE_CLASSES)
            if not set(cls) & set(pasch) and satisfiable(problem, exact_radius_class(scores, cls))]


def high_profiles(pasch, matching, number_high):
    for multiplicities in product(range(3), repeat=3):
        if sum(multiplicities) != number_high or multiplicities.count(2) > 1:
            continue
        if all(n != 2 or base in matching for base, n in zip(missing_pairs(pasch), multiplicities)):
            yield multiplicities


def unsigned_problem(old, scores, pasch, radius_options, matching, high, circle_total=None,
                     association_deficit=None):
    problem = z3.SolverFor("QF_LIRA")
    problem.add(*old.assertions())
    number_high = sum(high)
    triples = {tri: z3.Int(f"triple_{i}") for i, tri in enumerate(TRIPLES)}
    circles = {}
    for cls in radius_options:
        occurrences = []
        for base in PAIRS:
            intersections = [len(set(base) & set(tri)) for tri in cls]
            if max(intersections) < 2 and sum(intersections) >= max(1, 3 - number_high):
                count = z3.Int(f"circle_{len(circles)}")
                circles[base, cls] = count
                problem.add(count <= (2 if base in matching else 1))
                occurrences.append(count)
        if occurrences:
            problem.add(z3.Implies(z3.Sum(occurrences) > 0, exact_radius_class(scores, cls)))

    variables = list(triples.values()) + list(circles.values())
    problem.add(*(count >= 0 for count in variables))
    problem.add(z3.Sum(variables) == 10 - number_high)
    if circle_total is not None:
        problem.add(z3.Sum(list(circles.values())) == circle_total - number_high)
        if circle_total == 10:
            problem.add(*(count == 0 for count in triples.values()))
    if number_high >= 3:
        problem.add(z3.Sum(list(circles.values())) >= 2)
        problem.add(z3.Sum([count for key, count in circles.items()
                            if len(four_sets_for_circle(*key)) >= 2]) >= 1)
    deficit = [(3 - len(four_sets_for_circle(*key))) * count for key, count in circles.items()
               if len(four_sets_for_circle(*key)) < 3]
    problem.add(z3.Sum(deficit) <= number_high)
    if association_deficit is not None:
        problem.add(z3.Sum(deficit) == association_deficit)
    for base, multiplicity in zip(missing_pairs(pasch), high):
        if multiplicity:
            circles[base, pasch] = z3.IntVal(multiplicity)
    enforce_windows(problem, triples, circles, matching, max_witnesses=2 + number_high)
    return problem, triples, circles, variables


def check_configuration(old, scores, pasch, radius_options, matching, high, use_cvc5,
                        circle_total=None, association_deficit=None):
    problem, triples, circles, variables = unsigned_problem(old, scores, pasch, radius_options,
                                                             matching, high, circle_total,
                                                             association_deficit)
    odd_cycles = signed_cases = 0
    while satisfiable(problem):
        model = problem.model()
        counts = {v: model.eval(v, model_completion=True).as_long() for v in variables}
        problem.add(z3.Or(*(v != count for v, count in counts.items())))
        triple_sources = [t for t, var in triples.items() for _ in range(counts[var])]
        circle_sources = [key for key, var in circles.items()
                          for _ in range(var.as_long() if z3.is_int_value(var) else counts[var])]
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
    parser.add_argument("--pasch-circles", type=int, choices=(1, 2, 3, 4), default=1)
    parser.add_argument("--circle-total", type=int, choices=range(1, 11),
                        help="restrict the total number of circular witnesses")
    parser.add_argument("--association-deficit", type=int, choices=range(5),
                        help="restrict the incidence deficit from the ordinary circles")
    parser.add_argument("--order", type=int, choices=(32736, 32752, 32760), action="append",
                        help="check only the specified representative order pattern")
    parser.add_argument("--cvc5", action="store_true", help="cross-check the signed cases with cvc5")
    args = parser.parse_args()
    scores = {tri: radius_score(tri) for tri in TRIPLES}
    matchings = [m for m in MATCHINGS if len(m) == 3]
    for pasch in (FIRST_PASCH, SECOND_PASCH):
        for mask in order_check(6, [frozenset(pasch)])[1]:
            if args.order and mask not in args.order:
                continue
            old = old_problem(mask)
            old.add(exact_radius_class(scores, pasch))
            allowed = low_radius_options(pasch, old, scores, args.pasch_circles)
            cases = [check_configuration(old, scores, pasch, allowed, m, high, args.cvc5,
                                          args.circle_total, args.association_deficit)
                     for m in matchings for high in high_profiles(pasch, m, args.pasch_circles)]
            print(f"Order {mask}: {len(cases)} problems, {sum(n for n, _ in cases)} odd cycles, "
                  f"{sum(n for _, n in cases)} signed cases excluded.", flush=True)
    restriction = "" if args.circle_total is None else f" and {args.circle_total} circles in total"
    if args.association_deficit is not None:
        restriction += f" and incidence deficit {args.association_deficit}"
    print(f"Ten curves with {args.pasch_circles} Pasch-radius circles{restriction} "
          "excluded in the checked orders.")


if __name__ == "__main__":
    main()
