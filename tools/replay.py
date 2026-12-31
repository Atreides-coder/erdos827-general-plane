"""Selected regression checks. These do not prove a global upper bound."""
import argparse
import subprocess
import sys
from tempfile import TemporaryDirectory
from pathlib import Path

HERE = Path(__file__).resolve().parents[1] / "research"

def run(name, *args):
    result = subprocess.run([sys.executable, "-B", name+".py", *args],
                            cwd=HERE, stdout=subprocess.PIPE, check=True)
    return result.stdout.decode().splitlines()

def check(name, signs=False, unordered=False):
    lines = (run(name, "1") + run(name, "-1")) if signs else run(name)
    expected = (HERE/(name+".txt")).read_text(encoding="utf-8").splitlines()
    if unordered:
        lines.sort()
        expected.sort()
    if expected != lines:
        sys.exit(f"{name} differs from the stored transcript")
    print("OK",name,len(lines),"lines",flush=True)

if __name__ == "__main__":
    args = argparse.ArgumentParser()
    args.add_argument("--algebra", action="store_true", help="also run python-flint checks")
    args.add_argument("--large", action="store_true", help="also recompute both signs of JointLast and JointCFClosure")
    args.add_argument("--low-final", action="store_true", help="also check the archived final tables with C++17")
    args.add_argument("--hits", action="store_true", help="also check the 2^20 supports with C++17")
    opt = args.parse_args()
    check("Erdos827TwoLayer")
    check("Erdos827Tail45")
    check("Erdos827ZeroHit")
    if opt.hits:
        with TemporaryDirectory() as work:
            exe = Path(work) / "seventy"
            subprocess.run(["c++", "-std=c++17", "-O2", "Erdos827Seventy.cpp", "-o", str(exe)],
                           check=True, cwd=HERE)
            out = subprocess.check_output([str(exe)], cwd=HERE).decode().splitlines()
            if out != (HERE/"Erdos827Seventy.txt").read_text(encoding="utf-8").splitlines():
                sys.exit("Erdos827Seventy differs from the stored transcript")
            print("OK Erdos827Seventy", len(out), "lines", flush=True)
    for n in ["Erdos827TenPointCheck", "Erdos827JointBudget", "Erdos827JointDisk"]:
        for row in run(n):
            print(row)
        print("OK",n,flush=True)
    for n in ["Erdos827JointCycle", "Erdos827JointCycleCover", "Erdos827JointSSCover", "Erdos827JointCFCheck",
              "Erdos827JointSSDegree", "Erdos827JointSSFour"]:
        check(n)
    if opt.algebra or opt.large:
        check("Erdos827HitControl")
        check("Erdos827TailMask")
        for n in ["Erdos827Junction", "Erdos827SingularCenters", "Erdos827JointCross"]:
            check(n)
        check("Erdos827JointCycleSS", signs=True, unordered=True)
        check("Erdos827JointCFGeometry", signs=True, unordered=True)
        check("Erdos827JointSSCore")
        for n in ["Erdos827JointSSAngle", "Erdos827JointSSCubic", "Erdos827JointSSPure"]:
            check(n)
    if opt.low_final:
        for row in run("Erdos827Star88", "--last"):
            print(row)
        print("OK Erdos827Star88 --last (final stage only)",flush=True)
    if opt.large:
        check("Erdos827JointLast", signs=True, unordered=True)
        check("Erdos827JointCFClosure", signs=True, unordered=True)

