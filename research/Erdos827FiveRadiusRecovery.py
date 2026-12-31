"""Exact controls for the five-point distance formulas and common rotation.
Standard library only. No search over coordinate grids or floating point.
"""

from collections import Counter
from fractions import Fraction as F
from itertools import combinations as C
from itertools import permutations, product
from math import prod
from pathlib import Path

from Erdos827SwitchSpectrum import X as sample13

if not __debug__:
    raise RuntimeError("Enable assertions")


def sub(x, y):
    return x[0] - y[0], x[1] - y[1]


def mul(x, y):
    return x[0] * y[0] - x[1] * y[1], x[0] * y[1] + x[1] * y[0]


def det(x, y):
    return x[0] * y[1] - x[1] * y[0]


def conj(x):
    return x[0], -x[1]


def norm(x):
    return x[0] ** 2 + x[1] ** 2


def dist(x, y):
    return norm(sub(x, y))


def area(a, b, c):
    return det(sub(b, a), sub(c, a))


def sqdiam(a, b, c):
    return dist(a, b) * dist(b, c) * dist(c, a) / area(a, b, c) ** 2


def normframe(a, b, t):
    x, y = mul(sub(t, a), conj(sub(b, a)))
    return x / dist(a, b), y / dist(a, b)


def sign(x):
    return (x > 0) - (x < 0)


def index(*args):
    return tuple(sorted(args))


def factorizations():
    # Verify the coefficient identity in Z[x0,y0,x1,y1,x2,y2].
    # Kronecker substitution, exponents of any single variable < 16.
    class Poly(dict):
        def __add__(self, other):
            r = Poly(self)
            for k, x in other.items():
                r[k] = r.get(k, 0) + x
                if r[k] == 0:
                    del r[k]
            return r

        def __sub__(self, other):
            return self + Poly({k: -v for k, v in other.items()})

        def __mul__(self, other):
            r = Poly()
            for k, x in self.items():
                for j, y in other.items():
                    r[k + j] = r.get(k + j, 0) + x * y
            return Poly({k: v for k, v in r.items() if v})

    one = Poly({0: 1})
    x = [Poly({16**i: 1}) for i in range(3)]
    y = [Poly({16**i: 1}) for i in range(3, 6)]
    u = [a * a + b * b for a, b in zip(x, y)]
    v = [u[i] - x[i] - x[i] + one for i in range(3)]
    a = [x[i - 2] * y[i - 1] - x[i - 1] * y[i - 2] for i in range(3)]
    b = [a[i] + y[i - 2] - y[i - 1] for i in range(3)]
    c = [
        y[i - 2]
        * y[i - 1]
        * (a[i] * b[i - 2] * b[i - 1] * u[i] + a[i - 2] * a[i - 1] * b[i] * v[i])
        for i in range(3)
    ]
    g = Poly()
    for i, j, k in permutations(range(3)):
        t = (u[i] - x[i]) * (x[j] + x[j] - one) * y[j] * y[k] * y[k]
        g = g + t if (j - i) % 3 == 1 else g - t
    for i in range(3):
        j, k = i - 2, i - 1
        assert c[i] - c[j] == y[k] * ((u[j] - x[j]) * y[i] - (u[i] - x[i]) * y[j]) * g
    print("polynomial identity: all three differences, determinant terms", len(g))


def solve_edge(c, r):
    if len(set(c)) == 1:
        return None
    assert len(set(c)) == 3
    y = [(r[i - 2] - r[i - 1]) / (c[i - 2] - c[i - 1]) for i in range(3)]
    assert y[2] != y[1]
    scale = (c[1] - c[2]) / (y[2] - y[1])
    assert scale > 0
    vals = [r[i] - scale * (y[i - 1] + y[i - 2] - y[i]) ** 2 / 4 for i in range(3)]
    assert min(vals) > 0 and len(set(vals)) == 1
    return vals[0]


