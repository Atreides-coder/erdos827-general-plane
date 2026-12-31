"""Reproduce the cover reduction from the 941 ten-point cores.
Run python3 Erdos827CoverHierarchy.py with a C++17 compiler in PATH.
All search stages run sequentially. No web or third-party modules required.
"""

from collections import Counter, defaultdict
from itertools import combinations
from pathlib import Path
from tempfile import TemporaryDirectory
import subprocess
from Erdos827Check188 import check_cores

if not __debug__:
    raise RuntimeError("Enable assertions")
HERE = Path(__file__).resolve().parent


def sizes(lines):
    return Counter(len(row.split()) for row in lines.splitlines())


def symmetry(B):
    """Find actual permutations preserving the 126-core. Reduce 12 bits
    of the 220 extension variables. It is OK to miss some symmetries.
    """
    V = range(12)
    pairs = Counter(
        sub for b in B for sub in combinations([i for i in V if b >> i & 1], 2)
    )

    def mask(T):
        return sum(1 << i for i in T)

    def send(b, p):
        return mask(p[i] for i in V if b >> i & 1)

    def extend(p):
        i = len(p)
        if i == 12:
            assert {send(b, p) for b in B} == B
            yield p
            return
        for j in V:
            if j in p:
                continue
            if any(
                pairs[k, i] != pairs[tuple(sorted((u, j)))] for k, u in enumerate(p)
            ):
                continue
            if all(
                ((mask(T) | (1 << i)) in B) == ((mask(p[x] for x in T) | (1 << j)) in B)
                for T in combinations(range(i), 3)
            ):
                yield from extend(p + [j])

    group = list(extend([]))
    # Choose the orbit on 12 triples with 144 different actions.
    for T in combinations(V, 3):
        A = sorted({send(mask(T), p) for p in group})
        if len(A) != 12:
            continue
        actions = {tuple(A.index(send(a, p)) for a in A) for p in group}
        if len(actions) == 144:
            break
    else:
        raise AssertionError("Missing triple orbit")
    seen = set()
    reps = []
    for w in range(4096):
        if w not in seen:
            reps.append(w)
            seen.update(mask(p[j] for j in V if w >> j & 1) for p in actions)
    assert len(reps) == 112 and len(seen) == 4096
    return " ".join(map(str, A + reps))


def price_core(B):
    # For each 6-set, sum how many *extra* purchases are forced for
    # private pentads of blocks which cannot all be real marks.
    P = defaultdict(list)
    for T in combinations(range(12), 5):
        t = sum(1 << i for i in T)
        hits = [t ^ (1 << i) for i in T if (t ^ (1 << i)) in B]
        assert hits
        if len(hits) == 1:
            P[hits[0]].append(t)
    assert set(P) == B
    L = []
    for S in combinations(range(12), 6):
        s = sum(1 << i for i in S)
        counts = sorted(len(P[f]) for f in B if f & s == f)
        if len(counts) < 14:
            continue
        need = sum(max(0, c - 2) for c in counts[: len(counts) - 13])
        if need:
            L.append((s, (need + 1) // 2))
    if any(b > 130 - len(B) for s, b in L):
        return "single"
    if any(not s & t and b + c > 130 - len(B) for (s, b), (t, c) in combinations(L, 2)):
        return "disjoint"
    if len(B) == 130:
        lone = [(x, r[0]) for x, r in P.items() if len(r) == 1]
        if any((w & u).bit_count() <= 3 for (_, w), (_, u) in combinations(lone, 2)):
            return "strong"
        # If w is unmatched we may move its purchase from x to w & u.
        # Then y can be dropped if x and y never shared a pentad.
        for x, w in lone:
            if not any((w & u).bit_count() == 4 and (x & y).bit_count() < 3
                       for y, u in lone):
                return "extra"
        return "ordinary"
    return "strong"


def prepare(lines):
    results = Counter()
    out = {"ordinary": [], "strong": [], "extra": []}
    for line in lines.splitlines():
        B = set(map(int, line.split()))
        assert len(B) == len(line.split())
        status = price_core(B)
        results[len(B), status] += 1
        if status in out:
            out[status].append(line)
            if len(B) == 126:
                out[status].append(symmetry(B))
    print("12-point cores", sorted(results.items()), flush=True)
    return {k: "\n".join(v) + "\n" for k, v in out.items()}


def run():
    check_cores()
    with TemporaryDirectory() as td:
        exe = Path(td) / "cover"
        subprocess.run(
            [
                "c++",
                "-O3",
                "-std=c++17",
                str(HERE / "Erdos827CoverHierarchy.cpp"),
                "-o",
                str(exe),
            ],
            check=True,
        )

        def stage(n, k, data, *opts):
            return subprocess.run(
                [str(exe), str(n), str(k), *opts],
                input=data,
                text=True,
                stdout=subprocess.PIPE,
                check=True,
            ).stdout

        r11 = stage(11, 86, (HERE / "Erdos827TenMinimal.txt").read_text())
        print("11-point outputs", sizes(r11), flush=True)
        r12 = stage(12, 130, r11)
        print("12-point outputs", sizes(r12), flush=True)
        groups = prepare(r12)
        assert sizes(r11) == {84: 3, 86: 229}
        assert sizes(r12) == {126: 3, 127: 2, 129: 139, 130: 678}
        assert list(map(lambda s: len(s.splitlines()), groups.values())) == [611, 64, 10]
        for k, key, opts in [(189, "ordinary", []), (190, "strong", []),
                             (190, "extra", []), (190, "ordinary", ["6"])]:
            assert not stage(13, k, groups[key], *opts)
            print(key, k, opts, "no extension", flush=True)


if __name__ == "__main__":
    run()
