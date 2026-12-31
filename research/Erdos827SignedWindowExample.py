"""Exact example separating a signed slice from its individual windows."""

from itertools import combinations, product

from sympy import QQ, Rational, sqrt


def subtract(a, b):
    return tuple(x - y for x, y in zip(a, b))


def wedge(a, b):
    return a[0] * b[1] - a[1] * b[0]


def norm(a):
    return a[0] ** 2 + a[1] ** 2


def area(a, b, c):
    return wedge(subtract(b, a), subtract(c, a))


def circle_test(a, b, c, d):
    return (area(a, b, c) * (norm(d) - norm(a))
            + area(a, d, b) * (norm(c) - norm(a))
            + area(a, c, d) * (norm(b) - norm(a)))


def score(a, b, c):
    return (norm(subtract(a, b)) * norm(subtract(a, c)) * norm(subtract(b, c))
            / area(a, b, c) ** 2)


def check_coverage():
    labels = frozenset(range(6))
    windows = {}
    for omitted in labels:
        paired = labels - {omitted}
        for quartet in combinations(sorted(paired), 4):
            for signs in product((1, -1), repeat=4):
                window = quartet, signs
                windows[window] = windows.get(window, 0) + 1
    assert len(windows) == 240 and set(windows.values()) == {2}

    # The twelve-point base and the windows with X are disjoint.
    automatically_bad = len(tuple(combinations(range(12), 4))) - len(windows)
    assert automatically_bad == 255
    assert len(tuple(combinations(range(12), 5))) + automatically_bad + len(windows) == 1287


def check_example():
    radical = sqrt(Rational(3203475, 301106))
    field = QQ.algebraic_field(radical)
    x = field.from_sympy(radical)
    y = -field.convert(Rational(43, 110)) * x
    assert x * y != field.one
    positive = (2, 3, 4, 5)
    p = {t: (field.convert(t), field.convert(Rational(1, t)))
         for t in (*positive, *(-i for i in positive))}
    points = (*p.values(), (x, y))
    assert len(set(points)) == 9
    assert all(area(*triple) for triple in combinations(points, 3))
    assert all(circle_test(*quadruple) for quadruple in combinations(points, 4))

    bad = set()
    for signs in product((1, -1), repeat=4):
        window = [p[t * s] for t, s in zip(positive, signs)] + [(x, y)]
        scores = {triple: score(*(window[i] for i in triple))
                  for triple in combinations(range(5), 3)}
        ties = [pair for pair in combinations(scores, 2) if scores[pair[0]] == scores[pair[1]]]
        if ties:
            assert ties == [((0, 1, 4), (0, 2, 4))]
            bad.add(signs)
    assert bad == {(s, s, s, t) for s, t in product((1, -1), repeat=2)}
    assert all({signs[i] for signs in bad} == {1, -1} for i in range(4))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    check_coverage()
    check_example()
    print("Six deletion tables give 240 distinct windows, each appearing twice.")
    print("The exact example passes eight signed slices, with four bad and twelve good windows.")
