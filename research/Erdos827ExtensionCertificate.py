"""Classify all extensions on xy = 1 of the eight points P(±2), ..., P(±5).

The coordinates below are squared parameter magnitudes of (t, 1/t).
The 15 possible equations are quadratics in the squared magnitude of a ninth
point. Each branch has a small prime certifying that no two different new
magnitudes can coexist. The classification uses integer and finite field
arithmetic only. Run with Python 3 without the -O flag.
"""

from itertools import combinations, product
from math import isqrt


def collisions(quartet):
    """The 15 possible one-common-vertex collisions, as quadratics in the new square."""
    if len(quartet) != 4 or len(set(quartet)) != 4:
        raise ValueError("Expected four distinct squared magnitudes")
    equations = []
    for i in quartet:
        for j in quartet:
            if i == j:
                continue
            k, l = [v for v in quartet if v not in (i, j)]
            a = k * l * (1 + i * j)
            b = j * (1 + i * k) * (1 + i * l) * (1 + k * l)
            equations.append((a, a * (i + j) - b, a * i * j))
    i = quartet[0]
    for j in quartet[1:]:
        k, l = [v for v in quartet if v not in (i, j)]
        a = k * l * (1 + i * j)
        b = i * j * (1 + k * l)
        equations.append((a - b, a * (i + j) - b * (k + l), a * i * j - b * k * l))
    return equations


def resultant(f, g):
    c, b, a = f
    z, y, x = g
    return (a * z - c * x) ** 2 - (a * y - b * x) * (b * z - c * y)


def polynomial_product(factors, prime):
    value = [1]
    for factor in factors:
        out = [0] * (len(value) + len(factor) - 1)
        for i, x in enumerate(value):
            for j, y in enumerate(factor):
                out[i + j] = (out[i + j] + x * y) % prime
        value = out
    return value


def trim(f):
    while f and f[-1] == 0:
        f.pop()
    return f


def monic_gcd(f, g, prime):
    f, g = trim(f[:]), trim(g[:])
    while g:
        while f and len(f) >= len(g):
            k = len(f) - len(g)
            multiplier = f[-1] * pow(g[-1], -1, prime) % prime
            for j, coefficient in enumerate(g):
                f[k + j] = (f[k + j] - multiplier * coefficient) % prime
            trim(f)
        f, g = g, f
    scale = pow(f[-1], -1, prime)
    return [x * scale % prime for x in f]


def check_original_ten():
    prime = 227
    assert all(prime % k != 0 for k in range(2, isqrt(prime) + 1))
    first = collisions([4, 9, 16, 25])
    # F(4,9,E)=F(4,16,25) is the first fixed-apex equation.
    assert first[0] == tuple(5 * c for c in (2960, -4700137, 106560))
    roots = [e for e in range(prime) if sum(v * e**i for i, v in enumerate(first[0])) % prime == 0]
    assert roots == [48, 49] and first[0][-1] % prime != 0
    for e, expected in zip(roots, (163, 205)):
        second = collisions([9, 16, 25, e])
        value = 1
        for f, g in product(first, second):
            value = value * resultant(f, g) % prime
        a = polynomial_product(first, prime)
        b = polynomial_product(second, prime)
        assert value == expected and a[-1] and b[-1]
        assert monic_gcd(a, b, prime) == [1]
        print(f"E = {e}: resultant product = {value} modulo {prime}, monic gcd = 1")


def classify_extensions():
    anchors = (4, 9, 16, 25)
    factors = collisions(anchors)
    triples = list(combinations(anchors, 3))
    # One row per factor, in the order returned by collisions: prime and
    # index of an anchor triple (lexicographic order, zero based).
    certificates = [
        (227, 3), (163, 3), (191, 3), (251, 2), (239, 2),
        (211, 2), (191, 1), (359, 1), (311, 1), (181, 0),
        (179, 0), (163, 0), (173, 3), (149, 3), (149, 2),
    ]
    assert len(certificates) == len(factors) == 15
    assert all(resultant(f, g) for f, g in combinations(factors, 2))
    positive_roots = 0
    for (c, b, a), (prime, index) in zip(factors, certificates):
        discriminant = b * b - 4 * a * c
        assert a and c and discriminant > 0 and isqrt(discriminant) ** 2 != discriminant
        if a * c < 0:
            positive_roots += 1
        elif a * b < 0:
            positive_roots += 2

        assert all(prime % k for k in range(2, isqrt(prime) + 1))
        roots = [u for u in range(prime) if (a * u * u + b * u + c) % prime == 0]
        assert a % prime and len(roots) == 2
        base = polynomial_product(factors, prime)
        assert len(base) == 31 and base[-1]
        for u in roots:
            mixed = polynomial_product(collisions((*triples[index], u)), prime)
            assert len(mixed) == 31 and mixed[-1]
            assert monic_gcd(base, mixed, prime) == [1]
    assert positive_roots == 27
    print("15 disjoint irreducible quadratics; 27 positive irrational roots.")
    print("For every branch both reductions give a degree-30 pair with gcd 1.")
    print("54 possible ninth points, 27 ten-point completions, no eleven-point extension.")


if __name__ == "__main__":
    assert __debug__
    check_original_ten()
    classify_extensions()
