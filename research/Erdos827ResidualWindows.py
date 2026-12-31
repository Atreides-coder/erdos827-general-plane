"""Exact local checks and the optional twelve-line sweep for Erdős #827.

Run with Python 3.10+ and --sweep to include the finite matching bound.
Only the Python standard library is needed.
"""

import argparse
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations
from math import comb


def area(a, b, c):
    return (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])


def squared_length(a, b):
    return sum((x - y) ** 2 for x, y in zip(a, b))


def radius_table(points):
    assert len(set(points)) == len(points)
    values = {}
    for triple in combinations(range(len(points)), 3):
        a, b, c = (points[i] for i in triple)
        det = area(a, b, c)
        assert det != 0
        num = squared_length(a, b) * squared_length(b, c) * squared_length(c, a)
        values[triple] = Fraction(num, 4 * det**2)
    for a, b, c, d in combinations(points, 4):
        assert (squared_length(d, a) * area(d, b, c)
                - squared_length(d, b) * area(d, a, c)
                + squared_length(d, c) * area(d, a, b)) != 0
    return values


def induced_capacity(edges):
    """Count two-edge induced matchings via components of a degree-two graph."""
    neighbors = defaultdict(set)
    for a, b in edges:
        neighbors[a].add(b)
        neighbors[b].add(a)
    assert all(len(group) <= 2 for group in neighbors.values())
    double = {v for v, group in neighbors.items() if len(group) == 2}
    middle = sum(a in double and b in double for a, b in edges)
    cycles = Counter()
    todo = set(neighbors)
    while todo:
        root = todo.pop()
        group = {root}
        stack = [root]
        while stack:
            v = stack.pop()
            for w in neighbors[v] & todo:
                todo.remove(w)
                group.add(w)
                stack.append(w)
        if group <= double:
            cycles[len(group)] += 1
    count = comb(len(edges), 2) - len(double) - middle + 3 * cycles[3] + 2 * cycles[4]
    if len(neighbors) <= 12:
        assert 2 * count <= 5 * len(edges) + 2 * len(double) + 6 * cycles[3] + 4 * cycles[4]
    return count


def window_report(points):
    """Point 0 is Q. All witnesses are restricted to their actual four old labels."""
    r = radius_table(points)
    anchors = range(1, len(points))
    edge_colors = defaultdict(list)
    for e in combinations(anchors, 2):
        edge_colors[r[(0, *e)]].append(e)
    induced = Counter()
    for edges in edge_colors.values():
        count = 0
        for e, f in combinations(edges, 2):
            union = set(e + f)
            if len(union) == 4 and sum(set(g) <= union for g in edges) == 2:
                induced[tuple(sorted(union))] += 1
                count += 1
        assert count == induced_capacity(edges)

    totals = Counter()
    for window in combinations(anchors, 4):
        old = {r[t] for t in combinations(window, 3)}
        new = [r[(0, *e)] for e in combinations(window, 2)]
        if len(old) < 4:
            continue
        totals["old_good"] += 1
        if any(len({r[t] for t in combinations((0, *triple), 3)}) < 4
               for triple in combinations(window, 3)):
            totals["bad_four"] += 1
        elif old.intersection(new):
            totals["hit_only"] += 1
        else:
            multiplicity = induced[window]
            assert multiplicity == 6 - len(set(new))
            totals["U"] += 1
            totals["usable_pairs"] += multiplicity
            totals["overlap"] += max(0, multiplicity - 1)
            totals["good_with_Q"] += int(multiplicity == 0)
    totals["capacity"] = sum(induced.values())
    totals["lost"] = totals["capacity"] - totals["usable_pairs"]
    assert totals["good_with_Q"] == (totals["old_good"] - totals["bad_four"]
        - totals["hit_only"] - totals["capacity"] + totals["lost"] + totals["overlap"])
    if len(points) == 13:
        good = Counter()
        for five in combinations(range(13), 5):
            if len({r[t] for t in combinations(five, 3)}) == 10:
                good[0 in five] += 1
        assert good[True] == totals["good_with_Q"]
        totals["good_without_Q"] = good[False]
        assert totals["old_good"] >= 189
    return dict(totals)


