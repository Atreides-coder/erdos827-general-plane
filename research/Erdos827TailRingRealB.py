"""Exact real witness for the second seven-point pattern. No floating point."""
from collections import Counter
from itertools import combinations as C
from Erdos827TailRing import (
    D, I, J, O, Q, U, cross, direction, half, one, rank, val, zero,
)


def branch(parameters, t):
    a, b, r, q = (
        direction(D(x, tuple(one if j == k else zero for j in range(4))))
        for k, x in enumerate((*parameters, t))
    )
    A, B, C0, G = U, a, U + a - b, U - b + r
    v = -(G - B) / (G - B).cn() * q / a
    W = (G - A + v * A.cn() - q * G.cn()) / (v - q)
    E = G + q * (W - G.cn())

    def choice(Y, X, i):
        L = X - Y
        return (Y + X) * half - U + i * L * Q((L.n().inv() - D(val(1, 4))).sqrt())

    F, D0 = choice(E, A, -J), choice(C0, E, J)
    return (A, B, C0, D0, E, F, G), (D0 + F - E + U - G).n() - O


classes = ("012 015 026 045 123 234 345 356", "016 046", "156 456")


def cls(indices):
    name = "".join(map(str, sorted(indices)))
    return next((i for i, group in enumerate(classes) if name in group.split()), name)


def marked(T):
    return len(set(map(cls, C(T, 3)))) < 4


def check_shape(P):
    radii = {}
    for a, b, c in C(range(7), 3):
        p, q = P[a] - P[c], P[b] - P[c]
        s = cross(p, q)
        assert s.x.nz()
        radii[a, b, c] = (p.n() * q.n() * (p - q).n() / (D(val(4)) * s * s)).x
    for a, b, c, d in C(P, 4):
        assert cross((a - c) * (b - d), (a - d) * (b - c)).x.nz()
    for X, Y in C(radii, 2):
        if cls(X) != cls(Y):
            assert (radii[X] - radii[Y]).nz()
    assert len(set(map(cls, radii))) == 26
    print("GP: 35 area tests, 35 circle tests. Distinct radius classes: 26")
    counts = Counter()
    for W in C(range(7), 5):
        assert len(set(map(cls, C(W, 3)))) < 10
        counts[sum(map(marked, C(W, 4)))] += 1
    assert counts == {0: 5, 1: 3, 2: 12, 3: 1}
    print("bad pentads by mark count", dict(sorted(counts.items())))
    for name, L, pairs in [
        ("23.75", (0, 3, 1, 2, 4, 5), "023=123 123=134 023=025 025=045 134=145"),
        ("27.108", (6, 1, 2, 0, 5, 4), "023=123 123=134 013=035 014=045 023=345"),
    ]:
        for pair in pairs.split():
            u, v = pair.split("=")
            assert cls(L[int(i)] for i in u) == cls(L[int(i)] for i in v)
        for z in (4, 5):
            W = (*L[:4], L[z])
            assert sum(map(marked, C(W, 4))) == 2
        print(name, "using old indices", L, "OK")


def main():
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    X = (val(5, 8), val(-1, 4), val(3, 2))
    lo, hi = val(-957949121704, 10**12), val(-957949121700, 10**12)
    assert branch(X, lo)[1].x.l > 0 > branch(X, hi)[1].x.h
    P, g = branch(X, I(lo.l, hi.h))
    assert val(-363, 100).h < g.v[3].l <= g.v[3].h < val(-362, 100).l
    print("opposite signs, -3.63 < derivative < -3.62")
    check_shape(P)
    assert rank(P, g) == {3: 35}


if __name__ == "__main__":
    main()
