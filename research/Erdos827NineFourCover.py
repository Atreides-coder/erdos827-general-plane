"""Verify a four-support cover that passes the mod-3 rank obstruction.

Requires SymPy. This is a certificate about one abstract pattern, which
the last check shows cannot be realized by nine points in general position.
"""

from collections import Counter
from itertools import combinations, product

from sympy import Matrix, ZZ
from sympy.polys.matrices.normalforms import smith_normal_decomp


# Each abcd records the proposed equality R(abc) = R(abd).
WITNESSES = """
0127 0247 0368 0413 0568 0614 0746 0816
1246 1308 1438 1504 1647 1735 1825
2316 2436 2513 2605 2738 2804
3467 3504 3615 3706 3867
4578 4658 4712 4807
5617 5723 5823
6724 6827
7805
"""


def edge(a, b):
    return tuple(sorted((a, b)))


def check():
    points = range(9)
    pairs = list(combinations(points, 2))
    witnesses = [tuple(map(int, item)) for item in WITNESSES.split()]
    assert [(a, b) for a, b, _, _ in witnesses] == pairs
    supports = {frozenset(witness) for witness in witnesses}
    assert len(supports) == 36
    triangles = {
        frozenset((a, b, third))
        for a, b, c, d in witnesses
        for third in (c, d)
    }
    assert len(triangles) == 72
    covers = Counter(
        sum(support <= set(five) for support in supports)
        for five in combinations(points, 5)
    )
    assert covers == {1: 92, 2: 15, 3: 18, 4: 1}

    rows = []
    for a, b, c, d in witnesses:
        positive = (edge(a, c), edge(a, d))
        negative = (edge(b, c), edge(b, d))
        rows.append([int(pair in positive) - int(pair in negative) for pair in pairs])
    matrix = Matrix(rows)
    diagonal, left, right = [
        part.to_Matrix()
        for part in smith_normal_decomp(matrix.to_DM().convert_to(ZZ))
    ]
    assert left * matrix * right == diagonal
    assert abs(left.det()) == abs(right.det()) == 1
    factors = [abs(int(value)) for value in diagonal.diagonal()]
    assert factors == [1] * 27 + [2] * 7 + [12, 0]
    assert set(right.col(35)) in ({1}, {-1})

    # After removing common rotation, exponents are multiples of 1/12.
    modulus = 12
    columns = [
        ([int(value) * (modulus // factor) for value in right.col(j)], factor)
        for j, factor in enumerate(factors)
        if factor > 1
    ]
    stars = [[j for j, pair in enumerate(pairs) if i in pair] for i in points]
    checked = 0
    for coefficients in product(*(range(factor) for _, factor in columns)):
        angles = [
            sum(c * value for c, value in zip(coefficients, column)) % modulus
            for column in zip(*(column for column, _ in columns))
        ]
        assert any(len({angles[j] for j in star}) < 8 for star in stars)
        checked += 1
    assert checked == 1536
    print("Cover multiplicities:", dict(sorted(covers.items())))
    print("Direction ranks over Q and F3: 35 and 34")
    print("Direction assignments forcing three collinear points:", checked)


if __name__ == "__main__":
    assert __debug__
    check()
