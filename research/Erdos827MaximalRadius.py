"""Necessary order conditions for labels of largest-radius triangles.

The selected faces form an edge-disjoint packing. On a real set this holds
if all four-subsets are good. The selected faces can also be a subfamily.
For the obstruction on 9 points use --points 9 --faces 11 and analogously
(7,7), (8,8), (10,13). The optional DIMACS and DRAT outputs may be passed
to drat-trim. Use python-sat with the CaDiCaL 1.9.5 solver.
"""

import argparse
from itertools import combinations
from pathlib import Path

from pysat.card import CardEnc, EncType
from pysat.formula import CNF, IDPool
from pysat.solvers import Solver


def build(n, minimum):
    """Return the formula, face indicators and orientation indicators."""
    points = range(n)
    f, pool = CNF(), IDPool()
    orientations = {}
    faces = {}

    def signed(i, j, k):
        key = tuple(sorted((i, j, k)))
        if key not in orientations:
            orientations[key] = pool.id()
        inversions = (i > j) + (i > k) + (j > k)
        return (-1)**inversions * orientations[key]

    def face(i, j, k):
        key = tuple(sorted((i, j, k)))
        if key not in faces:
            faces[key] = pool.id()
        return faces[key]

    def conditional_equal(condition, a, b):
        f.extend([[-condition, -a, b], [-condition, a, -b]])

    def cardinality(literals, bound, encoder):
        f.extend(encoder(lits=literals, bound=bound, vpool=pool,
                         encoding=EncType.seqcounter).clauses)

    # Take 0 on the convex hull and sort the remaining rays in an open
    # half-plane. (x,y) -> (y/x,1/x) then orders the abscissas and
    # preserves all increasing triple signs away from 0.
    for i, j in combinations(range(1, n), 2):
        f.append([signed(0, i, j)])
    for four in combinations(range(1, n), 4):
        signs = [signed(*t) for t in combinations(four, 3)]
        for a, b, c in combinations(signs, 3):
            f.extend([[a, -b, c], [-a, b, -c]])

    # Edge-disjoint faces.
    for i, j in combinations(points, 2):
        cardinality([face(i, j, k) for k in points if k not in (i, j)],
                    1, CardEnc.atmost)

    # For a maximal face ijk, every fourth label l has the same triple
    # of barycentric signs up to overall reversal. The odd sign is the
    # coordinate of the obtuse angle. No sign can vanish.
    for i, j, k in combinations(points, 3):
        selected = face(i, j, k)
        if i != 0:
            # At l=0 the signs of [jkl], [kil], [ijl] are +, -, +.
            for l in points:
                if l not in (i, j, k):
                    conditional_equal(selected, signed(i, j, l), signed(i, k, l))
                    conditional_equal(selected, signed(i, j, l), signed(j, k, l))
            continue

        # For 0jk the last two signs are [k0l], [0jl]. They agree
        # precisely for j < l < k. Therefore either all l are strictly
        # between j,k or all are outside that interval.
        if k != j + 1 and (j, k) != (1, n - 1):
            f.append([-selected])
            continue
        bits = []
        for l in points:
            if l in (i, j, k):
                continue
            t = signed(j, k, l)
            if (j, k) == (1, n - 1):
                # Last two signs both +, so first sign must be -.
                f.append([-selected, -t])
            else:
                bits.append(t if l > k else -t)
        for a, b in zip(bits, bits[1:]):
            conditional_equal(selected, a, b)
    cardinality([face(*t) for t in combinations(points, 3)], minimum, CardEnc.atleast)
    return f, faces, orientations


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--points", type=int, default=9)
    parser.add_argument("--faces", type=int, default=11)
    parser.add_argument("--dimacs", type=Path)
    parser.add_argument("--proof", type=Path)
    args = parser.parse_args()
    if args.points < 5 or not 1 <= args.faces <= args.points*(args.points-1)*(args.points-2)//6:
        parser.error("Expected at least five points and a positive attainable face count.")
    f, faces, orientations = build(args.points, args.faces)
    print(f"{f.nv} variables, {len(f.clauses)} clauses", flush=True)
    if args.dimacs:
        f.to_file(str(args.dimacs))
    with Solver(name='cadical195', bootstrap_with=f, with_proof=bool(args.proof)) as solver:
        if solver.solve():
            model = set(solver.get_model())
            print("SAT in the sign relaxation. No real realization asserted.")
            print("Faces", sorted(t for t, bit in faces.items() if bit in model))
            print("Positive triples", sorted(t for t, bit in orientations.items() if bit in model))
            return
        print("UNSAT", flush=True)
        if args.proof:
            with args.proof.open('w', encoding='ascii') as stream:
                for line in solver.get_proof():
                    stream.write(line + '\n')


if __name__ == "__main__":
    main()
