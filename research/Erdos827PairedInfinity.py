"""Exact linear check for the chord directions of five antipodal pairs on xy=1."""
import argparse
from itertools import combinations, product

import z3

from Erdos827SevenMagnitudeCheck import check_cvc5


def direction_problem():
    magnitudes = range(5)
    logs = z3.Reals("s0 s1 s2 s3 s4")
    pairs = tuple(combinations(magnitudes, 2))
    angles = {pair: z3.Real("angle_%d_%d" % pair) for pair in pairs}
    axis = z3.Real("twice_direction")
    solver = z3.SolverFor("QF_LRA")
    solver.add(*(a < b for a, b in zip(logs, logs[1:])),
               logs[-1] - logs[0] == 1, axis >= 0, axis < 2)
    solver.add(*(z3.And(0 < a, a < 1) for a in angles.values()))
    for four in combinations(magnitudes, 4):
        solver.add(sum(logs[i] for i in four) != 0)

    for left, right in combinations(pairs, 2):
        u = sum(logs[i] for i in left)
        v = sum(logs[i] for i in right)
        a, b = angles[left], angles[right]
        solver.add((a > b) == (u < v), (a == b) == (u == v))
        solver.add((a + b > 1) == (u + v < 0), (a + b == 1) == (u + v == 0))

    for four in combinations(magnitudes, 4):
        # Fix the first anchor's sign using the global half-turn.
        for rest in product((-1, 1), repeat=3):
            sign = dict(zip(four, (1, *rest)))
            directions = [sign[i] * sign[j] * angles[i, j]
                          for i, j in combinations(four, 2)]
            solver.add(z3.Or(*(z3.Or(a == b, a + b == axis, a + b == axis - 2)
                               for a, b in combinations(directions, 2))))
    return solver


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cvc5", action="store_true", help="cross-check with cvc5")
    args = parser.parse_args()
    problem = direction_problem()
    result = check_cvc5(problem) if args.cvc5 else str(problem.check())
    if result != "unsat":
        raise ArithmeticError(f"Expected the directional counterexample to be impossible, got {result}.")
    print("Five paired magnitudes, all directions: unsat.")


if __name__ == "__main__":
    main()
