"""Necessary order and angle conditions for large saturation components.

For twelve points, choose a hull vertex of the specified component as 0
and number the other rays counterclockwise. Only the 55 triangles through
0 are used. The 11-line lemma gives the minimum deficient degree.

Requires python-sat. Run with --dimacs file.cnf --proof file.drat to
produce input and proof for drat-trim. The default bound is 27.
"""

import argparse
from itertools import combinations
from pathlib import Path

from pysat.card import CardEnc, EncType
from pysat.formula import CNF, IDPool
from pysat.solvers import Solver


def radial_constraints(budget):
    """Use projected triple signs and shared unary counting circuits."""
    if not 24 <= budget <= 36:
        raise ValueError("The supported deficit range is 24 through 36")
    vertices = range(12)
    rays = range(1, 12)
    pool = IDPool()
    formula = CNF()

    def cardinality(literals, bound, encoder=CardEnc.atmost):
        formula.extend(encoder(
            lits=literals, bound=bound, vpool=pool, encoding=EncType.seqcounter
        ).clauses)

    def levels(literals):
        """Output bit k (zero-based) means at least k+1 inputs hold."""
        previous = []
        for literal in literals:
            current = [pool.id() for _ in range(len(previous) + 1)]
            for k, result in enumerate(current):
                # result iff previous[k] or (literal and previous[k-1]).
                # The two off-range thresholds are false and true respectively.
                if k > 0:
                    formula.append([-result, previous[k - 1]])
                    formula.append([-previous[k - 1], -literal, result])
                else:
                    formula.append([-literal, result])
                if k < len(previous):
                    formula.append([result, -previous[k]])
                    formula.append([-result, previous[k], literal])
                else:
                    formula.append([-result, literal])
            previous = current
        return previous

    def orientation(*triple):
        # Always the orientation in INCREASING label order.
        return pool.id(tuple(sorted(triple)))

    # In an open half-plane with first coordinate x positive, projection
    # (x,y) -> (y/x,1/x) preserves triple signs and sorts the abscissas.
    # Along the four lexicographic triples the sign changes at most once.
    for four in combinations(rays, 4):
        signs = [orientation(*triple) for triple in combinations(four, 3)]
        for a, b, c in combinations(signs, 3):
            formula.extend([[-a, b, -c], [a, -b, c]])
    return formula, pool, cardinality, levels, orientation


