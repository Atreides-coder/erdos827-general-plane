"""Verify uniqueness of the four-triangle radius class on six hyperbola magnitudes."""

import argparse
from itertools import combinations

import z3

from Erdos827EightMagnitudeOrderCheck import order_check
from Erdos827SevenMagnitudeCheck import check_cvc5, linear_problem


def pasch_systems():
    triples = tuple(combinations(range(6), 3))
    return [system for system in combinations(triples, 4)
            if all(len(set(a) & set(b)) == 1 for a, b in combinations(system, 2))]


def radius_score(triangle):
    return sum(z3.Real(f"w{i}{j}") for i, j in combinations(triangle, 2))


def check_templates(systems):
    first = ((0, 1, 2), (0, 4, 5), (1, 3, 5), (2, 3, 4))
    second = ((0, 1, 4), (0, 2, 5), (1, 3, 5), (2, 3, 4))
    expected = {first, second}
    for system in (first, second):
        expected.add(tuple(sorted(tuple(5 - i for i in reversed(triangle)) for triangle in system)))
    possible = set()
    count = 0
    for system in systems:
        _, masks = order_check(6, [frozenset(system)])
        if masks:
            possible.add(system)
            count += len(masks)
    if possible != expected or count != 6:
        raise ArithmeticError("Unexpected ordered Pasch templates.")
    print("The order comparisons leave two Pasch templates up to reversing the order.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cvc5", action="store_true", help="cross-check with cvc5")
    args = parser.parse_args()
    total, masks = order_check(6)
    systems = pasch_systems()
    if (total, len(masks), len(systems)) != (32, 12, 30):
        raise ArithmeticError("Unexpected six-magnitude order or Pasch enumeration.")
    check_templates(systems)

    equalities = [z3.And(*(radius_score(system[0]) == radius_score(triangle)
                           for triangle in system[1:])) for system in systems]
    for mask in masks:
        problem = linear_problem(mask, count=6)
        problem.add(sum(z3.If(eq, z3.RealVal(1), z3.RealVal(0)) for eq in equalities) >= 2)
        result = check_cvc5(problem) if args.cvc5 else str(problem.check())
        if result != "unsat":
            raise ArithmeticError(f"Two Pasch classes at sign pattern {mask}: {result}.")
    print(f"Two Pasch systems excluded in all {len(masks)} surviving sign patterns.")


if __name__ == "__main__":
    main()
