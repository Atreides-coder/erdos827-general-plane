"""Exact integer check of the zero-hit star bound. Run with python3 Erdos827ZeroHit.py."""
from collections import Counter
from itertools import combinations
from math import comb

if not __debug__:
    raise SystemExit("Run without -O")


def shapes(n, smallest=(2, False)):
    """All multisets of paths or cycles on n active graph vertices, triangles allowed."""
    if n == 0:
        yield ()
        return
    for m in range(2, n + 1):
        for cycle in (False, True):
            piece = (m, cycle)
            if piece < smallest or (cycle and m < 3):
                continue
            for rest in shapes(n - m, piece):
                yield (piece,) + rest


def edges_of(shape):
    edges = []
    quads = []
    start = 0
    for length, cycle in shape:
        stop = start + length
        edges.extend((v, v + 1) for v in range(start, stop - 1))
        if cycle:
            edges.append((start, stop - 1))
            if length == 4:
                quads.append(frozenset(range(start, stop)))
        start = stop
    return edges, quads


def analyze(shape):
    edges, quads = edges_of(shape)
    active = Counter(y for edge in edges for y in edge if any(y not in e for e in edges))
    wedges, panels = set(), set()
    for e, f in combinations(edges, 2):
        vertices = frozenset(e + f)
        if len(vertices) == 3:
            wedges.add(vertices)
            panels.update(vertices | {i} for i in range(12) if i not in vertices)
        else:
            panels.add(vertices)
    # A monochromatic triangle blocks a given triple only once.
    return active, wedges, panels, quads


def score(h, H, wedges, panels):
    degree = Counter()
    loss = 0
    for triple in wedges:
        high = triple & H
        if not high:
            loss += 3
        elif len(high) == 1:
            (a,) = high
            degree.update((a, b) for b in triple - high)
    # (12-h)-1 is odd for even h. Each LH base's first lost position is then free.
    if h % 2:
        loss += sum(degree.values()) // 2
    else:
        loss += sum(v // 2 for v in degree.values())
    return sum(max(0, 2 - len(W & H)) for W in panels) - loss


def check(h):
    n = 12 - h
    need = 2 * comb(n, 4) + h * comb(n, 3) - (n - 2) * comb(n, 2) - n * h * ((n - 1) // 2)
    upper = [0] * (2 * n + 1)
    without_quad = 0
    one_high = set()
    count = 0
    for used in range(3, 13):
        for shape in shapes(used):
            active, wedges, panels, quads = analyze(shape)
            # Isolates outside 0..used-1 are interchangeable.
            for choose in range(max(0, h + used - 12), min(h, used) + 1):
                for part in combinations(range(used), choose):
                    H = frozenset(part) | frozenset(range(used, used + h - choose))
                    d = sum(active[i] for i in active if i not in H)
                    v = score(h, H, wedges, panels)
                    upper[d] = max(upper[d], v)
                    if h == 4 and d == 16 and all(A & H for A in quads):
                        without_quad = max(without_quad, v)
                    if h == 4 and d == 16 and v >= need:
                        profile = tuple(sorted(sum(W & H == {y} for W in panels) for y in H))
                        one_high.add(profile)
                    count += 1
    assert upper[0] == 0
    dp = [0]
    while dp[-1] < need:
        j = len(dp)
        dp.append(max(dp[j - d] + upper[d] for d in range(1, min(j, 2 * n) + 1)))
    print('h', h, 'profiles', count, 'single_color', upper)
    print('target', need, 'first_cost', len(dp) - 1, 'last_two_bounds', dp[-2:])
    print('dp', dp)
    assert len(dp) - 1 == [34, 30, 26, 20, 16][h]
    if h == 4:
        split = max(dp[d] + dp[16 - d] for d in range(1, 16))
        print('h=4: split budget', split, 'single color without all-low C4', without_quad)
        assert split < need and without_quad < need
        print('h=4: one-high cover profiles', sorted(one_high))
        assert one_high and all(profile[1] <= 15 for profile in one_high)


if __name__ == '__main__':
    for h in range(5):
        check(h)
