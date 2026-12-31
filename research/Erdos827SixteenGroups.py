"""Replay the thirteen-point example using exact arithmetic in Q(sqrt(5))."""

from collections import Counter
from itertools import combinations

from sympy import QQ, sqrt


def subtract(p, q):
    return p[0] - q[0], p[1] - q[1]


def cross(p, q):
    return p[0] * q[1] - p[1] * q[0]


def norm2(p):
    return p[0] ** 2 + p[1] ** 2


def verify():
    field = QQ.algebraic_field(sqrt(5))
    points = {
        "P": (field(-1), field(0)), "Q": (field(1), field(0)),
        "a": (field(-1), field(4)), "b1": (field(0), field.unit - field(2)),
        "b2": (field(0), field(1)),
    }
    curve = []
    for n in range(2, 10):
        t = field(n)
        label = f"c{n}"
        curve.append(label)
        points[label] = ((t + field(1) / t) / field(2), (t - field(1) / t) / field(2))

    radius2 = {}
    for triple in combinations(points, 3):
        a, b, c = (points[i] for i in triple)
        u, v = subtract(a, c), subtract(b, c)
        area2 = cross(u, v)
        assert area2, triple
        radius2[frozenset(triple)] = norm2(u) * norm2(v) * norm2(subtract(a, b)) / (4 * area2**2)

    for quad in combinations(points, 4):
        a, b, c, d = (points[i] for i in quad)
        u, v, w = (subtract(p, d) for p in (a, b, c))
        incircle = norm2(u) * cross(v, w) + norm2(v) * cross(w, u) + norm2(w) * cross(u, v)
        assert incircle, quad

    def good(labels):
        values = [radius2[frozenset(t)] for t in combinations(labels, 3)]
        return len(values) == len(set(values))

    def with_apex(apex, edge):
        return radius2[frozenset((*edge, apex))]

    anchors = [v for v in points if v not in ("P", "Q")]
    eligible = set()
    for triple in combinations(anchors, 3):
        if good((*triple, "P")) and good((*triple, "Q")) and all(
            with_apex("P", e) != with_apex("Q", e) for e in combinations(triple, 2)
        ):
            eligible.add(frozenset(triple))
    assert eligible == {frozenset(("a", b, c)) for b in ("b1", "b2") for c in curve}
    for t in (("P", "Q", "a"), ("P", "Q", "b1"), ("P", "a", "b2")):
        assert radius2[frozenset(t)] == field(5)

    counts = Counter()
    for five in combinations(points, 5):
        counts[("P" in five, "Q" in five, good(five))] += 1
    assert counts == {
        (True, True, False): 165, (True, False, True): 330,
        (False, True, True): 330, (False, False, True): 462,
    }

    groups = (("P", ("a", "b1", "c2")), ("Q", ("a", "b2", "c3")))
    side_tests = [(*t, apex, x) for apex, t in groups for x in anchors if x not in t]
    assert len({frozenset(s) for s in side_tests}) == 16 and all(map(good, side_tests))
    assert good(("a", "b1", "c2", "b2", "c3"))
    print(f"General position verified. Eligible triples: {len(eligible)}.")
    print(f"Five-set counts by (contains P, contains Q, good): {dict(counts)}")
    print("All 16 single-apex tests and the five-anchor union are good.")


if __name__ == "__main__":
    verify()
