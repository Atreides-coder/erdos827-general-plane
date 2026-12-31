"""Exact tests for the shared-chord switching condition. No external packages."""

from fractions import Fraction as F
from itertools import combinations as C, product, permutations
from collections import Counter
from math import comb

if not __debug__:
    raise RuntimeError("Enable assertions")

X = [
    (0, 0),
    (1, 0),
    (-7, 2),
    (-7, 1),
    (1, 5),
    (F(29, 7), F(29, 7)),
    (F(7, 2), 7),
    (F(491, 185), F(1473, 185)),
    (F(36, 17), F(144, 17)),
    (3, 10),
    (4, 17),
    (5, 26),
    (6, 37),
]


def area(p, q, r):
    return (q[0] - p[0]) * (r[1] - p[1]) - (q[1] - p[1]) * (r[0] - p[0])


def dist(a, b):
    return sum((x - y) ** 2 for x, y in zip(a, b))


def p(a, b, c):
    return F(area(a, b, c) ** 2, dist(a, b) * dist(b, c) * dist(a, c))


def rows(T):
    a, b, c = (X[x] for x in T)
    for i, d in enumerate(X):
        if i in T:
            continue
        u, v, w = p(a, b, d), p(a, c, d), p(b, c, d)
        yield [u * u, v * v, w * w, -2 * v * w, -2 * u * w, -2 * u * v, 4 * u * v * w]


def rank(A, P=10007):
    basis = {}
    for r in A:
        row = [int(x.numerator) * pow(int(x.denominator), -1, P) % P for x in r]
        for j, t in enumerate(row):
            if not t:
                continue
            if j not in basis:
                basis[j] = [x * pow(t, -1, P) % P for x in row]
                break
            row[:] = [(x - t * y) % P for x, y in zip(row, basis[j])]
    return len(basis)


P = 10007


def norm(a):
    a = [x % P for x in a] if P else list(a)
    while a and a[-1] == 0:
        a.pop()
    return a


def mul(a, b):
    c = [0] * (len(a) + len(b))
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            c[i + j] += x * y
    return norm(c)


def gcd(a, b):
    while b:
        inv = pow(b[-1], -1, P) if P else F(1, b[-1])
        while len(a) >= len(b):
            h = len(a) - len(b)
            a = norm(a[:h] + [u - v * a[-1] * inv for u, v in zip(a[h:], b)])
        a, b = b, a
    if P:
        return a
    return [F(x, a[-1]) for x in a]


def quart(c, d, x, y):
    # T is squared length ratio
    a = x - d
    b = y - d
    u = d * d * (1 - c)
    v = x * y * (1 - d)
    z = [b * b, 2 * a * b - 4 * (u + v), a * a]
    out = mul(z, z)
    out += [0] * (5 - len(out))
    out[2] -= 64 * u * v
    return norm(out)


def cases():
    for x, y, z, w in product(range(1, 7), repeat=4):
        if 1 in [x, y] or 2 in [z, w] or x == y or z == w:
            continue
        seq = [u for u in (x, y, z, w) if u >= 3]
        if list(dict.fromkeys(seq)) != list(range(3, 3 + len(set(seq)))):
            continue
        yield x, y, z, w


