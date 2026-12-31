"""Exact checks for two simultaneously witnessed pairs on the base uX."""

from collections import Counter
from itertools import combinations

from sympy import QQ, sqrt


K = QQ.algebraic_field(sqrt(6))
U = (K(0), K(0))
X = (K(2), K(0))


def add(a, b):
    return a[0] + b[0], a[1] + b[1]


def minus(a, b):
    return a[0] - b[0], a[1] - b[1]


def dot(a, b):
    return a[0] * b[0] + a[1] * b[1]


def det(a, b):
    return a[0] * b[1] - a[1] * b[0]


def rotate(a, t):
    cos = K(1-t*t) / K(1+t*t)
    sin = K(2*t) / K(1+t*t)
    return cos*a[0] - sin*a[1], sin*a[0] + cos*a[1]


def base_center(z):
    # For (0,0), (2,0), and z.
    return K(1), (dot(z, z) - 2*z[0]) / (2*z[1])


def reflect_origin(c, e):
    # Second intersection of the circles through the origin centered at c and e.
    delta = minus(e, c)
    t = dot(c, delta) / dot(delta, delta)
    return 2*(c[0] - t*delta[0]), 2*(c[1] - t*delta[1])


def add_base_mates(points, labels, turns):
    for label, t in zip(labels, turns):
        m = base_center(points[label])
        points[label + "'"] = add(minus(X, m), rotate(m, t))


def rational_example():
    points = {"u": U, "X": X}
    centers = [(K(1), K(h)) for h in (2, -2, 3, -3)]
    left = [rotate(m, t) for m, t in zip(centers, (2, 3, 4, 5))]
    for label, m, c in zip(("v", "w", "p", "q"), centers, left):
        points[label] = add(m, c)
    points["a"] = reflect_origin(left[0], left[2])
    points["c"] = reflect_origin(left[1], left[3])
    points["b"] = add(X, reflect_origin(left[0], left[3]))
    points["e"] = add(X, reflect_origin(left[1], left[2]))
    add_base_mates(points, ("a", "b", "c"), (6, 7, 8))
    return points


def crossed_example(single=False):
    s = K.unit / 2
    points = {"u": U, "X": X, "v": (K(3), K(3)), "w": (K(3), K(-3)),
              "p": (3+s, s)}
    if single:
        points["m"] = add((K(2), K(-1)), rotate((K(1), K(2)), 4))
        points["l"] = add((K(4), K(1)), rotate((K(1), K(2)), 4))
        return points
    points["b"] = (3-s, s)
    m = base_center(points["p"])
    c, e = minus(points["p"], m), rotate(m, 2)
    points["q"] = add(minus(X, m), e)
    points["K"] = add(c, e)
    points["L"] = add(add(X, c), rotate(m, 3))
    points["N"] = add(add(X, e), rotate(m, 4))
    add_base_mates(points, ("b", "K", "L"), (5, 6, 7))
    return points


def verify(points, expected_rows, expected_pairs, expected_radii, totals=None):
    radius_sq = {}
    for triple in combinations(points, 3):
        a, b, c = (points[i] for i in triple)
        e, f = minus(a, c), minus(b, c)
        area = det(e, f)
        assert area, triple
        g = minus(e, f)
        radius_sq[frozenset(triple)] = dot(e, e)*dot(f, f)*dot(g, g)/(4*area**2)

    def r(*triple):
        return radius_sq[frozenset(triple)]

    good = redundant = total_matches = 0
    for quad in combinations(points, 4):
        a, b, c, d = (points[i] for i in quad)
        e, f, g = (minus(p, d) for p in (a, b, c))
        assert dot(e, e)*det(f, g) + dot(f, f)*det(g, e) + dot(g, g)*det(e, f), quad
        multiplicities = Counter(r(*t) for t in combinations(quad, 3))
        witnesses = sum(n*(n-1)//2 for n in multiplicities.values())
        if "u" in quad and "X" in quad:
            assert witnesses <= 1, quad
        good += witnesses == 0
        redundant += max(0, witnesses-1)
        total_matches += witnesses

    others = [i for i in points if i not in ("u", "X")]
    pairs = {frozenset((i, j)) for i, j in combinations(others, 2)
             if r("u", "X", i) == r("u", "X", j)}
    assert pairs == {frozenset(p) for p in expected_pairs}
    for i in others:
        values = []
        for endpoint in ("u", "X"):
            partners = [j for j in others if j != i and r(endpoint, i, j) == r("u", "X", i)]
            assert len(partners) <= 1
            values.append(partners[0] if partners else None)
        assert tuple(values) == expected_rows.get(i, (None, None)), (i, values)
    for i, value in expected_radii.items():
        assert r("u", "X", i) == value
    if totals:
        assert len(points) == 13 and (good, redundant, 390-total_matches) == totals
        neighbors = {t: set() for t in radius_sq}
        for edge in combinations(points, 2):
            by_radius = {}
            for i in points:
                if i in edge:
                    continue
                t = frozenset((*edge, i))
                peers = by_radius.setdefault(radius_sq[t], [])
                for peer in peers:
                    neighbors[peer].add(t)
                    neighbors[t].add(peer)
                peers.append(t)
                assert len(peers) <= 2
        full = {t for t, adjacent in neighbors.items() if len(adjacent) == 3}
        assert full == {frozenset(("u", "X", i)) for i in ("v", "w", "p", "q")}
        for i, j in [("v", "w"), ("w", "v"), ("p", "q"), ("q", "p")]:
            assert neighbors[frozenset(("u", "X", i))] & full == {frozenset(("u", "X", j))}
        assert sum(map(len, neighbors.values())) == 2*total_matches
        print(f"All 286 triangles: {total_matches} edges, 4 full triangles, induced graph 2K2")
    print(f"{len(points)} points, {len(pairs)} base pairs, {len(expected_rows)} bidirectional positions")


if __name__ == "__main__":
    verify(rational_example(), {"v": ("a", "b"), "w": ("c", "e"),
                                "p": ("a", "e"), "q": ("c", "b")},
           [("v", "w"), ("p", "q"), ("a", "a'"), ("b", "b'"), ("c", "c'")],
           {"v": K(5), "p": K(10)}, (698, 0, 373))
    verify(crossed_example(), {"v": ("p", "b"), "w": ("b", "p"),
                               "p": ("K", "L"), "q": ("K", "N")},
           [("v", "w"), ("p", "q"), ("b", "b'"), ("K", "K'"), ("L", "L'")],
           {"v": K(5), "p": 11 + 4*K.unit}, (699, 1, 373))
    verify(crossed_example(single=True), {"v": ("p", "l"), "w": ("m", "p")},
           [("v", "w")], {"v": K(5)})