def check_controls():
    F = Fraction
    control = [(0, 0), (4, 0), (1, 2), (1, F(3, 2))]
    assert set(radius_table(control).values()) == {F(65, 16)}
    overlap = [(0, 0), (F(336, 221), F(120, 221)), (-F(32, 85), F(144, 85)),
               (F(352, 493), F(48, 493)), (F(1456, 901), -F(840, 901))]
    report = window_report(overlap)
    assert report["U"] == 1 and report["overlap"] == 2 and report["good_with_Q"] == 0
    print("Three opposite pairs on one remaining window:", report)
    # Test the same local overlap inside a full 13-point set in general position.
    extended = overlap + [(x, x**2 + 3) for x in range(2, 10)]
    print("All 1287 subsets of the extended control:", window_report(extended))


def check_cyclic_identity():
    def operator(h):
        coeff = [0] * 11
        for j in range(11):
            for k in range(h + 1):
                coeff[(h * j + k) % 11] += (-1)**j * (1 if k in (0, h) else 2)
        assert all(x % 2 == 0 for x in coeff)
        return [x // 2 for x in coeff]

    expected = [2] * 11
    for i in (5, -5):
        expected[i] -= 2
        for j in (5, -5):
            expected[(i + j) % 11] -= 2
    assert [x + y for x, y in zip(operator(3), operator(7))] == expected
    print("Eleven-line cyclic identity verified")


def matchings(options, available, skipped):
    """List adjacent swaps covering each selected line once, not each slot."""
    if available.bit_count() == skipped:
        yield ()
        return
    pivot = available & -available
    for pos, pair in options:
        if pair & pivot and pair & available == pair:
            for rest in matchings(options, available ^ pair, skipped):
                yield ((pos, pair),) + rest
    if skipped:
        yield from matchings(options, available ^ pivot, skipped - 1)


def check_sweep(sizes, depth, budget):
    """Overapproximate simultaneous crossings on a shrinking circle.

    The initial order has two copies of the same 12 labels. Rotation and
    relabeling allow a first crossing at slots 0 and 1. During the first
    nine layers every line has later crossings, so no endpoints disappear.
    """
    counts = Counter()
    full = (1 << 12) - 1

    def search(slots, used_edges, previous_windows, remaining, loss, level):
        counts[level] += 1
        if level == depth:
            raise AssertionError("A sweep survived the proposed bound")
        options = []
        for pos, left in enumerate(slots):
            right = slots[(pos + 1) % 24]
            pair = left | right
            if left != right and pair not in used_edges:
                options.append((pos, pair))
        for size in set(remaining):
            after = list(remaining)
            after.remove(size)
            for moves in matchings(options, full, 12 - 2 * size):
                if level == 0 and not any(pos == 0 for pos, _ in moves):
                    continue
                edges = {pair for _, pair in moves}
                windows = {a | b for a, b in combinations(edges, 2)}
                cost = loss + len(previous_windows & windows)
                if cost > budget:
                    continue
                new_slots = slots.copy()
                for i, _ in moves:
                    j = (i + 1) % 24
                    new_slots[i], new_slots[j] = new_slots[j], new_slots[i]
                search(new_slots, used_edges | edges, previous_windows | windows,
                       after, cost, level + 1)

    search([1 << i for i in range(12)] * 2, set(), set(), sizes, 0, 0)
    print("Surviving prefixes:", [counts[i] for i in range(depth + 1)])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sweep", action="store_true")
    args = parser.parse_args()
    check_cyclic_identity()
    check_controls()
    if args.sweep:
        check_sweep([6] * 11, 4, 165)
        check_sweep([6] * 10 + [5, 1], 9, 2)
