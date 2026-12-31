"""Build seven-label input from the bidirectional chord projections.
Usage: python3 Erdos827SingleTarget.py chord0 chord1 > triples827.
The imported script also checks all two-target exclusions."""
from contextlib import redirect_stdout
import sys
if not __debug__:
    raise RuntimeError("enable assertions")
with redirect_stdout(sys.stderr):
    from Erdos827OrdinaryChord import triples, mv, sw56, rot
tables = triples((7, 9), (7, 10), (7, 12))
assert len(tables) == 684
for i, (xy, xz, yz) in enumerate(tables):
    rows = xy + mv(xz, sw56) + mv(yz, rot)
    print(i, len(rows), *(a*128+b for a,b in rows))
