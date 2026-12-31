"""All classes of at most five triangles, represented by vertex incidence columns.
No geometry assumed. python3 Erdos827CrossOldCharges.py
"""
from collections import Counter
from itertools import combinations


def classes(m):
    # Columns of size >= 2 first, in nondecreasing index order with repetition.
    options = [col for size in range(m, 1, -1)
               for col in combinations(range(m), size)]
    pairs = [list(combinations(col, 2)) for col in options]

    def visit(start, cols, size, h, joint):
        if len(cols) + sum(3 - x for x in size) <= 13:
            yield cols + [(i,) for i in range(m) for _ in range(3 - size[i])]
        for idx in range(start, len(options)):
            col = options[idx]
            if any(size[i] >= 3 for i in col):
                continue
            if any(joint[p] >= 2 for p in pairs[idx]):
                continue
            nh = h + sum(joint[p] for p in pairs[idx])
            if nh > 2:
                continue
            yield from visit(idx, cols + [col], [x + (i in col)
                                               for i, x in enumerate(size)],
                             nh, joint + Counter(pairs[idx]))
    yield from visit(0, [], [0] * m, 0, Counter())


def stats(cols, m):
    columns = list(map(set, cols))
    triangles = [{x for x, t in enumerate(columns) if i in t} for i in range(m)]
    assert all(len(t) == 3 for t in triangles)
    q = h = c = 0
    for a, b in combinations(triangles, 2):
        common = len(a & b)
        assert common < 3
        h += common == 2
        if common == 1:
            q += 1
            c += sum(len(columns[x] | columns[y]) == m
                     for x in a - b for y in b - a)
    return h, q, c


if __name__ == '__main__':
    assert __debug__
    print('m h tables max(4c+2q-15m)')
    for m in range(1, 6):
        count = Counter()
        bound = {}
        for cols in classes(m):
            h, q, c = stats(cols, m)
            assert h <= 2
            error = 4 * c + 2 * q - 15 * m
            assert error <= 0 and (not h or error < 0)
            count[h] += 1
            bound[h] = max(bound.get(h, -999), error)
        for h in sorted(count):
            print(m, h, count[h], bound[h])