def edge(P, a, b, rest):
    L = dist(P[a], P[b])
    Q = [normframe(P[a], P[b], P[t]) for t in rest]
    u = [norm(t) for t in Q]
    v = [dist(t, (1, 0)) for t in Q]
    h = [(u[i] - s) / t for i, (s, t) in enumerate(Q)]
    assert len(set(h)) == 3
    r = [sqdiam(P[a], P[b], P[t]) for t in rest]
    assert all(r[i] == L * (1 + h[i] ** 2) for i in range(3))
    A = [det(Q[i - 2], Q[i - 1]) for i in range(3)]
    B = [A[i] + Q[i - 2][1] - Q[i - 1][1] for i in range(3)]
    ratio = [A[i] / B[i] for i in range(3)]
    # Each quadratic root is multiplied out as an exact rational.  The two
    # summands below have the sign and square prescribed solely by input data.
    vals = []
    for i in range(3):
        j, k = i - 2, i - 1
        factor = Q[j][1] * Q[k][1] / (L * u[j] * u[k])
        vals.append((factor * ratio[i], factor * ratio[j] * ratio[k] * v[i] / u[i]))
        assert sign(vals[i][0]) == sign(A[i] * B[i] * Q[j][1] * Q[k][1])
    for i in range(3):
        j, k = i - 2, i - 1
        assert sign(vals[i][1]) == sign(vals[j][0] * vals[k][0])
        assert vals[i][0] ** 2 == sqdiam(P[b], P[rest[j]], P[rest[k]]) / sqdiam(
            P[a], P[rest[j]], P[rest[k]]
        ) / (r[j] * r[k])
        assert vals[i][1] ** 2 == vals[j][0] ** 2 * vals[k][0] ** 2 * r[i] ** 2
    c = [s + t for s, t in vals]
    out = solve_edge(c, r)
    assert out is None or out == L
    return out


def five(P, w):
    table = {e: edge(P, *e, [i for i in w if i not in e]) for e in C(w, 2)}
    m = sum(v is None for v in table.values())
    assert complete(table, w) == tuple(dist(P[i], P[j]) for i, j in C(w, 2))
    return m


def complete(table, w):
    missing = [e for e, t in table.items() if t is None]
    assert len(missing) <= 2 and len(set().union(*missing)) == len(missing) * 2
    if len(missing) == 2:
        (a, b), (c, d) = missing
        z = next(i for i in w if i not in (a, b, c, d))
        total = sum(table[index(i, j)] for i in (a, b) for j in (c, d))
        diff = 2 * sum(
            s * table[index(i, z)] for i, s in ((a, 1), (b, 1), (c, -1), (d, -1))
        )
        table[index(a, b)] = (total + diff) / 2
        table[index(c, d)] = (total - diff) / 2
    if len(missing) == 1:
        a, b = missing[0]
        o, i, j = [x for x in w if x not in (a, b)]

        def dot(x, y):
            return (
                table[index(o, x)]
                + table[index(o, y)]
                - (0 if x == y else table[index(x, y)])
            ) / 2

        m, n, l = dot(i, i), dot(j, j), dot(i, j)
        ab = (
            n * dot(a, i) * dot(b, i)
            + m * dot(a, j) * dot(b, j)
            - l * (dot(a, i) * dot(b, j) + dot(a, j) * dot(b, i))
        ) / (m * n - l * l)
        table[index(a, b)] = dot(a, a) + dot(b, b) - 2 * ab
    return tuple(table[e] for e in C(w, 2))


def sqrt_exact(x):
    from math import isqrt

    z = F(isqrt(x.numerator), isqrt(x.denominator))
    if z * z != x:
        raise ArithmeticError(
            "This control routine only accepts rational square products."
        )
    return z


def from_input_only(spectrum, flags):
    v = range(5)
    r = dict(zip(C(v, 3), spectrum, strict=True))
    eps = dict(zip(C(v, 4), flags, strict=True))
    table = {}
    for a, b in C(v, 2):
        w = [i for i in v if i not in (a, b)]
        R = [r[index(a, b, i)] for i in w]
        e = [eps[index(a, b, j, k)] for j, k in C(w, 2)][::-1]
        u = [r[index(b, j, k)] / r[index(a, j, k)] for j, k in C(w, 2)][::-1]
        c = []
        for i in range(3):
            j, k = i - 2, i - 1
            c.append(
                e[i] * sqrt_exact(u[i] / (R[j] * R[k]))
                + e[j] * e[k] * sqrt_exact(u[j] * u[k] / (R[j] * R[k]))
            )
        table[a, b] = solve_edge(c, R)
    return complete(table, v)


def add(a, b):
    return (a[0] + b[0], a[1] + b[1])


def partner(P, a, b, i, j):
    # Realized phase is 1. Reflect in the line normal to the hit equation.
    Q = {k: normframe(P[a], P[b], p) for k, p in enumerate(P) if k not in (a, b)}
    O = {k: (F(1, 2), (norm(t) - t[0]) / (2 * t[1])) for k, t in Q.items()}
    Z = {k: sub(Q[k], O[k]) for k in Q}
    B = sub(Z[i], Z[j])
    assert norm(B) > 0
    w = tuple(-v / norm(B) for v in mul(conj(B), conj(B)))
    assert norm(w) == 1
    D = {k: add(O[k], mul(w, Z[k])) for k in Q}
    assert dist(Q[i], Q[j]) == dist(D[i], D[j])
    if w == (1, 0):
        return None
    D[a] = (F(0), F(0))
    D[b] = (F(1), F(0))
    return [add(P[a], mul(sub(P[b], P[a]), D[k])) for k in range(len(P))]


