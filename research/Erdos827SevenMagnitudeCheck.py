"""Certify the sharp seven-magnitude upper bound for the rectangular hyperbola.

The input variables in the final relaxation are real numbers, all coefficients
are integers, and every constraint is Boolean or linear. See the accompanying
proof for the geometry that implies the constraints. The first combinatorial
stage is implemented in Erdos827EightMagnitudeOrderCheck.py.

Run with Python 3 and z3-solver. Pass --cvc5 to check the same linear problem
with cvc5 instead (both Python packages are then required).
"""

import argparse
from itertools import combinations, combinations_with_replacement

import z3

from Erdos827EightMagnitudeOrderCheck import order_check


def linear_problem(mask, count=7, *, zero_quads=(), local_at=None):
    indices = range(count)
    logs = z3.Reals(" ".join(f"s{i}" for i in indices))
    solver = z3.SolverFor("QF_LRA")
    solver.add(*(logs[i] < logs[i + 1] for i in range(count - 1)))
    # Only the signs of homogeneous linear forms in the logs are used.
    solver.add(logs[-1] - logs[0] == 1)
    quads = list(combinations(indices, 4))
    for bit, quad in enumerate(quads):
        total = sum(logs[i] for i in quad)
        if bit in zero_quads:
            solver.add(total == 0)
        elif mask is None:
            solver.add(total != 0)
        else:
            solver.add(total > 0 if mask & (1 << bit) else total < 0)

    pairs = list(combinations_with_replacement(indices, 2))
    weights = {p: z3.Real("w%d%d" % p) for p in pairs}

    def weight(i, j):
        return weights[tuple(sorted((i, j)))]

    def score(i, j, k):
        return weight(i, j) + weight(j, k) + weight(k, i)

    # W_ij = log cosh((s_i+s_j)/2) is even in the pair sum and strictly
    # increasing in its absolute value. Express the square comparison by signs.
    for (i, j), (k, l) in combinations(pairs, 2):
        diff = logs[i] + logs[j] - logs[k] - logs[l]
        total = logs[i] + logs[j] + logs[k] + logs[l]
        same_sign = z3.Or(z3.And(diff > 0, total > 0), z3.And(diff < 0, total < 0))
        solver.add((weight(i, j) > weight(k, l)) == same_sign,
                   (weight(i, j) == weight(k, l)) == z3.Or(diff == 0, total == 0))

    # The mixed difference of W is positive by strict convexity of log cosh.
    for i, j in combinations(indices, 2):
        for k, l in combinations(indices, 2):
            solver.add(weight(i, k) + weight(j, l) > weight(i, l) + weight(j, k))

    for u, v in combinations(indices, 2):
        for i, j in pairs:
            delta = score(v, i, j) - score(u, i, j)
            total = logs[v] + logs[u] + logs[i] + logs[j]
            solver.add((total > 0) == (delta > 0), (total == 0) == (delta == 0))

    # If this five-set is bad, select one of its one-common-vertex equalities.
    # Every such equality forces comparisons at each of the other apexes.
    for five in combinations(indices, 5):
        if any(set(quads[j]).issubset(five) for j in zero_quads):
            continue
        choices = []
        local_ties = []
        for apex in five:
            i, j, k, l = [v for v in five if v != apex]
            for a, b, c, d in [(i, j, k, l), (i, k, j, l), (i, l, j, k)]:
                equal = score(apex, a, b) == score(apex, c, d)
                slope = logs[a] + logs[b] - logs[c] - logs[d]
                choices.append(equal)
                local_ties.append((apex, (a, b), (c, d), equal))
                for m in indices:
                    if m == apex:
                        continue
                    delta = score(m, a, b) - score(m, c, d)
                    positive = slope > 0 if m > apex else slope < 0
                    solver.add(z3.Implies(equal, z3.And(slope != 0, (delta > 0) == positive,
                                                         delta != 0)))
        solver.add(z3.Or(*choices))
        if local_at in five:
            solver.add(local_cover(logs, local_at, local_ties))
    return solver


def local_cover(logs, new_index, ties):
    """Necessary normal-derivative cover for off-curve points tending to the curve."""
    t = logs[new_index]

    def pair_exceptions(pair):
        u, v = (logs[i] for i in pair)
        return z3.Or(2 * t + u + v == 0, t + 2 * u + v == 0, t + u + 2 * v == 0)

    capacities = []
    for apex, first, second, equal in ties:
        if apex == new_index:
            doubled = z3.And(pair_exceptions(first), pair_exceptions(second))
        else:
            incident = first if new_index in first else second
            partner = incident[1] if incident[0] == new_index else incident[0]
            doubled = pair_exceptions((apex, partner))
        capacities.append(z3.If(equal, z3.If(doubled, z3.RealVal(2), z3.RealVal(1)),
                                z3.RealVal(0)))
    return sum(capacities) >= 4


def check_cvc5(problem, logic="QF_LRA"):
    import cvc5

    # A solved Z3 tactic can serialize model-conversion directives in sexpr().
    # Simplifying the assertions also removes empty and unary SMT-LIB sums.
    replay = z3.Solver()
    replay.add(*(z3.simplify(assertion) for assertion in problem.assertions()))
    solver = cvc5.Solver()
    parser = cvc5.InputParser(solver)
    parser.setStringInput(cvc5.InputLanguage.SMT_LIB_2_6,
                          f"(set-logic {logic})\n" + replay.sexpr(), "radius constraints")
    while True:
        command = parser.nextCommand()
        if command.isNull():
            break
        reply = command.invoke(solver, parser.getSymbolManager())
        if reply.strip():
            raise RuntimeError(reply)
    return str(solver.checkSat())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cvc5", action="store_true")
    args = parser.parse_args()
    total, masks = order_check(7)
    if (total, len(masks)) != (352, 10):
        raise ArithmeticError(f"Unexpected order stage: {total} chambers, {len(masks)} left")
    print(f"Order stage: {total} chambers; {len(masks)} survive.", flush=True)
    for mask in masks:
        problem = linear_problem(mask)
        result = check_cvc5(problem) if args.cvc5 else str(problem.check())
        print(mask, result, flush=True)
        if result != "unsat":
            raise ArithmeticError(f"No exclusion for {mask}: {result}")


if __name__ == "__main__":
    main()
