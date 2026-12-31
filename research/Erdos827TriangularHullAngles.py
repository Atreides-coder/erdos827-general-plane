"""Verify the angle-deficit obstruction for a triangular thirteen-point hull.

The geometric reduction to a quadrilateral inner hull with six or seven
visibility incidences is in Erdos827-平面四点固定后的维数归约.md.
Requires python-sat. The optional DIMACS and DRAT outputs can be passed to
an independent proof checker.
"""

import argparse
from itertools import combinations
from pathlib import Path


POINTS = (
    (0, 0), (100, 0), (0, 100), (8, 74), (7, 91), (78, 13), (45, 1),
    (56, 30), (51, 15), (57, 19), (28, 42), (58, 23), (35, 38),
)


def check_integer_sample():
    def signed_area(a, b, c):
        p, q, r = (POINTS[i] for i in (a, b, c))
        return (q[0] - p[0]) * (r[1] - p[1]) - (q[1] - p[1]) * (r[0] - p[0])

    observations = {
        (0, 1, 2): tuple(range(3, 13)),
        (3, 4, 6): (0,),
        (7, 8, 10): (12,),
    }
    used_edges = set()
    lower_bound = 0
    for triangle, expected in observations.items():
        a, b, c = triangle
        if signed_area(a, b, c) < 0:
            b, c = c, b
        nonconvex = tuple(
            p for p in range(13)
            if p not in triangle
            and sum(signed_area(i, j, p) < 0 for i, j in ((a, b), (b, c), (c, a))) != 1
        )
        edges = set(combinations(triangle, 2))
        assert nonconvex == expected and used_edges.isdisjoint(edges)
        used_edges.update(edges)
        count = len(nonconvex)
        deficit = max(0, 5 - count, count - 6)
        lower_bound += deficit
        print(f"{triangle}: N = {count}, deficit >= {deficit}")
    assert lower_bound == 12
    print(f"Integer example: total deficit >= {lower_bound}")


def quadrilateral_formula():
    from pysat.card import CardEnc, EncType
    from pysat.formula import CNF, IDPool

    points = range(13)
    inner_boundary = ((3, 4), (4, 5), (5, 6), (6, 3))
    pool = IDPool()
    formula = CNF()

    def orientation(a, b, c):
        """A literal true when a,b,c are counterclockwise."""
        triple = (a, b, c)
        sign = pool.id(tuple(sorted(triple)))
        inversions = sum(i > j for i, j in combinations(triple, 2))
        return -sign if inversions % 2 else sign

    def exclusive_or(a, b):
        result = pool.id()
        formula.extend([
            [a, b, -result], [-a, -b, -result],
            [-a, b, result], [a, -b, result],
        ])
        return result

    def cardinality(encoder, literals, bound):
        formula.extend(encoder(
            lits=literals, bound=bound, vpool=pool, encoding=EncType.seqcounter,
        ).clauses)

    # Fix both convex hulls. The six remaining points are strictly inside
    # the inner quadrilateral and can be labeled by their ray order at 0.
    formula.append([orientation(0, 1, 2)])
    for p in range(3, 13):
        for a, b in ((0, 1), (1, 2), (2, 0)):
            formula.append([orientation(a, b, p)])
    for triangle in combinations(range(3, 7), 3):
        formula.append([orientation(*triangle)])
    for p in range(7, 13):
        for a, b in inner_boundary:
            formula.append([orientation(a, b, p)])
    for p, q in combinations(range(7, 13), 2):
        formula.append([orientation(0, p, q)])

    # Three-term rank-three Grassmann–Plücker relations. The three signed
    # products sum to zero for actual determinants, so their signs differ.
    for p in points:
        for a, b, c, d in combinations((x for x in points if x != p), 4):
            u = exclusive_or(orientation(p, a, b), orientation(p, c, d))
            v = -exclusive_or(orientation(p, a, c), orientation(p, b, d))
            w = exclusive_or(orientation(p, a, d), orientation(p, b, c))
            formula.extend([[u, v, w], [-u, -v, -w]])

    # The alternating cofactor signs of a four-point affine dependence
    # split 1+3 for a nonconvex quadruple and 2+2 for a convex quadruple.
    nonconvex = {}
    for quadruple in combinations(points, 4):
        a, b, c, d = (orientation(*t) for t in combinations(quadruple, 3))
        nonconvex[quadruple] = exclusive_or(exclusive_or(a, b), exclusive_or(c, d))

    deficits = {}
    for edge in combinations(points, 2):
        limit = 5 if max(edge) < 3 else 4
        units = [pool.id() for _ in range(limit)]
        deficits[edge] = units
        formula.extend([[-b, a] for a, b in zip(units, units[1:])])
    outer_units = [u for e, units in deficits.items() if max(e) < 3 for u in units]
    cardinality(CardEnc.atleast, outer_units, 4)
    cardinality(CardEnc.atmost, [u for units in deficits.values() for u in units], 8)

    for triangle in combinations(points, 3):
        observations = [
            nonconvex[tuple(sorted((*triangle, p)))] for p in points if p not in triangle
        ]
        units = [u for edge in combinations(triangle, 2) for u in deficits[edge]]
        cardinality(CardEnc.atleast, observations + units, 5)
        cardinality(CardEnc.atleast, [-o for o in observations] + units, 4)

    visible = [-orientation(a, b, p) for a, b in inner_boundary for p in range(3)]
    cardinality(CardEnc.atleast, visible, 6)
    cardinality(CardEnc.atmost, visible, 7)
    return formula


def main():
    from pysat.solvers import Solver

    args = argparse.ArgumentParser(description=__doc__)
    args.add_argument("--solver", default="cadical195")
    args.add_argument("--dimacs", type=Path)
    args.add_argument("--proof", type=Path)
    options = args.parse_args()

    check_integer_sample()
    formula = quadrilateral_formula()
    print(f"Quadrilateral inner hull V=6 or V=7: {formula.nv} variables, "
          f"{len(formula.clauses)} clauses", flush=True)
    if options.dimacs:
        formula.to_file(str(options.dimacs))

    with Solver(
        name=options.solver, bootstrap_with=formula.clauses, with_proof=bool(options.proof)
    ) as solver:
        if solver.solve() is not False:
            raise RuntimeError("The angle-deficit formula was not proved unsatisfiable.")
        if options.proof:
            options.proof.write_text("\n".join(solver.get_proof()) + "\n")
    print(f"{options.solver}: UNSAT")


if __name__ == "__main__":
    assert __debug__
    main()
