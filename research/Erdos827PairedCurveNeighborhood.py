"""Exact rational certificates for excluding bad extensions near the full curve."""

import argparse
from itertools import combinations_with_replacement

import z3

from Erdos827EightMagnitudeOrderCheck import order_check
from Erdos827SevenMagnitudeCheck import check_cvc5, linear_problem


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cvc5", action="store_true", help="cross-check with cvc5")
    args = parser.parse_args()

    total, cases = order_check(7, zero_extension=True)
    if (total, len(cases)) != (2920, 181):
        raise ArithmeticError(f"Unexpected order stage: {total} cases, {len(cases)} left.")
    print(f"Order stage: {total} cases; {len(cases)} survive.", flush=True)
    logs = z3.Reals("s0 s1 s2 s3 s4 s5 s6")
    for number, (new_index, mask, zeros) in enumerate(cases, 1):
        problem = linear_problem(mask, zero_quads=zeros, local_at=new_index)
        old = [i for i in range(7) if i != new_index]
        for four in combinations_with_replacement(old, 4):
            if max(four.count(i) for i in four) <= 2:
                problem.add(sum(logs[i] for i in four) != 0)
        result = check_cvc5(problem) if args.cvc5 else str(problem.check())
        if result != "unsat":
            raise ArithmeticError(f"Case {(new_index, mask, zeros)} returned {result}.")
        if number % 25 == 0:
            print(f"{number}/{len(cases)} checked.", flush=True)
    print(f"All {len(cases)} local extension cases are unsatisfiable.")


if __name__ == "__main__":
    main()
