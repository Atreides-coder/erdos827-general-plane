"""Certify the square-class basis graph bound for Erdős #827.

Requires python-sat. The optional DIMACS and DRAT files can be checked
with drat-trim bound.cnf bound.drat.
"""

import argparse
from itertools import combinations
from pathlib import Path


def bound_formula():
    from pysat.card import CardEnc, EncType
    from pysat.formula import CNF

    points = tuple(range(12))
    edges = {edge: index for index, edge in enumerate(combinations(points, 2), 1)}

    def edge(a, b):
        return edges[min(a, b), max(a, b)]

    def splits(four):
        a, b, c, d = four
        return (((a, b), (c, d)), ((a, c), (b, d)), ((a, d), (b, c)))

    formula = CNF()
    for four in combinations(points, 4):
        formula.append([-edge(a, b) for a, b in combinations(four, 2)])
        outside = [point for point in points if point not in four]
        for u, v in combinations(outside, 2):
            spokes = [-edge(center, point) for center in (u, v) for point in four]
            for left, right in splits(four):
                formula.append(spokes + [-edge(*left), -edge(*right)])
        for center in outside:
            spokes = [-edge(center, point) for point in four]
            for left, right in splits(four):
                formula.append(spokes + [-edge(a, b) for a in left for b in right])

    # More than 36 edges force a triangle by Mantel's theorem.
    # Relabel it as 0,1,2, then sort the remaining neighbor masks.
    formula.extend([[edge(0, 1)], [edge(0, 2)], [edge(1, 2)]])
    for a, b in zip(range(3, 12), range(4, 12)):
        for mask_a in range(8):
            for mask_b in range(mask_a):
                clause = []
                for point, mask in ((a, mask_a), (b, mask_b)):
                    for neighbor in range(3):
                        literal = edge(point, neighbor)
                        clause.append(-literal if mask & (1 << neighbor) else literal)
                formula.append(clause)

    minimum = CardEnc.atleast(
        lits=list(edges.values()), bound=38, encoding=EncType.seqcounter
    )
    formula.extend(minimum.clauses)
    return formula


def main():
    from pysat.solvers import Solver

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dimacs", type=Path)
    parser.add_argument("--proof", type=Path)
    args = parser.parse_args()

    formula = bound_formula()
    print(f"{formula.nv} variables, {len(formula.clauses)} clauses", flush=True)
    if args.dimacs:
        formula.to_file(args.dimacs)

    with Solver(
        name="cadical195", bootstrap_with=formula.clauses, with_proof=args.proof is not None
    ) as solver:
        if solver.solve():
            raise AssertionError("Found a permitted graph with at least 38 edges")
        print("UNSAT")
        if args.proof:
            with args.proof.open("w", encoding="ascii") as proof_file:
                for line in solver.get_proof():
                    proof_file.write(line + "\n")


if __name__ == "__main__":
    main()
