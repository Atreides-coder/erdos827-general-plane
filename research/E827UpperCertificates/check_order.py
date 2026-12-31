"""Generate and independently check the combined 342-chamber coverage problem.

Use --output for an existing or new build directory. The DIMACS variables
1..35 represent positive four-sums. The remaining variables represent selected
triangle-equality witnesses. Each theory clause records an actual strict cycle.
"""

import argparse
import hashlib
import itertools
import json
from pathlib import Path
import shutil
import subprocess

import order_cycles as cycles
import order_support as order


SURVIVORS = (34293612544, 34327166976, 34327199744, 34343976960, 34352390144,
             34327200256, 34352382464, 34352390656, 34352390912, 34352391040)


def make_problem():
    found = {}
    for mask in order.ideals(0, 0):
        if mask in SURVIVORS:
            continue
        open_leaf, conflicts = cycles.build(mask)
        if open_leaf:
            raise ArithmeticError(f"Unclosed order branch for mask {mask}")
        for condition, path in conflicts:
            if not path or not any(step[2] for step in path):
                raise ArithmeticError("Cycle lacks a strict comparison")
            if any(u[1] != v[0] for u, v in zip(path, (*path[1:], path[0]))):
                raise ArithmeticError("Cycle endpoints do not match")
            if condition != frozenset(step[3] for step in path):
                raise ArithmeticError("Incorrect cycle literals")
            if condition not in found or len(path) < len(found[condition]):
                found[condition] = path

    clauses, reasons = [], []

    def add(clause, reason):
        clauses.append(tuple(clause))
        reasons.append(reason)

    quad_variable = {q: i + 1 for i, q in enumerate(order.Q)}
    for q in order.Q:
        for i in range(4):
            raised = list(q)
            raised[i] += 1
            if raised[-1] < 7 and len(set(raised)) == 4:
                add([-quad_variable[q], quad_variable[tuple(raised)]], ["upward"])

    for i, five in enumerate(order.FIVE):
        options = [(variable, witness) for (row, witness), variable in cycles.opids.items() if row == i]
        add([variable for variable, _ in options], ["five", i])
        signs = [quad_variable[q] for q in itertools.combinations(five, 4)]
        for variable, (_, _, left, right, direction) in options:
            nested = left[1] > right[1]
            if not (nested and direction == -1):
                add([-variable] + [-j for j in signs], ["homogeneous"])
            if not (nested and direction == 1):
                add([-variable] + signs, ["homogeneous"])

    for mask in SURVIVORS:
        add([(-1 if mask & (1 << j) else 1) * (j + 1) for j in range(len(order.Q))],
            ["exclude_survivor", mask])

    retained = []
    for clause in sorted(found, key=lambda c: (len(c), sorted(c))):
        if any(c <= clause for c in retained):
            continue
        retained.append(clause)
        add(sorted(clause), ["cycle", found[clause]])
    if len(retained) != 2162 or len(clauses) != 2883:
        raise ArithmeticError("Unexpected coverage counts")
    return clauses, reasons


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--cadical", default=shutil.which("cadical"))
    args = parser.parse_args()
    if not args.cadical:
        parser.error("Pass the pinned Lean toolchain's bin/cadical with --cadical")
    args.output.mkdir(parents=True, exist_ok=True)
    clauses, reasons = make_problem()
    dimacs = f"p cnf {max(cycles.opts)} {len(clauses)}\n"
    dimacs += "".join(" ".join(map(str, clause)) + " 0\n" for clause in clauses)
    cnf = args.output / "seven-order.cnf"
    proof = args.output / "seven-order.lrat"
    cnf.write_text(dimacs)
    (args.output / "seven-order-reasons.json").write_text(json.dumps(reasons))
    result = subprocess.run([args.cadical, "--lrat", "--no-binary", str(cnf), str(proof)],
                            stdout=subprocess.DEVNULL)
    if result.returncode != 20:
        raise ArithmeticError(f"CaDiCaL returned {result.returncode}; required UNSAT (20).")
    print(f"352 sign patterns, 10 exceptions, 2162 certified cycles, {len(clauses)} clauses.")
    print(f"DIMACS SHA-256 {hashlib.sha256(dimacs.encode()).hexdigest()}")
    print(f"LRAT proof {proof.stat().st_size} bytes.")


if __name__ == "__main__":
    main()
