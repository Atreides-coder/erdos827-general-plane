"""Compile the checked upper-bound modules into a chosen directory with the pinned project."""

import argparse
import os
from pathlib import Path
import subprocess


MODULES = ["E827UpperAnalytic", "E827UpperOrderChains", "E827UpperLinearBranches",
           "E827UpperChamberSAT", "E827UpperChamber"]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--formal-conjectures", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    project = Path(__file__).resolve().parent.parent
    checkout = args.formal_conjectures.resolve()
    output = args.output.resolve()
    output.mkdir(parents=True, exist_ok=True)
    toolchain = (checkout / "lean-toolchain").read_text().strip()
    if not toolchain.endswith("v4.33.1"):
        raise ValueError(f"Expected Lean 4.33.1, found {toolchain}")
    builtin_path = subprocess.check_output(["lake", "env", "printenv", "LEAN_PATH"],
                                           cwd=checkout, text=True).strip()
    env = dict(os.environ, LEAN_PATH=str(output) + os.pathsep + builtin_path)
    for module in MODULES:
        print(f"Checking {module}", flush=True)
        subprocess.run(["lean", "-R", str(project), "-o", str(output / (module + ".olean")),
                        str(project / (module + ".lean"))], cwd=checkout, env=env, check=True)


if __name__ == "__main__":
    main()
