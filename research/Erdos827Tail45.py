"""Integer checks for the last-three-point recovery lemma. Python 3.9+, standard library."""
from functools import lru_cache
from itertools import combinations
from math import comb

if not __debug__:
    raise SystemExit("Run without -O")


def check_truncation():
    """For each possible graph, count all induced matching partners as an upper bound."""
    shapes = [(s, cyclic) for s in range(2, 13)
              for cyclic in range(1 + (s >= 5))]

    def visit(free, start, edges):
        neighbors = [set() for _ in range(12)]
        for u, v in edges:
            neighbors[u].add(v)
            neighbors[v].add(u)
        m = sum(len(ns) == 2 for ns in neighbors)
        excess = 0
        for u, v in edges:
            forbidden = neighbors[u] | neighbors[v]   # includes both u and v
            k = sum(not (forbidden & {a, b}) for a, b in edges)
            excess += max(0, k - 5)
        assert excess <= 2 * m, (edges, excess, m)
        count = 1
        for i in range(start, len(shapes)):
            n, cyclic = shapes[i]
            if n <= free:
                offset = 12 - free
                new = [(offset + j, offset + (j + 1) % n)
                       for j in range(n - 1 + cyclic)]
                count += visit(free - n, i, edges + new)
        return count

    return visit(12, 0, [])


@lru_cache(None)
def partitions(n, lost):
    """Bit masks for pairs sharing a circle. Position 0 is the original point."""
    pairs = list(combinations(range(n + 1), 2))
    kept = [j + 1 for j in range(n) if not (lost >> j) & 1]
    masks = set()
    for bits in range(1 << len(kept)):
        side = {0: 0}
        side.update({j: (bits >> t) & 1 for t, j in enumerate(kept)})
        masks.add(sum(1 << t for t, (u, v) in enumerate(pairs)
                      if u in side and v in side and side[u] == side[v]))
    return masks


def packing(blockers, y):
    """Upper bound for 5*b_xy with fixed B type x and other endpoint y."""
    n = len(blockers)
    dp = {0: 0}
    for i in range(12):  # old labels other than x
        if i == y:
            continue
        options = {0: 0}  # this item may be absent
        for lost in range(1 << n):
            need = set()
            for j, edge in enumerate(blockers):
                if (lost >> j) & 1:
                    need.update(edge)
            count = len(need - {y, i})
            if count > 2:
                continue
            value = (5, 2, 1)[count]
            for mask in partitions(n, lost):
                options[mask] = max(options.get(mask, 0), value)
        new = {}
        for used, score in dp.items():
            for mask, value in options.items():
                if not (used & mask):
                    key = used | mask
                    new[key] = max(new.get(key, 0), score + value)
        dp = new
    return max(dp.values())


def main():
    print("Path/cycle multisets including empty:", check_truncation())
    for edges, expected in [
        ([(0, 1), (1, 2), (2, 0)], [27] * 3 + [18] * 9),
        ([(0, 1), (1, 2), (2, 3), (3, 0)], [18] * 4 + [11] * 8),
        ([(0, 1), (1, 2), (2, 3), (3, 4)], [15, 18, 19, 18, 15] + [11] * 7),
    ]:
        bounds = [packing(edges, y) for y in range(12)]
        assert bounds == expected
        assert sum(max(0, value - 18) for value in bounds) <= 27
        print(edges, bounds)
    for c in range(1, 14):
        for p in range(min(c, 6) + 1):
            for q in range(min(c, 6, c + 1 - p) + 1):
                assert comb(p, 2) + comb(q, 2) <= 3 * c
    totals = []
    for a in range(14):
        b = 13 - a
        bound = (15 * comb(a, 2) + 29 * a + 18 * (78 - comb(a, 2))
                 + 27 * b + 11 * (7 * a + 4 * b))
        for c in range(b + 1):
            touched = comb(13, 2) - comb(13 - c, 2)
            assert 5 * touched + 45 * c <= 18 * touched
        totals.append(bound)
    print("Q5 + 22M upper bounds indexed by a:", totals)
    assert max(totals) == 2549 < 2 * comb(13, 5)


if __name__ == "__main__":
    main()
