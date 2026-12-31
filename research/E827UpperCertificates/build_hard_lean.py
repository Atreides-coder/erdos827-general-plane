"""Generate and kernel-check the concrete integer Farkas witnesses as real theorems."""

import argparse
import os
from pathlib import Path
import subprocess
import sys


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--formal-conjectures", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--batch", type=int, default=100)
    args = parser.parse_args()
    checkout = args.formal_conjectures.resolve()
    out = args.output.resolve()
    if not (checkout / "lean-toolchain").read_text().strip().endswith("v4.33.1"):
        raise ValueError("This checkpoint is pinned to Lean 4.33.1")
    out.mkdir(parents=True, exist_ok=True)
    subprocess.run([sys.executable, str(Path(__file__).with_name("export_hard_lean.py")),
                    "--output", str(out), "--batch", str(args.batch)], check=True)
    builtin = subprocess.check_output(["lake", "env", "printenv", "LEAN_PATH"], cwd=checkout, text=True).strip()
    env = dict(os.environ, LEAN_PATH=str(out) + os.pathsep + builtin)
    files = [out / "HardForms.lean"]
    files.extend(out / f"HardFarkas{i:02d}.lean" for i in range((954 + args.batch - 1) // args.batch))
    for source in files:
        print("Checking " + source.name, flush=True)
        subprocess.run(["lean", "-R", str(out), "-o", str(source.with_suffix(".olean")),
                        str(source)], cwd=checkout, env=env, check=True)


if __name__ == "__main__":
    main()
