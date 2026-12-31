"""Exhaustive rational-slope rank-one check for Erdos 827.
See Erdos827-有理七锚的两个独立方向.md for the reduction.
Only the standard library, no modular or floating-point computation.
"""

import math

if not __debug__:
    raise RuntimeError("Please enable assertions")
from fractions import Fraction as R
from itertools import product, combinations, permutations


def add(*ps):
    return tuple(map(sum, zip(*ps)))


def neg(p):
    return (-p[0], -p[1])


def sub(p, q):
    return add(p, neg(q))


def bar(p):
    return (p[0], -p[1])


def mul(p, q):
    return (p[0] * q[0] - p[1] * q[1], p[0] * q[1] + p[1] * q[0])


def N(p):
    return p[0] ** 2 + p[1] ** 2


def div(p, q):
    a = mul(p, bar(q))
    n = N(q)
    return tuple(R(t, n) for t in a)


def h(p, q):
    a = sub(p, q)
    return div(a, bar(a))


A = 0, 0
O = 1, 0
i = 0, 1
t = R(3, 5), R(4, 5)


def Hmake(B):
    vals = {}
    p = O
    for j in range(B + 1):
        for x in [1, -1]:
            k = p if x == 1 else bar(p)
            for u in range(4):
                vals[k] = (x * j, u)
                k = mul(k, i)
        p = mul(p, t)
    return vals


def seeds(B=3):
    U = Hmake(B)
    H = Hmake(3)
    for b, w, d in product(U, repeat=3):
        if w == O or b == w or d == O or b == d:
            continue
        P, Q = add(O, b), add(w, d)
        if P == A or Q == A or Q == P or N(P) == N(Q) or h(A, P) == h(A, Q):
            continue
        e = h(P, Q)
        if e not in H:
            continue
        yield P, Q, b, w, d


def gcd(a, b):
    return math.gcd(a, b)


def pt(p):
    a, b = p
    L = math.lcm(a.denominator, b.denominator)
    return int(a * L), int(b * L), L


# H is represented by primitive Cartesian directions, modulo sign.
def directions(B):
    x, y = 1, 0
    L = set()
    for e in range(B + 1):
        for a, b in [(x, y), (x - y, x + y)]:
            for U, V in [(a, b), (b, a)]:
                for z in [1, -1]:
                    if U or V:
                        L.add(
                            (U, V * z)
                            if U > 0 or U == 0 and V * z > 0
                            else (-U, -V * z)
                        )
        x, y = 2 * x - y, x + 2 * y
    assert len(L) == 4 * (2 * B + 1)
    return L


def diff(A, B):
    a, b, c = A
    x, y, z = B
    return a * z - x * c, b * z - y * c


def slope_allowed(A, B):
    x, y = diff(A, B)
    if not (x or y):
        return False
    n = (x * x + y * y) // (gcd(x, y) ** 2)
    while n % 5 == 0:
        n //= 5
    return n in [1, 2]


# Bound the gap in the six-term concurrency identity for A,B,C.
def scale(C):
    a, b, c = C
    s = abs(a) + abs(b) + abs(c) + abs(a - c) + abs(b)
    d = 4 * s * s
    B = 0
    while 5 ** (B + 1) <= d:
        B += 1
    return B * 5


def cross(a, b):
    return a[0] * b[1] - a[1] * b[0]


def dot(a, b):
    return a[0] * b[0] + a[1] * b[1]


def gp(a):
    for A, B, C in combinations(a, 3):
        if not cross(diff(A, B), diff(A, C)):
            return False
    for A, B, C, D in combinations(a, 4):
        u, v = diff(A, C), diff(B, C)
        r, s = diff(A, D), diff(B, D)
        if cross(u, v) * dot(r, s) == cross(r, s) * dot(u, v):
            return False
    return True


def candidates(C):
    L = directions(scale(C))
    T = set()
    A = 0, 0, 1
    B = 1, 0, 1
    for (a, b), (x, y) in product(L, repeat=2):
        if not b * y:
            continue
        det = a * y - b * x
        if not det:
            continue
        if det < 0:
            y, det = -y, -det
        g = gcd(y, det)
        P = a * (y // g), b * (y // g), det // g
        if slope_allowed(C, P) and gp([A, B, C, P]):
            T.add(P)
    return sorted(T)


def radius(A, B, C):
    # Squared radius using integer homogeneous coordinates.
    a, b, c = diff(B, C), diff(A, C), diff(A, B)
    return R(N(a) * N(b) * N(c), 4 * cross(a, b) ** 2 * A[2] ** 2 * B[2] ** 2)


def bad(L):
    return all(
        len({radius(*T) for T in combinations(s, 3)}) < 10 for s in combinations(L, 5)
    )


def solve(C):
    T = candidates(C)
    base = [(0, 0, 1), (1, 0, 1), C]
    G = [[] for t in T]
    for a, b in combinations(range(len(T)), 2):
        if (
            slope_allowed(T[a], T[b])
            and gp(base + [T[a], T[b]])
            and bad(base + [T[a], T[b]])
        ):
            G[a].append(b)
    n = [0] * 5

    def dfs(X, V):
        n[len(X)] += 1
        assert len(X) < 4, (C, [T[i] for i in X])
        for j in V:
            L = base + [T[i] for i in X + [j]]
            if len(X) >= 2 and not (gp(L) and bad(L)):
                continue
            dfs(X + [j], [i for i in G[j] if i in V])

    dfs([], list(range(len(T))))
    return n


def scal(L):
    return [
        T
        for T in combinations(L, 3)
        if len({N(sub(x, y)) for x, y in combinations(T, 2)}) == 3
    ]


def normal(T):
    return min(
        (r[0].denominator + r[1].denominator, abs(r[0]) + abs(r[1]), pt(r))
        for p, q, z in permutations(T)
        for r in [div(sub(z, p), sub(q, p)), bar(div(sub(z, p), sub(q, p)))]
    )


def triseed(S):
    T = scal(S)
    assert T, S
    return min(normal(t) for t in T)[2]


def run():
    L = set()
    n = isos = shared = single = 0
    for P, Q, b, w, d in seeds():
        n += 1
        S = [A, P, Q]
        assert gp(list(map(pt, S)))
        if scal(S):
            L.add(triseed(S))
            continue
        isos += 1
        # Common chord, other endpoint 1+w.
        J = S + [add(O, w)]
        if gp(list(map(pt, J))):
            L.add(triseed(J))
            shared += 1
        # Just one common vertex. Use only the first circle's second label.
        for y in {d, div(w, d), div(d, w)} | set(Hmake(3)):
            T = add(O, y)
            J = S + [T]
            if slope_allowed(pt(T), pt(Q)) and gp(list(map(pt, J))):
                L.add(triseed(J))
                single += 1
    print(
        "seeds, isosceles, shared and single-vertex continuations",
        n,
        isos,
        shared,
        single,
    )
    res = [0] * 5
    for T in sorted(L):
        r = solve(T)
        print(T, scale(T), r)
        res = [x + y for x, y in zip(r, res)]
    print("counts adding 0,1,2,3,4 points", res)
    assert res == [20, 872, 1614, 81, 0]


if __name__ == "__main__":
    run()