def alternate_checks(P, pool, R, ok):
    v = range(len(P))
    summary = Counter()
    for (a, b), hits in pool.items():
        if index(a, b) not in ok:
            continue
        for i, j in hits:
            alt = partner(P, a, b, i, j)
            if alt is None:
                summary["tangent"] += 1
                continue
            if not all(area(*w) for w in C(alt, 3)):
                summary["coincident/collinear"] += 1
                continue
            S = {t: sqdiam(*(alt[k] for k in t)) for t in C(v, 3)}
            both = [k for k in v if k not in (a, b)]
            for k in both:
                assert S[index(a, b, k)] == R[index(a, b, k)]
            for k, l in C(both, 2):
                e, f = index(a, k, l), index(b, k, l)
                assert S[e] * R[f] == S[f] * R[e]
            for k in (a, b):
                assert S[index(k, i, j)] == R[index(k, i, j)]
            if any(
                area(x, y, z) * norm(t)
                - area(x, y, t) * norm(z)
                + area(x, z, t) * norm(y)
                - area(y, z, t) * norm(x)
                == 0
                for x, y, z, t in C(alt, 4)
            ):
                summary["cocircular"] += 1
                continue
            good = sum(len({S[t] for t in C(w, 3)}) == 10 for w in C(v, 5))
            summary["good" if good else "bad"] += 1
            if good:
                summary["least good"] = min(summary.get("least good", 56), good)
    print("other root by base and chord", sorted(summary.items()))


def active(P):
    v = range(len(P))
    R = {t: sqdiam(*(P[i] for i in t)) for t in C(v, 3)}
    assert all(len({R[t] for t in C(w, 3)}) < 10 for w in C(v, 5))
    marked = {w for w in C(v, 4) if len({R[t] for t in C(w, 3)}) == 1}
    edges = set()
    pool = {}
    single = set()
    unique = set()
    for T, U in C(R, 2):
        if R[T] != R[U] or set(T).isdisjoint(U):
            continue
        for t, u in ((T, U), (U, T)):
            for a in set(t) & set(u):
                for b in set(t) - set(u):
                    i, j = sorted(set(u) - {a})
                    if index(a, b, i, j) in marked:
                        continue
                    edges.add(index(a, b))
                    pool.setdefault(index(a, b), set()).add((i, j))
                    if len(set(t) & set(u)) == 2:
                        single.add((a, b, i, j))
    for a, b, i, j in single:
        alt = partner(P, a, b, i, j)
        assert alt is not None
        x = next(x for x in (i, j) if R[index(a, b, x)] == R[index(a, i, j)])
        other = i if j == x else j
        assert alt[other] == P[b]
        unique.add(index(a, b))
    print("shared hits collapsing the other root, bases", len(single), len(unique))
    N = [{j for j in v if j != i and index(i, j) not in edges} for i in v]
    assert max(len(N[i] & N[j]) for i, j in C(v, 2)) <= 2
    ok = []
    for a, b in edges:
        if any(
            edge(P, a, b, q) is not None
            for q in C([i for i in v if i not in (a, b)], 3)
        ):
            ok.append((a, b))
    alternate_checks(P, pool, R, ok)
    assert len(edges) - len(ok) <= len(v) // 2
    print("all-bad control, active bases, usable bases", len(edges), len(ok))


def count_bound():
    from math import comb

    g = (comb(11, 2) - 9) // 2
    positions = 4 * (1287 - 9 * g) - 18 * (2 * g)
    assert (g, positions) == (23, 3492)
    separation = (positions - 30 * 78 + 79) // 80
    assert separation == 15
    print(
        "marked sets upper, position lower, separation lower under contradiction hypotheses",
        g,
        positions,
        separation,
    )
    for n in [13]:
        feasible = []
        for e in range(comb(n, 2) + 1):
            d, k = divmod(2 * e, n)
            if (n - k) * comb(d, 2) + k * comb(d + 1, 2) <= 2 * comb(n, 2):
                feasible.append(e)
        assert max(feasible) == 35
        print(
            "max inactive, min active, min usable",
            max(feasible),
            comb(n, 2) - max(feasible),
            comb(n, 2) - max(feasible) - n // 2,
        )


