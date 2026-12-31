"""Angle obstruction for a saturated component of size eight or nine.

Use python-sat. The default small side has four points, leaving no
additional deficit at a total of 32. Optional DIMACS and DRAT files can
be checked independently by drat-trim.
"""

import argparse
from itertools import combinations
from pathlib import Path

from pysat.card import CardEnc, EncType
from pysat.formula import CNF, IDPool
from pysat.solvers import Solver


def split_formula(small_side):
    points = range(12)
    pool = IDPool()
    formula = CNF()

    def cardinality(literals, bound, encoder):
        return encoder(lits=literals, bound=bound, vpool=pool, encoding=EncType.seqcounter).clauses

    def xor(a, b):
        result = pool.id()
        formula.extend([
            [a, b, -result], [-a, -b, -result],
            [-a, b, result], [a, -b, result],
        ])
        return result

    # Point 0 is an arbitrary hull vertex. Order the remaining rays at 0
    # counterclockwise in an open half-plane. Projecting (x,y) to (y/x,1/x)
    # with x > 0 preserves the signs of triples and orders the abscissas.
    for i, j in combinations(range(1, 12), 2):
        formula.append([pool.id((0, i, j))])
    nonconvex = {}
    for four in combinations(points, 4):
        signs = [pool.id(triple) for triple in combinations(four, 3)]
        a, b, c, d = signs
        nonconvex[four] = xor(xor(a, b), xor(c, d))
        if 0 not in four:
            for u, v, w in combinations(signs, 3):
                formula.extend([[-u, v, -w], [u, -v, w]])

    small = [pool.id() for _ in points]
    formula.extend(cardinality(small, small_side, CardEnc.equals))
    excess = 32 - small_side * (12 - small_side)
    extra = {}
    if excess:
        # Charge one mandatory unit per crossing edge. Within the large
        # connected component a positive deficit must be at least two.
        for i, j in combinations(points, 2):
            units = [pool.id() for _ in range(5)]
            extra[i, j] = units
            formula.extend([[-v, u] for u, v in zip(units, units[1:])])
            formula.append([small[i], small[j], -units[0], units[1]])
        formula.extend(cardinality(
            [unit for units in extra.values() for unit in units], excess, CardEnc.atmost
        ))

    for triple in combinations(points, 3):
        obs = [nonconvex[tuple(sorted((*triple, other)))] for other in points
               if other not in triple]
        if not excess:
            formula.extend(cardinality(obs, 4, CardEnc.atleast))
            formula.extend(cardinality(obs, 6, CardEnc.atmost))
            for clause in cardinality(obs, 5, CardEnc.equals):
                for sign in (1, -1):
                    formula.append([sign * small[i] for i in triple] + clause)
            continue

        mixed = pool.id()
        formula.append([-mixed] + [small[i] for i in triple])
        formula.append([-mixed] + [-small[i] for i in triple])
        units = [u for edge in combinations(triple, 2) for u in extra[edge]]
        positive_unmixed = pool.id()
        formula.append([-positive_unmixed, -mixed])
        for unit in units:
            formula.append([mixed, -unit, positive_unmixed])
        # For N nonconvex extensions, |N-5| <= max(0, d_T-1).
        # A mixed triple has d_T = 2 + sum(units), an unmixed triple
        # has d_T = sum(units). The implications suffice in a relaxation.
        slack = units + [mixed, -positive_unmixed]
        formula.extend(cardinality(obs + slack, 6, CardEnc.atleast))
        formula.extend(cardinality([-o for o in obs] + slack, 5, CardEnc.atleast))
    return formula


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--small-side", type=int, choices=(3, 4), default=4)
    parser.add_argument("--dimacs", type=Path)
    parser.add_argument("--proof", type=Path)
    args = parser.parse_args()
    formula = split_formula(args.small_side)
    print(f"{formula.nv} variables, {len(formula.clauses)} clauses", flush=True)
    if args.dimacs:
        formula.to_file(str(args.dimacs))
    with Solver(name="cadical195", bootstrap_with=formula, with_proof=bool(args.proof)) as solver:
        if solver.solve():
            print("SAT in the relaxed model. No real realization asserted.")
            return
        print("UNSAT", flush=True)
        if args.proof:
            with args.proof.open("w", encoding="ascii") as stream:
                for line in solver.get_proof():
                    stream.write(line + "\n")


if __name__ == "__main__":
    main()
