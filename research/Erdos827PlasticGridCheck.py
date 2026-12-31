"""Exact ten-point construction on xy=1 for the root rho>1 of rho³=rho+1."""

from functools import lru_cache
from itertools import combinations, product


@lru_cache(None)
def trace(exponent):
    """Coefficients of rho**n + rho**(-n) in the basis 1, rho, rho²."""
    positive = negative = (1, 0, 0)
    for _ in range(abs(exponent)):
        a, b, c = positive
        positive = (c, a + c, b)
        a, b, c = negative
        negative = (b - a, c, a)
    return tuple(x + y for x, y in zip(positive, negative))


def four_radius_squared(triangle):
    a, b, c = [exponent for exponent, _ in triangle]
    return tuple(map(sum, zip(trace(a), trace(b), trace(c), trace(a + b + c))))


def main():
    assert __debug__
    points = list(product((-9, -5, -4, -2, 6), (-1, 1)))
    four = list(combinations(points, 4))
    five = list(combinations(points, 5))
    assert len(four) == 210 and len(five) == 252
    assert all(sum(e for e, _ in subset) != 0 for subset in four)
    left = ((-9, 1), (-5, 1), (6, 1))
    right = ((-5, 1), (-4, 1), (-2, 1))
    assert four_radius_squared(left) == four_radius_squared(right) == (4, 8, 10)
    for subset in five:
        assert len({four_radius_squared(triple) for triple in combinations(subset, 3)}) < 10
    print("210 four-point subsets nonconcyclic; all 252 five-point subsets have a collision.")


if __name__ == "__main__":
    main()
