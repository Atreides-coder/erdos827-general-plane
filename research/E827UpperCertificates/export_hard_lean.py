"""Emit Lean theorems for each numerical real-linear conflict of the saved hard chamber.

The input is verified with ordinary integer arithmetic before source generation.
The resulting files use Lean's proof-producing linear_combination tactic.
"""

import argparse
import gzip
import json
from pathlib import Path

from check_hard import check_certificate


def real_form(form):
    pieces = []
    for j, coeff in enumerate(form[:-1]):
        if coeff:
            term = f"x {j}" if abs(coeff) == 1 else f"{abs(coeff)} * x {j}"
            pieces.append((coeff, term))
    if form[-1]:
        pieces.append((form[-1], str(abs(form[-1]))))
    expression = ""
    for i, (coefficient, term) in enumerate(pieces):
        sign = ("-" if coefficient < 0 else "") if i == 0 else (" - " if coefficient < 0 else " + ")
        expression += sign + term
    return expression or "0"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--certificate", type=Path,
                        default=Path(__file__).with_name("hard34327199744.json.gz"))
    parser.add_argument("--batch", type=int, default=100)
    parser.add_argument("--unique-modules", action="store_true")
    args = parser.parse_args()
    if args.batch < 1:
        parser.error("--batch must be positive")
    data = json.loads(gzip.decompress(args.certificate.read_bytes()))
    check_certificate(data)
    args.output.mkdir(parents=True, exist_ok=True)
    namespace = f"E827Upper.Hard{data['mask']}"
    suffix = str(data["mask"]) if args.unique_modules else ""
    forms_path = args.output / f"HardForms{suffix}.lean"
    with forms_path.open("w") as f:
        f.write("import Mathlib.Data.Real.Basic\n\nnamespace " + namespace + "\n")
        for index, form in enumerate(data["forms"]):
            f.write(f"def form{index} (x : Fin 35 → ℝ) : ℝ := {real_form(form)}\n")
        f.write("end " + namespace + "\n")

    for first in range(0, len(data["conflicts"]), args.batch):
        path = args.output / f"HardFarkas{suffix}{first // args.batch:02d}.lean"
        with path.open("w") as f:
            f.write(f"import HardForms{suffix}\nimport Mathlib.Tactic.LinearCombination\n\nnamespace " + namespace +
                    "\nset_option maxHeartbeats 0\nset_option maxRecDepth 20000\n")
            for j, (clause, terms) in enumerate(data["conflicts"][first:first + args.batch], first):
                f.write(f"\n/-- Falsifying clause {j} would falsify these necessary sign disjuncts. -/\n")
                f.write(f"theorem conflict{j} (x : Fin 35 → ℝ)\n")
                names = []
                for k, (lit, weight) in enumerate(terms):
                    formid = (abs(lit) - 1) // 2
                    name = f"form{formid}"
                    names.append(name)
                    coeffsign = (1 if (abs(lit) - 1) % 2 == 0 else -1) * (1 if lit > 0 else -1)
                    rel = " < " if lit < 0 else " ≤ "
                    left, right = ("0", name + " x") if coeffsign == 1 else (name + " x", "0")
                    f.write(f"    (h{k} : {left}{rel}{right})\n")
                used = " ".join(dict.fromkeys(names))
                # Restrict unfolding to hypotheses. The checker verifies the full
                # weighted sum in the original 35 real variables.
                f.write(f"    : False := by\n  unfold {used} at *\n  have impossible : (0 : ℝ) < 0 := by\n")
                f.write("    linear_combination " + " + ".join(f"{a} * h{k}" for k, (_, a) in enumerate(terms)) + "\n")
                f.write("  exact (lt_irrefl _ impossible)\n")
            f.write(f"\n#print axioms conflict{min(first + args.batch, len(data['conflicts']))-1}\n")
            f.write("end " + namespace + "\n")
    print(f"Generated {len(data['conflicts'])} real-linear conflict theorems.")


if __name__ == "__main__":
    main()