def connected_formula(budget):
    """Every general-position set with connected saturated edges and D <= budget
    gives an assignment. A satisfying assignment need not be realizable.
    """
    formula, pool, cardinality, levels, orientation = radial_constraints(budget)
    vertices = range(12)
    rays = range(1, 12)

    def deficient(i, j):
        return pool.id(("deficient", min(i, j), max(i, j)))

    def excess(i, j):
        return [pool.id(("excess", min(i, j), max(i, j), k)) for k in range(3)]

    def cost(i, j):
        # Connectedness excludes deficit one. The two copies count its
        # minimum positive value two, then excess adds units 3,4,5.
        indicator = deficient(i, j)
        return [indicator, indicator, *excess(i, j)]

    all_costs = []
    slack = []
    for i, j in combinations(vertices, 2):
        units = cost(i, j)
        formula.extend([[-b, a] for a, b in zip(units[1:], units[2:])])
        all_costs.extend(units)
        slack.extend(excess(i, j))
    for i in vertices:
        degree = levels([deficient(i, j) for j in vertices if j != i])
        formula.append([degree[1]])
        slack.extend(degree[2:])
        # If there are just two deficient edges at i, their deficits
        # agree by the even number of degree-one vertices in every color.
        for k in range(3):
            for j in vertices:
                if j != i:
                    others = [excess(i, u)[k] for u in vertices if u not in (i, j)]
                    formula.append([degree[2], -excess(i, j)[k], *others])
    cardinality(slack, budget - 24)
    cardinality([deficient(i, j) for i, j in combinations(vertices, 2)], budget // 2)
    cardinality(all_costs, budget)

    # Every vertex costs at least four. At least three are on the hull.
    # No one incident deficit exceeds the sum of the others (color parity).
    pivot_cost = 4 + (2 * budget - 48) // 3
    pivot_max = min(4, pivot_cost // 2 - 1)
    values = range(-pivot_max, pivot_max + 1)

    def angle(i, t):
        return pool.id(("angle", i, t))

    for i in rays:
        cardinality([angle(i, t) for t in values], 1, CardEnc.equals)
        for t in values:
            if t:
                formula.append([-angle(i, t), cost(0, i)[abs(t)]])
        formula.append([deficient(0, i), angle(i, 0)])

    # Reflection reverses the ray order and negates each oriented angle
    # defect. Choose the sign of ell_01 + ell_0,11 to be nonnegative.
    for t in values:
        for u in values:
            if t + u < 0:
                formula.append([-angle(1, t), -angle(11, u)])
    cardinality([v for i in rays for v in cost(0, i)], pivot_cost)

    for i, j in combinations(rays, 2):
        # 0ijk is nonconvex iff the sorted nonzero triple turns clockwise.
        count = levels([-orientation(i, j, k) for k in rays if k not in (i, j)])
        for t in values:
            for u in values:
                condition = [-angle(i, t), -angle(j, u)]
                target = 5 + t - u
                # ell_ij = N_0ij - target. With deficit d_ij it has
                # absolute value at most max(0, d_ij - 1).
                for radius, escape in enumerate([*cost(i, j)[1:], None]):
                    clause = condition + ([escape] if escape else [])
                    low, high = target - radius, target + radius
                    if low > 9 or high < 0:
                        formula.append(clause)
                        continue
                    if low > 0:
                        formula.append([*clause, count[low - 1]])
                    if high < 9:
                        formula.append([*clause, -count[high]])
    return formula


def ten_point_component_formula(budget):
    """Allow both 10+2 and 10+1+1. The hull has at least one point in the ten."""
    formula, pool, cardinality, levels, orientation = radial_constraints(budget)
    vertices = range(12)
    rays = range(1, 12)
    outside = {i: pool.id(("outside", i)) for i in vertices}
    formula.append([-outside[0]])
    cardinality([outside[i] for i in rays], 2, CardEnc.equals)
    # Reversal sends each nonzero index i to 12-i.
    for i, j in combinations(rays, 2):
        if i + j > 12:
            formula.append([-outside[i], -outside[j]])

    def cost(i, j):
        return [pool.id(("d", min(i, j), max(i, j), k)) for k in range(1, 6)]

    extras = []
    for i, j in combinations(vertices, 2):
        units = cost(i, j)
        formula.extend([[-b, a] for a, b in zip(units, units[1:])])
        x, y = outside[i], outside[j]
        formula.append([-x, y, units[0]])
        formula.append([x, -y, units[0]])
        formula.append([x, y, -units[0], units[1]])
        noncross = pool.id()
        formula.append([x, y, -units[0], noncross])
        formula.append([-x, -y, -units[0], noncross])
        extras.extend([noncross, *units[1:]])
    # Each of the 20 crossing edges spends one unit. Every other
    # deficient edge costs at least two except possibly the outside pair.
    cardinality(extras, budget - 20)
    cardinality([cost(i, j)[1] for i, j in combinations(vertices, 2)], budget - 20)
    cardinality([cost(i, j)[0] for i, j in combinations(vertices, 2)],
                20 + (budget - 20) // 2 + 1)
    for i in vertices:
        degree = levels([cost(i, j)[0] for j in vertices if j != i])
        for j in vertices:
            if j == i:
                continue
            for k in range(1, 5):
                others = [cost(i, u)[k] for u in vertices if u not in (i, j)]
                formula.append([degree[2], -cost(i, j)[k], *others])

    # p_i = floor(ell_0i). Interior labels have zero fractional part.
    values = range(-5, 5)

    def angle(i, t):
        return pool.id(("angle", i, t))

    for i in rays:
        cardinality([angle(i, t) for t in values], 1, CardEnc.equals)
        for t in values:
            if t > 0:
                formula.append([-angle(i, t), cost(0, i)[t]])
            elif t < 0:
                formula.append([-angle(i, t), cost(0, i)[-t - 1]])
                formula.append([-angle(i, t), outside[i]]
                               + ([cost(0, i)[-t]] if t > -5 else []))

    for i in rays:
        formula.append([outside[i], cost(0, i)[1], angle(i, 0)])
        formula.append([cost(0, i)[1], angle(i, 0), angle(i, -1)])
    for i, j in combinations(rays, 2):
        count = levels([-orientation(i, j, k) for k in rays if k not in (i, j)])
        # Redundant propagation when both pivot edges are saturated.
        for r in range(1, 5):
            trigger = [cost(i, j)[r], cost(0, i)[1], cost(0, j)[1], outside[i], outside[j]]
            formula.append(trigger + [count[5 - r]])
            formula.append(trigger + [-count[5 + r - 1]])
        for t in values:
            for u in values:
                base = [-angle(i, t), -angle(j, u)]
                target = 5 + t - u
                # a = N - target, ell_ij = a + frac_j - frac_i.
                # d >= |a|. For a > 0 and frac_i=0 or a < 0 and
                # frac_j=0, the strict angular bound costs one more.
                for distance in range(1, 7):
                    low, high = target - distance, target + distance
                    tests = ((-count[low] if 0 <= low < 9 else None, j),
                             (count[high - 1] if 1 <= high <= 9 else None, i))
                    for test, side in tests:
                        if (side == j and low < 0) or (side == i and high > 9):
                            continue
                        clause = base + ([-test] if test else [])
                        formula.append(clause + ([cost(i, j)[distance - 1]] if distance <= 5 else []))
                        if distance <= 5:
                            formula.append(clause + [outside[side]]
                                           + ([cost(i, j)[distance]] if distance < 5 else []))
    return formula


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--budget", type=int, default=27)
    parser.add_argument("--component", type=int, choices=(10, 12), default=12)
    parser.add_argument("--dimacs", type=Path)
    parser.add_argument("--proof", type=Path)
    args = parser.parse_args()
    build = connected_formula if args.component == 12 else ten_point_component_formula
    formula = build(args.budget)
    print(f"D <= {args.budget}: {formula.nv} variables, {len(formula.clauses)} clauses",
          flush=True)
    if args.dimacs:
        formula.to_file(str(args.dimacs))
    with Solver(name="cadical195", bootstrap_with=formula, with_proof=bool(args.proof)) as solver:
        if solver.solve():
            print("SAT in the relaxed model. No geometric realization asserted.")
            return
        print("UNSAT", flush=True)
        if args.proof:
            with args.proof.open("w", encoding="ascii") as proof:
                for line in solver.get_proof():
                    proof.write(line + "\n")


if __name__ == "__main__":
    main()
