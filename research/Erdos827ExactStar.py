"""Test redundancy after setting aside four independent single purchases.
Bit masks encode ordinary blocks (size four) and pentads (size five).
The eleven-point archive is checked by Erdos827Packing132.py.
"""

import gzip
from collections import Counter
from itertools import combinations
from pathlib import Path

if not __debug__:
    raise SystemExit("Enable assertions")

FACETS = {
    w: {w ^ (1 << j) for j in range(11) if w >> j & 1}
    for w in range(2048)
    if w.bit_count() == 5
}
ROWS = {
    x: {x | 1 << j for j in range(11) if not x >> j & 1}
    for x in range(2048)
    if x.bit_count() == 4
}


def independent(h):
    return all((x & y).bit_count() <= 3 for x, y in combinations(h, 2))


def star(h):
    return any(
        (x & y & z).bit_count() == 1
        and all((u & v).bit_count() == 3 for u, v in combinations([x, y, z], 2))
        for x, y, z in combinations(h, 3)
    )


def candidates(possible, r):
    if r < 4:
        for h in combinations(possible, r):
            if independent(h):
                yield h
        return
    # At four actual holes the star is already among them.
    seen = set()
    for t in combinations(possible, 3):
        if star(t):
            for w in possible:
                h = tuple(sorted(t + (w,)))
                if independent(h) and h not in seen:
                    seen.add(h)
                    yield h


def owners(blocks):
    private = {}
    for w, g in FACETS.items():
        hits = blocks & g
        if len(hits) == 1:
            private[w] = next(iter(hits))
    return private


def check(blocks, h):
    assert len(blocks) == 84, ("smaller repair", h, blocks)
    assert all(bool(g & blocks) == (w not in h) for w, g in FACETS.items())
    private = owners(blocks)
    counts = Counter(private.values())
    # Independence allows at most one private pentad per block to
    # be paid for by a designated single. The actual holes cannot help.
    forced = {x for x in blocks if counts[x] > 3}
    eligible = [w for w, g in FACETS.items() if w not in h and not (forced & g)]
    for extra in combinations(eligible, 4 - len(h)):
        designated = h + extra
        if not independent(designated) or not star(designated):
            continue
        help_count = Counter(private[w] for w in extra if w in private)
        real = {x for x in blocks if counts[x] - help_count[x] > 2}
        if any(real & FACETS[w] for w in designated):
            continue
        full = [w for w, g in FACETS.items() if g <= real]
        assert any((x & y).bit_count() >= 3 for x, y in combinations(full, 2)), (
            blocks,
            designated,
        )


def repair(blocks, h, missing, spare):
    if not missing:
        check(blocks, h)
        return 1
    if not spare:
        return 0
    # A new block that meets a hole in four points is forbidden.
    total = 0
    for x in FACETS[min(missing)]:
        if ROWS[x].isdisjoint(h):
            total += repair(blocks | {x}, h, missing - ROWS[x], spare - 1)
    return total


def main():
    counts = Counter()
    path = Path(__file__).with_name("Erdos827ElevenMinimal87.txt.gz")
    with gzip.open(path, "rt") as f:
        for i, line in enumerate(f, 1):
            core = set(map(int, line.split()))
            own = owners(core)
            multiplicity = Counter(own.values())
            for r in range(len(core) - 84, 5):
                spare = 84 + min(r, 3) - len(core)
                # All other private pentads of each deleted facet
                # need distinct repairs. No pair-cost pruning is used.
                possible = [w for w, x in own.items() if multiplicity[x] <= 1 + spare]
                for h in candidates(possible, r):
                    removed = {own[w] for w in h}
                    assert len(removed) == r
                    blocks = core - removed
                    missing = {
                        v
                        for x in removed
                        for v in ROWS[x]
                        if v not in h and not blocks & FACETS[v]
                    }
                    counts[r] += repair(blocks, h, missing, spare)
    print(i, counts)
    assert i == 4947 and counts == Counter({0: 3, 2: 33, 3: 52})
    print("Every ordinary purchase is necessary, and exactly four pentads are missed.")


if __name__ == "__main__":
    main()
