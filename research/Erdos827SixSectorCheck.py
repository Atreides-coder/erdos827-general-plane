"""Exact finite certificate for the six-point rainbow theorem on one sector.

Run alongside Erdos827SevenOrderCheck.py with ordinary Python 3. The imported
order check constructs all 47 surviving choices of collision apexes. Here
we exclude each using necessary linear and quadratic inequalities in the
five successive gaps between logarithms. No floating-point solver is used.
"""

from collections import Counter
from functools import lru_cache
from itertools import combinations, combinations_with_replacement
from math import gcd

from Erdos827SevenOrderCheck import patterns


def dot(u, v):
    return sum(a * b for a, b in zip(u, v))


def subtract(u, v):
    return tuple(a - b for a, b in zip(u, v))


def forms(apexes):
    units = [tuple(int(i == j) for i in range(5)) for j in range(5)]
    position = [tuple(int(k < j) for k in range(5)) for j in range(6)]
    rows = list(units)
    quadratics = []
    for omitted, apex in enumerate(apexes):
        a, b, c, d = (position[j] for j in range(6) if j not in (omitted, apex))
        left, right = subtract(b, a), subtract(d, c)
        excess = subtract(left, right)
        rows.extend([excess, subtract(right, excess)])
        # Q(g) = H*(d-b) - (L-H)*(T+a+b+c), after setting the smallest log to 0.
        total = tuple(sum(parts) for parts in zip(position[apex], a, b, c))
        quadratics.append((right, subtract(d, b), excess, total))
    return tuple(dict.fromkeys(rows)), quadratics


@lru_cache(maxsize=None)
def minors(a, b):
    return {(i, j): a[i] * b[j] - a[j] * b[i] for i, j in combinations(range(5), 2)}


@lru_cache(maxsize=None)
def normal(rows):
    """Signed 4-by-4 minors of four row vectors, expanded in 2-by-2 minors."""
    a, b, c, d = rows
    p, q = minors(a, b), minors(c, d)
    result = []
    for omitted in range(5):
        i, j, k, l = (t for t in range(5) if t != omitted)
        minor = (p[i, j] * q[k, l] - p[i, k] * q[j, l] + p[i, l] * q[j, k]
                 + p[k, l] * q[i, j] - p[j, l] * q[i, k] + p[j, k] * q[i, l])
        result.append((-1) ** omitted * minor)
    return tuple(result)


def rays(rows):
    """Vertices of the closed cone sliced by sum(gaps)=1, stored as integral rays."""
    result = set()
    for active in combinations(sorted(rows), 4):
        v = normal(active)
        if not any(v):
            continue
        # Direct kernel check is also a check on the cofactor signs.
        if any(dot(row, v) for row in active):
            raise ArithmeticError("Invalid minor expansion")
        if sum(v) < 0:
            v = tuple(-x for x in v)
        if all(x >= 0 for x in v) and all(dot(row, v) >= 0 for row in rows):
            scale = gcd(*v)
            result.add(tuple(x // scale for x in v))
    return sorted(result)


def polarization(form, u, v):
    """Q(u+v)-Q(u)-Q(v) for Q=(A.B)-(C.D), products of linear forms."""
    a, b, c, d = form
    return (dot(a, u) * dot(b, v) + dot(a, v) * dot(b, u)
            - dot(c, u) * dot(d, v) - dot(c, v) * dot(d, u))


def exclude(apexes):
    rows, quadratics = forms(apexes)
    generators = rays(rows)
    if not generators or any(all(dot(row, v) == 0 for v in generators) for row in rows):
        return "empty strict linear cone"
    pairs = tuple(combinations_with_replacement(generators, 2))
    values = [[polarization(q, u, v) for u, v in pairs] for q in quadratics]
    if any(max(row) <= 0 for row in values):
        return "one quadratic"
    if apexes == (1, 4, 3, 0, 5, 1):
        if all(a + 3 * b <= 0 for a, b in zip(values[2], values[5])):
            return "quadratic 2 plus three times quadratic 5"
    raise ArithmeticError(f"Unresolved pattern {apexes}")


if __name__ == "__main__":
    outcome = Counter(exclude(f) for f in patterns)
    print("Exact exclusions among the 47 order patterns:")
    for reason, count in outcome.items():
        print(f"  {count}: {reason}")
    if sorted(outcome.values()) != [1, 12, 34]:
        raise ArithmeticError("Unexpected exclusion counts")
