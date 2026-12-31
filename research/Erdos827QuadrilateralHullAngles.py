"""Check the angle-deficit obstruction for a quadrilateral thirteen-point hull.

Requires python-sat. Without --case the formula covers every sector count
and every order type. Use --dimacs with an independent DRAT-producing solver
and checker, or --proof to write a proof directly through PySAT.
"""

import argparse
import json
from itertools import combinations
from pathlib import Path


OUTER_EDGES = ((0, 1), (1, 2), (2, 3), (0, 3))
HULL_TRIANGLES = ((0, 1, 2), (1, 2, 3), (0, 2, 3), (0, 1, 3))


def sector_orbit(counts):
    return {
        order[i:] + order[:i]
        for order in (counts, counts[::-1])
        for i in range(4)
    }


def sector_cases():
    """Return canonical sector counts and check that their orbits partition all counts."""
    counts = {
        (a, b, c, 9 - a - b - c)
        for a in range(10)
        for b in range(10 - a)
        for c in range(10 - a - b)
    }
    assert len(counts) == 220
    cases = sorted({min(sector_orbit(t)) for t in counts})
    expanded = [member for case in cases for member in sector_orbit(case)]
    assert len(cases) == 35 and len(expanded) == len(counts) and set(expanded) == counts
    return cases


def quadrilateral_formula(case=None, boundary="positive"):
    from pysat.card import CardEnc, EncType
    from pysat.formula import CNF, IDPool

    points = range(13)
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

    # Fix the four outer points counterclockwise. Sort the other nine rays
    # at 0, which is possible since they lie in the open wedge between 01 and 03.
    for t in combinations(range(4), 3):
        formula.append([orientation(*t)])
    for a, b in ((0, 1), (1, 2), (2, 3), (3, 0)):
        for p in range(4, 13):
            formula.append([orientation(a, b, p)])
    for p, q in combinations(range(4, 13), 2):
        formula.append([orientation(0, p, q)])

    # Same necessary rank-three sign relations and four-point test as in
    # Erdos827TriangularHullAngles.py. Nonrealizable order types may remain.
    for p in points:
        for a, b, c, d in combinations((x for x in points if x != p), 4):
            u = exclusive_or(orientation(p, a, b), orientation(p, c, d))
            v = -exclusive_or(orientation(p, a, c), orientation(p, b, d))
            w = exclusive_or(orientation(p, a, d), orientation(p, b, c))
            formula.extend([[u, v, w], [-u, -v, -w]])

    nonconvex = {}
    for quadruple in combinations(points, 4):
        a, b, c, d = (orientation(*t) for t in combinations(quadruple, 3))
        nonconvex[quadruple] = exclusive_or(exclusive_or(a, b), exclusive_or(c, d))

    deficits = {}
    for edge in combinations(points, 2):
        units = [pool.id() for _ in range(5)]
        deficits[edge] = units
        formula.extend([[-b, a] for a, b in zip(units, units[1:])])

    outer_units = [u for e in OUTER_EDGES for u in deficits[e]]
    if boundary == "positive":
        # Actual matches have corrected boundary angle sum 20*pi and
        # positive unmatched angles, so the four outer deficits sum to >=1.
        cardinality(CardEnc.atleast, outer_units, 1)
    elif boundary == "zero":
        # The complement is checked separately for the pure triangle model.
        cardinality(CardEnc.atmost, outer_units, 0)
    cardinality(CardEnc.atmost, [u for units in deficits.values() for u in units], 8)

    sectors = [[] for _ in range(4)]
    formula.append([-nonconvex[0, 1, 2, 3]])
    for p in range(4, 13):
        ac, bd = orientation(0, 2, p), orientation(1, 3, p)
        # In AB, BC, CD, DA order. A sector is the conjunction of its two signs.
        for population, (x, y) in zip(sectors, ((-ac, bd), (-ac, -bd), (ac, -bd), (ac, bd))):
            flag = pool.id()
            population.append(flag)
            formula.extend([[-flag, x], [-flag, y], [flag, -x, -y]])
        # These are the observation-by-observation forms of N_ABC=a+b,
        # N_BCD=b+c, N_CDA=c+d and N_DAB=d+a.
        for triangle, side in zip(HULL_TRIANGLES, (-ac, -bd, ac, bd)):
            q = nonconvex[(*triangle, p)]
            formula.extend([[-q, side], [q, -side]])

    for triangle in combinations(points, 3):
        observations = [
            nonconvex[tuple(sorted((*triangle, p)))] for p in points if p not in triangle
        ]
        units = [u for edge in combinations(triangle, 2) for u in deficits[edge]]
        cardinality(CardEnc.atleast, observations + units, 5)
        cardinality(CardEnc.atleast, [-o for o in observations] + units, 4)

    if case is not None:
        for population, count in zip(sectors, case):
            cardinality(CardEnc.equals, population, count)
        a, b, c, d = case
        demands = [max(0, 5 - n, n - 6) for n in (a + b, b + c, c + d, d + a)]
        for diagonal, demand in (((0, 2), demands[0] + demands[2]),
                                 ((1, 3), demands[1] + demands[3])):
            units = [u for e in OUTER_EDGES for u in deficits[e]]
            cardinality(CardEnc.atleast, units + 2 * deficits[diagonal], demand)

    triangles = [orientation(*t) for t in combinations(points, 3)]
    return formula, triangles, deficits, sectors


def main():
    from pysat.solvers import Solver

    args = argparse.ArgumentParser(description=__doc__)
    args.add_argument("--solver", default="cadical195")
    args.add_argument("--case", nargs=4, type=int, metavar=("A", "B", "C", "D"))
    args.add_argument("--list-cases", action="store_true")
    args.add_argument("--boundary", choices=("positive", "zero", "any"), default="positive",
                      help="outer-edge deficit mode; check positive and zero for the pure model")
    args.add_argument("--dimacs", type=Path)
    args.add_argument("--dimacs-only", action="store_true")
    args.add_argument("--proof", type=Path)
    args.add_argument("--model", type=Path)
    options = args.parse_args()

    cases = sector_cases()
    print("Sector coverage: 220 ordered distributions in 35 dihedral orbits", flush=True)
    if options.list_cases:
        for case in cases:
            print(*case)
        return
    if options.case is not None and (min(options.case) < 0 or sum(options.case) != 9):
        args.error("--case requires four nonnegative counts summing to nine")
    if options.dimacs_only and options.dimacs is None:
        args.error("--dimacs-only requires --dimacs")

    formula, triangles, deficits, sectors = quadrilateral_formula(options.case, options.boundary)
    print(f"{formula.nv} variables, {len(formula.clauses)} clauses "
          f"(boundary {options.boundary})", flush=True)
    if options.dimacs:
        formula.to_file(str(options.dimacs))
    if options.dimacs_only:
        return

    with Solver(
        name=options.solver, bootstrap_with=formula.clauses, with_proof=bool(options.proof)
    ) as solver:
        if solver.solve():
            print(f"{options.solver}: SAT (abstract signs); coordinate realization is separate")
            if options.model:
                model = set(solver.get_model())
                options.model.write_text(json.dumps({
                    "orientations": [v in model for v in triangles],
                    "deficits": [[*e, sum(u in model for u in units)]
                                 for e, units in deficits.items() if any(u in model for u in units)],
                    "regions": [sum(u in model for u in s) for s in sectors],
                }, indent=2) + "\n")
            return
        if options.proof:
            with options.proof.open("w") as output:
                for line in solver.get_proof():
                    print(line, file=output)
    print(f"{options.solver}: UNSAT")


if __name__ == "__main__":
    assert __debug__
    main()
