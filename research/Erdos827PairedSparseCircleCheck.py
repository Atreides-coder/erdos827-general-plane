"""Exclude eleven or fewer witnesses when old/new radius matches are sparse."""

import argparse
from itertools import combinations

import z3

from Erdos827SevenMagnitudeCheck import check_cvc5


PAIRS = tuple(map(frozenset, combinations(range(6), 2)))
TRIPLES = tuple(map(frozenset, combinations(range(6), 3)))
FOURS = tuple(map(frozenset, combinations(range(6), 4)))


def witness_problem(diagonal_pairs, bases, circle_count, capacities, *, propagate_radii=False):
    solver = z3.SolverFor("QF_LIA")
    counts = {triple: z3.Int(f"h{index}") for index, triple in enumerate(TRIPLES)}
    circles = []
    for base in bases:
        eligible = [four for four in FOURS if base <= four]
        for size in capacities:
            for windows in combinations(eligible, size):
                circles.append((base, windows, z3.Int(f"c{len(circles)}")))
    circle_variables = [value for _, _, value in circles]
    solver.add(*(count >= 0 for count in list(counts.values()) + circle_variables))
    solver.add(z3.Sum(list(counts.values())) + circle_count <= 11)
    solver.add(z3.Sum(circle_variables) == circle_count)
    by_base = {pair: z3.Sum([n for base, _, n in circles if base == pair]) for pair in PAIRS}
    two_subsets = {pair: z3.Sum([n for base, windows, n in circles if base == pair
                                and len(windows) == 2]) for pair in PAIRS}
    incidence_limit = 33 + circle_count * (max(capacities, default=3) - 3)

    for four in FOURS:
        available = {triple: count for triple, count in counts.items() if triple <= four}
        hyperbolas = z3.Sum(list(available.values()))
        circles_here = [(base, count) for base, windows, count in circles if four in windows]
        total = hyperbolas + z3.Sum([count for _, count in circles_here])
        solver.add(total >= 2, total <= incidence_limit - 28)
        if propagate_radii and sum(pair <= four for pair in diagonal_pairs) <= 1:
            for pair in PAIRS:
                opposite = four - pair
                if pair <= four and opposite not in diagonal_pairs:
                    solver.add(z3.Implies(z3.And(total == 2, hyperbolas == 2, two_subsets[pair] > 0),
                                          by_base[opposite] > 0))
        for label in four:
            if any(pair <= four - {label} for pair in diagonal_pairs):
                continue
            incident = z3.Sum([count for triple, count in available.items() if label in triple])
            circles_incident = z3.Sum([count for base, count in circles_here if label in base])
            # With two triple witnesses, fixing this label's sign must leave
            # two non-disjoint comparisons on each side. One fixed sign and
            # one free sign would leave only one comparison on one side.
            solver.add(z3.Implies(z3.And(total == 2, hyperbolas == 2), incident != 1))
            solver.add(z3.Implies(z3.And(total == 2, hyperbolas == 1, circles_incident == 1),
                                  incident == 1))
    return solver


def base_types(diagonals):
    matched = set().union(*diagonals)
    seen = set()
    for pair in PAIRS:
        # Up to permutations of matching edges, swaps within each edge,
        # and permutations of the unmatched labels.
        kind = (pair in diagonals, len(pair & matched))
        if kind not in seen:
            seen.add(kind)
            yield pair


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cvc5", action="store_true", help="cross-check with cvc5")
    args = parser.parse_args()
    matching = (frozenset({0, 1}), frozenset({2, 3}), frozenset({4, 5}))
    cases = [(matching[:size], (), 0, ()) for size in range(4)]
    cases.append(((), (frozenset({0, 1}),), 1, range(1, 5)))
    for size in range(1, 4):
        diagonals = matching[:size]
        cases.extend((diagonals, (base,), 1, range(1, 4)) for base in base_types(diagonals))
    if len(cases) != 14:
        raise ArithmeticError("Unexpected number of matching and base types.")
    for diagonals, bases, count, capacities in cases:
        problem = witness_problem(diagonals, bases, count, capacities)
        result = check_cvc5(problem, "QF_LIA") if args.cvc5 else str(problem.check())
        if result != "unsat":
            raise ArithmeticError(f"Expected no solution for {(diagonals, bases, capacities)}: {result}")
    print(f"At most eleven witnesses excluded in all {len(cases)} cases.")
    for size in range(4):
        for count, capacities in [(2, (1, 2)), (3, (2,))]:
            problem = witness_problem(matching[:size], PAIRS, count, capacities, propagate_radii=True)
            result = check_cvc5(problem, "QF_LIA") if args.cvc5 else str(problem.check())
            if result != "unsat":
                raise ArithmeticError(f"Expected no solution with {size} diagonal pairs and {count} circles.")
    print("At most eleven witnesses excluded when all old radius classes have at most two triangles.")


if __name__ == "__main__":
    main()
