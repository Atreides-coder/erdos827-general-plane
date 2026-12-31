"""Pure integer check of the two six-anchor tables. No coordinate assumption."""
from collections import Counter, defaultdict
from itertools import combinations
from math import gcd

GROUP = {0, 1, 3}
SLOTS = ((0, 1, 2, 4, 3, 6, 5), (1, 4, 3, 2, 0, 6, 5))
LABELS = range(13)


def face(i, j, k):
    return tuple(sorted((i, j, k)))


def build_table():
    colors = {}
    for side, slots in enumerate(SLOTS):
        assert set(slots) == set(range(7))
        for i, j in combinations(range(6), 2):
            for k, slot in enumerate(slots):
                observer = 6 * (1 - side) + k if k != 6 else 12
                residue = (i + j - slot) % 7
                crossed = int((i in GROUP) != (j in GROUP))
                color = (side, residue) if residue else (2, crossed ^ side)
                tri = face(6 * side + i, 6 * side + j, observer)
                assert tri not in colors
                colors[tri] = color
    assert len(colors) == 210
    assert set(Counter(colors.values()).values()) == {15}
    return colors


def unique_trees(colors):
    windows = defaultdict(list)
    for x, y in combinations(colors, 2):
        if colors[x] == colors[y]:
            support = tuple(sorted(set(x) | set(y)))
            assert len(support) >= 5  # No shared edge.
            if len(support) == 5:
                windows[support].append((x, y))
    hist = Counter(map(len, windows.values()))
    assert hist == {1: 618, 2: 162}
    print('windows with one or two labels:', dict(sorted(hist.items())))
    selected = set()
    for color in sorted(set(colors.values())):
        group = sorted(x for x in colors if colors[x] == color)
        seen = {group[0]}
        while len(seen) < len(group):
            for x in group:
                if x in seen:
                    continue
                candidates = [tuple(sorted(set(x) | set(y))) for y in seen]
                candidates = [w for w in candidates if len(windows.get(w, ())) == 1]
                if candidates:
                    w = min(candidates)
                    assert w not in selected
                    selected.add(w)
                    seen.add(x)
                    break
            else:
                raise AssertionError(('disconnected', color, seen))
    print('distinct supports selected:', len(selected))
    assert len(selected) == 196


def rank(rows, n):
    """Fraction-free row elimination over the integers."""
    pivots = {}
    for row in rows:
        while True:
            j = next((j for j in range(n) if row[j]), None)
            if j is None:
                break
            if j not in pivots:
                pivots[j] = row
                if len(pivots) == n:
                    return n
                break
            reference = pivots[j]
            row = [reference[j]*s-row[j]*t for s, t in zip(row, reference)]
            factor = gcd(*row)
            if factor:
                row = [s//factor for s in row]
    return len(pivots)


def previous_tests(colors, size):
    # A unique unused face-color in a row immediately forces its observer
    # weight to zero. Only fully labeled observers can remain.
    counts = Counter()
    for anchors in combinations(LABELS, size):
        edges = list(combinations(anchors, 2))
        observers = [p for p in LABELS if p not in anchors and
                     all(face(i, j, p) in colors for i, j in edges)]
        counts[len(observers)] += 1
        if not observers:
            continue
        equations = []
        for color in sorted(set(colors.values())):
            vals = {e: [int(colors[face(*e, p)] == color) for p in observers]
                    for e in edges}
            if size == 4:
                equations.extend([[x-y for x, y in zip(vals[e], vals[edges[0]])]
                                  for e in edges[1:]])
            else:
                for a, b, c, d in combinations(anchors, 4):
                    for i, j in [((a, c), (b, d)), ((a, d), (b, c))]:
                        equations.append([x+y-z-t for x, y, z, t in
                                          zip(vals[a, b], vals[c, d], vals[i], vals[j])])
        assert rank(equations, len(observers)) == len(observers)
    print('anchor size', size, 'full column rank, by observer count:', dict(sorted(counts.items())))


if __name__ == '__main__':
    table = build_table()
    print('faces and colors:', len(table), len(set(table.values())))
    unique_trees(table)
    previous_tests(table, 4)
    previous_tests(table, 5)
