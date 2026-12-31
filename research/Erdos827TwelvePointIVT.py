"""Rational inequalities for the one-variable twelve-point construction.

F is four times the squared circumradius. The accompanying proof uses the
intermediate value theorem on [5/64, 2/25]. No numerical root is required.
"""

from collections import Counter
from fractions import Fraction as Q
from itertools import combinations_with_replacement
from math import prod


def score(x, y, z):
    return (1 + x*y) * (1 + x*z) * (1 + y*z) / (x*y*z)


def main():
    assert __debug__
    x, y, z = Q(1, 16), Q(1, 2), Q(4)
    k = score(x, y, z)
    assert k == Q(495, 16)
    left, right = Q(5, 64), Q(2, 25)
    endpoints = [
        (left, "1.968", "1.969", "10.207", "10.208"),
        (right, "1.868", "1.869", "10.386", "10.387"),
    ]
    for b, *bounds in endpoints:
        d_lo, d_hi, f_lo, f_hi = map(Q, bounds)
        assert score(y, b, d_lo) > k > score(y, b, d_hi)
        assert score(z, b, f_lo) < k < score(z, b, f_hi)

    assert score(x, Q("1.969"), Q("10.208")) < k
    assert score(x, Q("1.868"), Q("10.386")) > k
    intervals = [(x, x), (left, right), (y, y), (Q("1.868"), Q("1.969")),
                 (z, z), (Q("10.207"), Q("10.387"))]
    assert all(a[1] < b[0] for a, b in zip(intervals, intervals[1:]))
    counts = Counter()
    for indices in combinations_with_replacement(range(6), 4):
        if max(Counter(indices).values()) > 2:
            continue
        lo, hi = [prod(intervals[i][j] for i in indices) for j in (0, 1)]
        assert hi < Q("0.97") or lo > Q("1.09")
        counts[sum(i >= 3 for i in indices), hi < 1] += 1
    table = [(counts[j, True], counts[j, False]) for j in range(5)]
    assert table == [(6, 0), (21, 0), (27, 9), (1, 20), (0, 6)]
    print("Both brackets and the sign change are exact; common 4R² = 495/16.")
    print("Admissible squared-magnitude products below/above one:", table)


if __name__ == "__main__":
    main()
