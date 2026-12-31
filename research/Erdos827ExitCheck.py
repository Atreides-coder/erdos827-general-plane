"""Regression check for FLINT objects surviving Python module teardown."""

import subprocess
import sys
from itertools import permutations
from pathlib import Path

MODULES = ("flint", "Erdos827RigidLink", "Erdos827CrossMarks", "Erdos827QuadraticLink")
CHECK = """
import Erdos827CrossMarks as c
def test():
    F=c.F
    pts=[(F(0),F(0)),(F(1),F(1)),(F(8284),F(5366))]
    for h,r in enumerate(c.conics(pts,(0,1,2))):
        charts=list(c.chart(r,*pts[int(h//2==0)]))
        assert charts and all(c.val(r,*p).is_zero() for p in charts)
test()
"""
if __name__ == "__main__":
    for count, order in enumerate(permutations(MODULES), 1):
        subprocess.run(
            [sys.executable, "-E", "-c", "import " + ",".join(order) + "\n" + CHECK],
            check=True,
            cwd=Path(__file__).resolve().parent,
        )
    print(count, "import orders passed, including subprocess exit status")
