"""Independently check the saved integer Farkas certificates and propositional coverage.

Python's standard library suffices for every arithmetic check and DIMACS emission.
An optional CaDiCaL invocation checks the Boolean part and emits a text LRAT proof.
"""

import argparse
import gzip
import hashlib
import json
from pathlib import Path
import subprocess


def check_certificate(data):
    forms, conflicts = data["forms"], data["conflicts"]
    if not (0 <= data["mask"] < 2**35 and forms and conflicts):
        raise ValueError("Unexpected sign chamber or certificate size")
    if any(len(f) != 36 or f[-1] != 0 or any(type(c) is not int for c in f) for f in forms):
        raise ValueError("Invalid homogeneous integer linear form")
    true_literal = 2 * len(forms) + 1
    clauses = [[true_literal]]

    def valid_literal(lit, bound):
        return type(lit) is int and 1 <= abs(lit) < bound

    for i, (operator, args) in enumerate(data["gates"], true_literal + 1):
        if not all(valid_literal(lit, i) for lit in args):
            raise ValueError("Non-topological gate input")
        if operator == "and":
            clauses.extend([[-i, literal] for literal in args])
            clauses.append([i] + [-literal for literal in args])
        elif operator == "or":
            clauses.extend([[i, -literal] for literal in args])
            clauses.append([-i] + args)
        else:
            raise ValueError("Unknown Boolean gate")
    variables = true_literal + len(data["gates"])
    if not data["inputs"] or not all(valid_literal(lit, variables + 1) for lit in data["inputs"]):
        raise ValueError("Invalid geometric input references")
    clauses.extend([[lit] for lit in data["inputs"]])

    largest = 0
    for clause, certificate in conflicts:
        if not all(valid_literal(lit, true_literal) for lit in clause):
            raise ValueError("Unknown signed comparison in a theory conflict")
        total = [0] * 36
        strict = False
        for literal, coefficient in certificate:
            if literal not in clause or type(coefficient) is not int or coefficient <= 0:
                raise ValueError("Invalid supported coefficient")
            idx = abs(literal) - 1
            # Even zero-based atom id tests form < 0, odd id tests form > 0.
            # Falsifying a positive literal is weak; falsifying a negated one is strict.
            sign = (1 if idx % 2 == 0 else -1) * (1 if literal > 0 else -1)
            strict |= literal < 0
            largest = max(largest, coefficient)
            for j, value in enumerate(forms[idx // 2]):
                total[j] += sign * coefficient * value
        if not strict or any(total):
            raise ValueError("Failed Farkas cancellation or missing strict summand")
        clauses.append(clause)
    # No real linear form can be both strictly positive and strictly negative.
    clauses.extend([[-(2*i+1), -(2*i+2)] for i in range(len(forms))])
    return variables, clauses, largest


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--certificate", type=Path,
                        default=Path(__file__).with_name("hard34327199744.json.gz"))
    parser.add_argument("--output", type=Path)
    parser.add_argument("--cadical", type=Path)
    args = parser.parse_args()
    data = json.loads(gzip.decompress(args.certificate.read_bytes()))
    variables, clauses, largest = check_certificate(data)
    print(f"{len(data['conflicts'])} valid integer certificates, 36 columns, maximum multiplier {largest}.")
    dimacs = f"p cnf {variables} {len(clauses)}\n"
    dimacs += "".join(" ".join(map(str, c)) + " 0\n" for c in clauses)
    print(f"Boolean problem {variables} variables, {len(clauses)} clauses, "
          f"SHA-256 {hashlib.sha256(dimacs.encode()).hexdigest()}")
    if args.output is None:
        if args.cadical:
            parser.error("--cadical also needs --output")
        return
    args.output.mkdir(parents=True, exist_ok=True)
    cnf = args.output / f"hard{data['mask']}.cnf"
    cnf.write_text(dimacs)
    if args.cadical:
        proof = args.output / f"hard{data['mask']}.lrat"
        run = subprocess.run([str(args.cadical), "--lrat", "--no-binary", str(cnf), str(proof)],
                             stdout=subprocess.DEVNULL)
        if run.returncode != 20:
            raise ArithmeticError(f"Expected UNSAT status 20, got {run.returncode}")
        print(f"Boolean UNSAT, LRAT proof {proof.stat().st_size} bytes.")


if __name__ == "__main__":
    main()
