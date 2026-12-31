"""Exclude the old-anchor limits at the imaginary Pasch boundary.

Calculations use two symbolic gaps a,b. Every division by t below is checked
as an identity before specialization to a=2,b=3.
"""

from collections import Counter
from itertools import combinations

import sympy as sp


A, B, U, V = sp.symbols("a b U V")
M = A*B
ZERO = (0, 0, 0)
ONE = (1, 0, 0)
CENTRAL = {A: 2, B: 3}

# For each signs of the two means, an old label at the target and a signed
# quartet. All points in the quartet have the negative sign.
WINDOWS = {
    (1, 1): ((0, "0134"), (1, "0125"), (2, "1234"), (3, "0234")),
    (1, -1): ((0, "0125"), (1, "0134"), (4, "1234"), (2, "0234")),
    (-1, 1): ((4, "0345"), (5, "1345"), (1, "0125"), (0, "0134")),
    (-1, -1): ((5, "0345"), (3, "1345"), (1, "0134"), (0, "0125")),
}


CROSS_WINDOWS = {
    (1, 1): ("0124", ("--+-", "+---", "---+", "-+--")),
    (1, -1): ("0123", ("---+", "+---", "--+-", "-+--")),
    (-1, 1): ("0125", ("-++-", "----", "+---", "---+")),
    (-1, -1): ("0125", ("-+--", "---+", "+-+-", "----")),
}
CROSS_LIMITS = ((1, 7), (-1, 7), (5, 5), (-5, 5))


def scale(factor, jet):
    return tuple(factor*q for q in jet)


def sub(a, b):
    return tuple(x-y for x, y in zip(a, b))


def add(a, b):
    return tuple(x+y for x, y in zip(a, b))


def mul(*jets):
    out = ONE
    for a in jets:
        out = tuple(sum(out[j]*a[k-j] for j in range(k+1)) for k in range(3))
    return out


def inverse(a):
    x, y, z = a
    return 1/sp.sympify(x), -y/x**2, y*y/x**3-z/x**2


def minus_position(var, point):
    return sub((var, 0, 0), point)


def parameters(sigma, tau):
    e = sigma*tau
    c = sigma*(B*B+1)/(B*B-1)+tau*(A*A+1)/(A*A-1)
    w = -3*c+sp.Rational(1-e, 2)
    stable = (0, c)
    return (
        ((-1, sigma), stable), ((1, sigma), stable),
        ((tau, -1), stable), ((-tau, -sigma), (e-1, w-e+1)),
        ((-tau, -sigma), (e+1, w+e)), ((tau, 1), stable),
    )


def data(sigma, tau):
    """Return the two-term Taylor data in the moving scale eta/sqrt(a*b)."""
    anchor_parameters = []
    points = []
    squares = []
    for (i, j), (c, d) in parameters(sigma, tau):
        q = A**i*B**j
        x = A**((i+1)//2)*B**((j+1)//2)
        root = scale(x, (1, c/2, d/2-c*c/8))
        dual = scale(M, inverse(root))
        points.append((sub(root, dual), add(root, dual)))
        anchor_parameters.append(root)
        squares.append(scale(q, (1, c, d)))
    return anchor_parameters, points, squares


def signed(sigma, tau, labels, signs):
    pars, points, squares = data(sigma, tau)
    roots = [scale(e, pars[i]) for i, e in zip(labels, signs)]
    anchors = [tuple(scale(e, p) for p in points[i]) for i, e in zip(labels, signs)]
    old = {}
    for i, j, k in combinations(range(4), 3):
        x, y, z = (squares[labels[l]] for l in (i, j, k))
        old[i, j, k] = scale(M/4, mul(
            sub(ONE, mul(x, y)), sub(ONE, mul(x, z)), sub(ONE, mul(y, z)),
            inverse(mul(x, y, z))))
    return roots, anchors, old


def window_equations(sigma, tau, labels, signs):
    pars, anchors, old = signed(sigma, tau, labels, signs)
    pairs = tuple(combinations(range(4), 2))
    normalized = {}
    numerators = {}
    areas = {}
    for i, j in pairs:
        reciprocal = scale(M, inverse(mul(pars[i], pars[j])))
        normalized[i,j] = add(ONE, reciprocal), sub(ONE, reciprocal)
        dx, dy = normalized[i,j]
        a, b = anchors[i]
        c, d = anchors[j]
        numerators[i,j] = scale(-1, mul(dx, dy, minus_position(U, a),
                                        minus_position(U, c), minus_position(V, b),
                                        minus_position(V, d)))
        area = sub(mul(dy, minus_position(U, a)), mul(dx, minus_position(V, b)))
        areas[i,j] = mul(area, area)

    for i, j in pairs:
        for k in (i, j):
            triangle = tuple(l for l in range(4) if l == k or l not in (i, j))
            yield sub(numerators[i,j], mul(areas[i,j], old[triangle]))
    for i, j, k in combinations(range(4), 3):
        for apex, b, c in ((i,j,k), (j,i,k), (k,i,j)):
            dx, dy = normalized[tuple(sorted((apex,b)))]
            ex, ey = normalized[tuple(sorted((apex,c)))]
            u, v = anchors[b]
            x, y = anchors[c]
            yield sub(mul(dx, ex, minus_position(V, v), minus_position(V, y)),
                      mul(dy, ey, minus_position(U, u), minus_position(U, x)))
    for j in range(1, 4):
        k, l = (i for i in range(1, 4) if i != j)
        yield sub(mul(numerators[0,j], areas[k,l]), mul(numerators[k,l], areas[0,j]))


def certify_window(sigma, tau, limit, quartet, signs):
    point = dict(zip((U, V), limit))
    orders = []
    for jet in window_equations(sigma, tau, quartet, signs):
        for order, value in enumerate(jet):
            central = sp.expand(sp.sympify(value).subs(CENTRAL))
            if central == 0:
                assert sp.cancel(value) == 0, (sigma, tau, limit, quartet, order)
                continue
            assert central.subs(point) != 0, (sigma, tau, limit, quartet, order)
            orders.append(order)
            break
        else:
            raise AssertionError("No nonzero coefficient through order two")
    assert len(orders) == 27
    return Counter(orders)


def verify():
    for (sigma, tau), targets in WINDOWS.items():
        _, points, _ = data(sigma, tau)
        for root_label, labels in targets:
            center = tuple(jet[0].subs(CENTRAL) for jet in points[root_label])
            counts = certify_window(sigma, tau, center, tuple(map(int, labels)), (-1,)*4)
            print((sigma, tau), root_label, labels, sorted(counts.items()), flush=True)
    print("All old-anchor limits are excluded.", flush=True)
    for (sigma, tau), (labels, options) in CROSS_WINDOWS.items():
        for limit, text in zip(CROSS_LIMITS, options, strict=True):
            signs = tuple(1 if sign == "+" else -1 for sign in text)
            counts = certify_window(sigma, tau, limit, tuple(map(int, labels)), signs)
            print((sigma, tau), limit, labels, text, sorted(counts.items()), flush=True)
    print("All remaining intersection limits are excluded.", flush=True)


if __name__ == "__main__":
    assert __debug__
    verify()
