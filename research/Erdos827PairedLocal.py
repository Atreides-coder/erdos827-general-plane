"""Exact linear check that five paired magnitudes have at most three radius ties."""
import argparse
from itertools import combinations, combinations_with_replacement

import z3

from Erdos827SevenMagnitudeCheck import check_cvc5, linear_problem


def excess_ties():
    problem = linear_problem(None, count=5)
    indices = range(5)
    logs = z3.Reals("s0 s1 s2 s3 s4")
    for four in combinations_with_replacement(indices, 4):
        if max(four.count(i) for i in four) <= 2:
            problem.add(sum(logs[i] for i in four) != 0)

    def score(triangle):
        return sum(z3.Real(f"w{i}{j}") for i, j in combinations(triangle, 2))

    ties = [score(a) == score(b) for a, b in combinations(combinations(indices, 3), 2)
            if len(set(a) & set(b)) == 1]
    one, zero = z3.RealVal(1), z3.RealVal(0)
    problem.add(sum(z3.If(tie, one, zero) for tie in ties) >= 4)
    return problem


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cvc5", action="store_true", help="cross-check with cvc5")
    args = parser.parse_args()
    problem = excess_ties()
    result = check_cvc5(problem) if args.cvc5 else str(problem.check())
    if result != "unsat":
        raise ArithmeticError(f"Expected four ties to be impossible, got {result}.")
    print("Five paired magnitudes with at least four radius ties: unsat.")


if __name__ == "__main__":
    main()
