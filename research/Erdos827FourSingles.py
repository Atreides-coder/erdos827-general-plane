"""Verify the 12-point, four independent single purchases lemma.
Run with Python 3.10+ and C++17, without -O or -DNDEBUG.
"""
from collections import Counter
from itertools import combinations
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

from Erdos827CoverHierarchy import HERE, check_cores, sizes


def split_cores(lines):
    groups = {(84, 4): [], (86, 4): [], (86, 3): []}
    stats = Counter()
    for line in lines.splitlines():
        B = set(map(int, line.split()))
        size = len(B)
        assert size in (84, 86) and size == len(line.split())
        private = Counter()
        for t in combinations(range(11), 5):
            w = sum(1 << i for i in t)
            hits = B.intersection(w ^ (1 << i) for i in t)
            assert hits
            if len(hits) == 1:
                private.update(hits)
        assert set(private) == B
        counts = []
        for s in combinations(range(11), 6):
            w = sum(1 << i for i in s)
            counts.append(sorted(private[x] for x in B if x & w == x))
        if size == 84:
            if any(len(v) == 15 and min(v) >= 5 for v in counts):
                stats["84 forced"] += 1
                continue
            assert min(private.values()) >= 4
        elif any(sum(n >= 3 for n in v) >= 14 for v in counts):
            stats["86 forced"] += 1
            continue
        groups[size, 4].append(line)
        if size == 86:
            assert sum(v == 1 for v in private.values()) <= 1
            if 1 in private.values():
                groups[size, 3].append(line)
    assert stats == {"84 forced": 2, "86 forced": 134}
    assert {k: len(v) for k, v in groups.items()} == {
        (84, 4): 1, (86, 4): 95, (86, 3): 16
    }
    return {k: "\n".join(v) + "\n" for k, v in groups.items()}


def run():
    check_cores()
    with TemporaryDirectory() as tmp:
        exe = Path(tmp) / "singles"
        subprocess.run(["c++", "-O3", "-std=c++17",
                        str(HERE / "Erdos827CoverHierarchy.cpp"), "-o", str(exe)],
                       check=True)
        lines = subprocess.check_output(
            [exe, "11", "86"], text=True,
            input=(HERE / "Erdos827TenMinimal.txt").read_text())
        assert sizes(lines) == {84: 3, 86: 229}
        for (base, reserved), data in split_cores(lines).items():
            print(base, reserved, len(data.splitlines()), flush=True)
            subprocess.run([exe, "12", "131", str(reserved), str(base)],
                           text=True, input=data, check=True)
    print("No unresolved leaf.")


if __name__ == "__main__":
    run()
