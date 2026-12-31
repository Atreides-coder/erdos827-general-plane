"""Five independent single purchases on twelve points at cost 133.
Uses the eleven-point archive checked by Erdos827Packing132.py.
"""

import gzip
import subprocess
from collections import Counter
from tempfile import TemporaryDirectory

from Erdos827Packing132 import FACETS, HERE, compile_tool, prefixes


def private(blocks, n):
    b = Counter(blocks)
    p, uncovered = Counter(), []
    for w, g in FACETS[n]:
        hits = [x for x in g if x in b]
        if len(hits) == 1:
            p[hits[0]] += 1
        if not hits:
            uncovered.append(w)
    return b, p, uncovered


def inputs():
    counts = Counter()
    rows = []
    with gzip.open(HERE / "Erdos827ElevenMinimal87.txt.gz", "rt") as f:
        for line in f:
            core = tuple(map(int, line.split()))
            for ext in prefixes(core, 11, 87 - len(core)) or []:
                blocks = core + ext
                b, p, missing = private(blocks, 11)
                assert not missing
                if len(blocks) == 86:
                    assert len(b) == 86 and min(p[x] for x in b) >= 3
                    v = 0
                else:
                    assert len(blocks) == 87
                    # At least one duplicate purchase must be non-real and
                    # assigned to a pentad with no real facet.
                    if any(
                        b[x] > 1
                        and all(
                            any(y != x and p[y] > 2 * b[y] for y in g)
                            for _, g in FACETS[11]
                            if x in g
                        )
                        for x in b
                    ):
                        counts["impossible"] += 1
                        continue
                    # Two designated singles cannot buy the same facet.
                    v = sum(p[x] <= 2 * b[x] - 1 for x in b)
                counts[len(blocks), v] += 1
                rows.append((v, blocks))
    assert counts == {
        "impossible": 18,
        (86, 0): 9,
        (87, 0): 22,
        (87, 1): 24,
        (87, 2): 19,
        (87, 3): 2,
    }
    return rows


def main():
    if not __debug__:
        raise SystemExit("Keep assertions enabled.")
    data = inputs()
    print("Prefixes:", len(data), flush=True)
    with TemporaryDirectory() as tmp:
        exe = compile_tool("Erdos827Packing133", tmp)
        lines = "".join(" ".join(map(str, (v,) + blocks)) + "\n" for v, blocks in data)
        out = subprocess.check_output([exe], input=lines, text=True)
    seen = Counter()
    for line in out.splitlines():
        single, money, n, *blocks = map(int, line.split())
        assert single == money == 0 and n == 87 and len(blocks) == 131
        assert (3, tuple(blocks[:n])) in data
        assert all(x >> 11 == 1 and x.bit_count() == 4 for x in blocks[n:])
        _, _, missing = private(blocks, 12)
        x, y = missing
        assert (x & y).bit_count() == 4
        seen[x, y] += 1
    assert sum(seen.values()) == 6
    print("All six leaves require adjacent singles:", seen)


if __name__ == "__main__":
    main()