def phase(P, a, b):
    Q = {i: normframe(P[a], P[b], p) for i, p in enumerate(P) if i != a and i != b}
    h = {i: (norm(t) - t[0]) / t[1] for i, t in Q.items()}
    O = {i: (F(1, 2), h[i] / 2) for i in Q}
    Z = {i: sub(Q[i], O[i]) for i in Q}
    zero = 0
    for i, j in C(Q, 2):
        s, t = Q[i], Q[j]
        p, q = sub(s, (1, 0)), sub(t, (1, 0))
        r = det(s, t) / det(p, q)
        # cot(theta_j-theta_i) recovered without irrational arithmetic
        cot = (1 + h[i] * h[j] - r * norm(p) * norm(q) / (s[1] * t[1])) / (h[i] - h[j])
        assert cot * det(p, q) == p[0] * q[0] + p[1] * q[1]
        ortho = len({sqdiam(*u) for u in C([(F(0), F(0)), (F(1), F(0)), s, t], 3)}) == 1
        assert (Z[i] == Z[j]) == ortho
        zero += ortho
        assert mul(Z[j], mul(O[i], (cot, -1))) == mul(Z[i], mul(O[j], (cot, 1)))
    return zero


def orthocenter_test(P):
    n = 0
    v = range(len(P))
    for T in C(v, 4):
        if len({sqdiam(*(P[i] for i in q)) for q in C(T, 3)}) != 1:
            continue
        for a, b in product(T, sorted(set(v) - set(T))):
            Q = {i: normframe(P[a], P[b], P[i]) for i in T if i != a}
            O = {i: (F(1, 2), (norm(z) - z[0]) / (2 * z[1])) for i, z in Q.items()}
            Z = {i: sub(Q[i], O[i]) for i in Q}
            assert len({mul(conj(Q[i]), Q[j])[0] for i, j in C(Q, 2)}) == 1
            assert any(mul(Q[i], Z[j]) != mul(Q[j], Z[i]) for i, j in C(Q, 2))
            n += 1
    return n


def rational(rows):
    return [tuple(map(F, t)) for t in rows]


def controls():
    sets = [
        rational(sample13),
        rational([(0, 0), (4, 0), (1, 2), (1, F(3, 2)), (3, 4), (2, -3)]),
    ]
    for line in (
        (Path(__file__).with_name("Erdos827DirectTrial.txt")).read_text().splitlines()
    ):
        if line.startswith("exact witness "):
            sets.append(
                [
                    (F(x, w), F(y, w))
                    for x, y, w in (
                        map(int, z.split(","))
                        for z in line[len("exact witness ") :].split(" | ")
                    )
                ]
            )
    for ts in [[2, -2, 3, 4, 5], [2, -2, 3, -3, 5]]:
        sets.append([(F(t), F(1, t)) for t in ts])
    counts = Counter()
    for P in sets:
        v = range(len(P))
        if len(P) == 8:
            active(P)
        assert all(area(*t) for t in C(P, 3))
        counts.update(five(P, w) for w in C(v, 5))
        hits = sum(phase(P, a, b) for a, b in C(v, 2))
        print(
            "control size, five-sets, orthocentric incidences",
            len(P),
            len(list(C(v, 5))),
            hits,
        )
    print("missing pairs per five-set", sorted(counts.items()))
    checks = sum(orthocenter_test(P) for P in sets)
    print("orthocenter rotation controls", checks)
    assert checks >= 8


def sharpness():
    spectra = set()
    shapes = set()
    flags = set()
    for signs in product((-1, 1), repeat=4):
        ts = [F(1)] + [
            s * t for s, t in zip(signs, [F(7, 4), F(8, 3), F(5, 4), F(24, 7)])
        ]
        P = [(t, 1 / t) for t in ts]
        assert five(P, range(5)) == 0
        r = tuple(sqdiam(*w) for w in C(P, 3))
        assert r[0] == r[5] == F(972725, 28224) and len(set(r)) == 9
        spectra.add(r)
        shapes.add(tuple(dist(*w) for w in C(P, 2)))
        flags.add(tuple(sign(prod(area(*t) for t in C(q, 3))) for q in C(P, 4)))
    assert {from_input_only(next(iter(spectra)), e) for e in flags} == shapes
    assert (len(spectra), len(shapes), len(flags)) == (1, 16, 16)
    print(
        "same labelled BAD table, shapes, convexity patterns",
        len(spectra),
        len(shapes),
        len(flags),
    )


if __name__ == "__main__":
    count_bound()
    factorizations()
    sharpness()
    controls()