def sample():
    V = range(len(X))
    assert len(X) == 13
    z = {}
    for T in C(V, 3):
        a, b, c = [X[i] for i in T]
        assert area(a, b, c)
        z[T] = p(a, b, c)
    for W in C(V, 4):
        assert len({z[t] for t in C(W, 3)}) == 4
        m = [[*X[i], X[i][0] ** 2 + X[i][1] ** 2, 1] for i in W]
        assert rank(m, 1000000007) == 4
    bad = []
    bad_windows = 0
    for W in C(V, 5):
        Vals = [(a, b) for a, b in C(C(W, 3), 2) if z[a] == z[b]]
        if Vals:
            bad_windows += 1
            bad += Vals
    assert sorted(bad) == sorted(
        [
            ((0, 1, 5), (0, 2, 3)),
            ((0, 1, 6), (1, 2, 3)),
            ((0, 1, 7), (0, 2, 4)),
            ((0, 1, 8), (1, 2, 4)),
        ]
    )
    assert bad_windows == len(bad) == 4
    assert len(set(z.values())) == 282
    print("GP, unmarked. Bad / good:", len(bad), comb(13, 5) - len(bad))
    print("Only equalities:", bad)
    for T in C(V, 3):
        m = list(rows(T))
        D = [dist(X[i], X[j]) for i, j in C(T, 2)]
        x, y, z1 = D
        sol = [
            x / (F(y) * z1),
            y / (F(x) * z1),
            z1 / (F(x) * y),
            F(1, x),
            F(1, y),
            F(1, z1),
            1,
        ]
        assert all(sum(a * b for a, b in zip(r, sol)) == 0 for r in m)
        assert rank([r[:6] for r in m], 1000000007) == 6
    print(
        "10-row systems: 286 exact solutions checked, 286 full column ranks on the first six columns"
    )
    s = [0, 0] + [p(*X[:2], d) for d in X[2:]]
    a = quart(s[2], s[3], s[5], s[6])
    b = quart(s[2], s[4], s[7], s[8])
    assert gcd(a, b) == [-F(53, 68), 1]
    print("Monic gcd of the two actual quartics: T - 53/68")


def check_counts():
    assert 4 * 1287 - 6 * 715 == 858
    assert 2 * 858 - 78 * 11 == 858
    assert (858 + 8) // 9 == 96
    assert (468 + 48) // 49 == 10
    assert 6 * 715 + 390 == 4 * 1170
    assert all(4 * (1287 - 9 * m) > 4680 + 10 * m + comb(m, 2) for m in range(10))
    assert 7 * 6 + 4 * 3 == 54 and 8 * 7 + 3 * 2 == 62
    assert comb(10, 4) - 7 * 9 - (45 * 2 + 10 * 9 / 4) > comb(8, 2)
    assert (2 * 55 - 60) == 50 and (468 + 49) // 50 == 10
    print(
        "Unmarked all-bad threshold: 858 double edges, 858 incident edge pairs, >=96 centers with a pair"
    )


def check_cases():
    global P
    P = 10007
    L = [pow(i, -1, P) for i in (2, 3, 5, 7, 11, 13, 17)]
    hist = Counter()
    for x, y, z, w in cases():
        a = quart(L[0], L[1], L[x], L[y])
        b = quart(L[0], L[2], L[z], L[w])
        assert len(a) == len(b) == 5
        assert len(gcd(a, b)) == 1
        hist[x != z and y != w] += 1
    assert hist == {True: 18, False: 9}
    print(
        "Nonidentity checks, unrestricted / all clean:", sum(hist.values()), hist[True]
    )


def spectrum():
    global P
    P = 2**61 - 1

    def mod(r):
        return r.numerator * pow(r.denominator, -1, P) % P

    s = [0, 0] + [mod(p(*X[:2], d)) for d in X[2:]]
    assert len(set(s[2:])) == 11
    hits = []
    for c in range(2, 13):
        V = set(range(2, 13)) - {c}
        polys = {}
        for d in V:
            m = [1]
            for x, y in permutations(V - {d}, 2):
                f = quart(s[c], s[d], s[x], s[y])
                assert len(f) == 5
                m = mul(m, f)
            polys[d] = m
        for d, e in C(V, 2):
            u = gcd(polys[d], polys[e])
            if len(u) > 1:
                assert (c, d, e) == (2, 3, 4) and len(u) == 3
                for r in [F(53, 68), F(68, 53)]:
                    t = mod(r)
                    assert (u[0] + u[1] * t + u[2] * t * t) % P == 0
                hits.append((c, d, e, len(u) - 1))
    assert hits == [(2, 3, 4, 2)]
    print("Base 01, all 495 pairs of products, nonconstant gcds (c,d,e,degree):", hits)


if __name__ == "__main__":
    P = 0
    sample()
    check_counts()
    check_cases()
    spectrum()
