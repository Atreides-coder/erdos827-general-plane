"""No eighth point for the five rational-angle heptads of Erdos827RationalDirections.py.
Requires python-flint. Exact resultants for low-degree seeds, certified by a
degree-one prime, leading coefficients and characteristic-zero multiplicities.
"""

if not __debug__:
    raise RuntimeError("Run without -O")
from flint import fmpq_poly as Q, fmpq_mpoly_ctx, nmod_poly as M
from itertools import permutations, combinations as ch
from collections import Counter
import math
import sys
from pathlib import Path
from ast import literal_eval

K = fmpq_mpoly_ctx.get(("s", "t"))
s, t = K.gens()
p = 1000009001 if "--second-prime" in sys.argv else 1000000081
while True:
    if (p - 1) % 30 == 0 and all(p % d for d in range(2, math.isqrt(p) + 1)):
        break
    p += 1

z = next(
    q
    for i in range(2, 1000)
    if pow((q := pow(i, (p - 1) // 30, p)), 30, p) == 1
    and all(pow(q, k, p) != 1 for k in range(1, 30))
)
q = Q([0, 1])
f = q**8 + q**7 - q**5 - q**4 - q**3 + q + 1
assert q**30 % f == 1
assert (z**8 + z**7 - z**5 - z**4 - z**3 + z + 1) % p == 0


def lift(a):
    return K.from_dict({(i, 0): c for i, c in enumerate(a) if c})


F = lift(f)


def inv(a):
    g, b, c = a.xgcd(f)
    assert g == 1
    return b % f


def pts(arr):
    ed = dict(zip(ch(range(7), 2), arr))
    P = [(0 * q, 0 * q), (q**0, q**0)]
    for i in range(2, 7):
        a, b = (q ** ed[k, i] % f for k in [0, 1])
        w = (1 - b) * inv(a - b) % f
        P.append((a * w % f, w))
    for (i, j), k in ed.items():
        a, b = P[i]
        c, d = P[j]
        assert (a - c - (b - d) * q**k) % f == 0
    return P


def red(A):
    return A % F


def proj(A, B, red=red):
    # Resultant in w, nominal degrees 1,2 and 1,2,4.
    # Universal integer polynomial identity checked in verify_formulas().
    assert len(A) == 2 or len(A) == 3
    n = len(B) - 1
    if len(A) == 2:
        c, a = A
        return red(sum(y * (-c) ** i * a ** (n - i) for i, y in enumerate(B)))
    c, b, a = A
    if len(B) == 2:
        h, g = B
        return red(a * h * h - b * g * h + c * g * g)
    if len(B) == 3:
        h, g, d = B
        return red((a * h - c * d) ** 2 - (b * h - c * g) * (a * g - b * d))
    if n == 4:
        d, e, g, h, i = B
        return red(
            a**4 * d**2
            - a**3 * b * d * e
            - 2 * a**3 * c * d * g
            + a**3 * c * e**2
            + a**2 * b**2 * d * g
            + 3 * a**2 * b * c * d * h
            - a**2 * b * c * e * g
            + 2 * a**2 * c**2 * d * i
            - 2 * a**2 * c**2 * e * h
            + a**2 * c**2 * g**2
            - a * b**3 * d * h
            - 4 * a * b**2 * c * d * i
            + a * b**2 * c * e * h
            + 3 * a * b * c**2 * e * i
            - a * b * c**2 * g * h
            - 2 * a * c**3 * g * i
            + a * c**3 * h**2
            + b**4 * d * i
            - b**3 * c * e * i
            + b**2 * c**2 * g * i
            - b * c**3 * h * i
            + c**4 * i**2
        )
    raise AssertionError(n)


def verify_formulas():
    ring = fmpq_mpoly_ctx.get(("a", "b", "c", "d", "e", "g", "h", "i", "x"))
    a, b, c, d, e, g, h, i, x = ring.gens()
    for A in ([c, b], [c, b, a]):
        for B in ([d, e], [d, e, g], [d, e, g, h, i]):
            u = sum(y * x**j for j, y in enumerate(A))
            v = sum(y * x**j for j, y in enumerate(B))
            assert proj(A, B, lambda z: z) == u.resultant(v, 8)


def polprod(A, B):
    C = [0 * s] * (len(A) + len(B) - 1)
    for i, x in enumerate(A):
        for j, y in enumerate(B):
            C[i + j] += x * y
    return [red(z) for z in C]


def sub(A, B):
    return [red(x - y) for x, y in zip(A, B)]


def times(A, v):
    return [red(v * x) for x in A]


def subradius(E, G):
    a, b = E
    c, d = G
    return sub(polprod(a, d), polprod(b, c))


def setup(arr):
    P = pts(arr)
    N = range(7)
    H = {}
    for i, j, k in ch(N, 3):
        a, b = P[i]
        c, d = P[j]
        u, v = P[k]
        H[i, j, k] = (
            -(a - c)
            * (b - d)
            * (a - u)
            * (b - v)
            * (c - u)
            * (d - v)
            * inv(((a - c) * (b - v) - (b - d) * (a - u)) ** 2 % f)
            % f
        )
    good = [T for T in ch(N, 4) if len({str(H[v]) for v in ch(T, 3)}) == 4]
    assert len(good) > 21
    E = {}
    for i, j in ch(N, 2):
        a, b = map(lift, P[i])
        c, d = map(lift, P[j])
        E[i, j] = (
            [
                red(r * (a - c) * (b - d) * (t - a) * (t - c))
                for r in [b * d, -b - d, 1]
            ],
            times(
                polprod(
                    [(t - a) * (b - d) + (a - c) * b, -(a - c)],
                    [(t - a) * (b - d) + (a - c) * b, -(a - c)],
                ),
                -1,
            ),
        )
    shifts = {}
    S = set()
    for i, j in E:
        for k in set(N) - {i, j}:
            a, b = map(lift, P[i])
            c, d = map(lift, P[j])
            u, v = map(lift, P[k])
            C = (a - u) * (d - v)
            D = (b - v) * (c - u)
            shifts["O", i, j, k] = [
                red((t - a) * C * (-d) + (t - c) * D * b),
                red((t - a) * C - (t - c) * D),
            ]
            S.add(("O", i, j, k))
    for i in N:
        for j, k in ch(sorted(set(N) - {i}), 2):
            a, b = map(lift, P[i])
            c, d = map(lift, P[j])
            u, v = map(lift, P[k])
            C = red((a - c) * (a - u))
            D = red((b - d) * (b - v))
            shifts["H", i, j, k] = [
                red((t - c) * (t - u) * D - C * d * v),
                red((d + v) * C),
                -C,
            ]
            S.add(("H", i, j, k))
    rows = []
    for T in good:
        row = []
        for i, j, k in ch(T, 3):
            for v in [i, j, k]:
                a, b = sorted(set([i, j, k]) - {v})
                row.extend([("O", a, b, v), ("H", v, a, b)])
        for e, g in ch(ch(T, 2), 2):
            if not set(e) & set(g):
                key = ("D", e, g)
                shifts[key] = subradius(E[e], E[g])
                row.append(key)
        for e in ch(T, 2):
            for L in ch(T, 3):
                if set(e) <= set(L):
                    continue
                r = H[L]
                key = ("M", e, str(r))
                a, b = E[e]
                shifts[key] = sub(a, times(b, lift(r)))
                row.append(key)
                S.add(key)
        assert len(row) == 39
        rows.append(row)
    return P, H, good, shifts, S, rows


reps = [
    (0, 1, 2, 3, 4, 6, 4, 16, 14, 9, 18, 28, 24, 12, 23, 11, 7, 19, 6, 22, 1),
    (0, 1, 2, 3, 5, 28, 22, 25, 8, 19, 5, 27, 6, 18, 9, 4, 13, 15, 0, 7, 14),
    (0, 1, 2, 4, 5, 8, 28, 16, 25, 21, 19, 4, 20, 14, 15, 29, 24, 20, 8, 13, 16),
    (0, 1, 2, 4, 5, 10, 28, 16, 25, 21, 20, 4, 20, 14, 17, 29, 24, 21, 8, 16, 19),
    (0, 1, 2, 6, 7, 9, 2, 5, 12, 16, 14, 27, 22, 25, 20, 19, 24, 18, 3, 17, 12),
]
zp = [pow(z, i, p) for i in range(8)]


def cv(A):
    zc = [0] * max(1, int(A.degrees()[1]) + 1)
    for (i, j), k in A.to_dict().items():
        zc[j] += zp[i] * int(k.numerator) * pow(int(k.denominator), -1, p)
    return M([i % p for i in zc], p)


def exact(A, r):
    if not A:
        return True
    dd = A.to_dict()
    a = Q()
    for j in range(int(A.degrees()[1]), -1, -1):
        a = (a * r + Q([dd.get((i, j), 0) for i in range(8)])) % f
    return not a


def check(arr):
    P, H, good, shifts, S, rows = setup(arr)
    L = {u: tuple(map(cv, r)) for u, r in shifts.items()}
    # The reflection of point 4 across the perpendicular bisector of 01
    # is either coincident, collinear or concyclic with 0,1,4.
    if arr == reps[4]:
        P.append((1 - P[4][1], 1 - P[4][0]))
    old = [cv(lift(a))[0] for a, b in P]
    stats = Counter()
    print(len(good), len(S), len(shifts), flush=True)

    def admissible(k):
        if k[0] == "M":
            return not any(str(r) == k[2] and set(k[1]) <= set(v) for v, r in H.items())
        return k[0] == "D"

    rows2 = [[k for k in row if admissible(k)] for row in rows]
    # First handle a new marked quadruple, then the case without one.
    for key in sorted(S, key=lambda k: (k[0] == "M", k)):
        if key[0] == "M":
            assert stats["O"] == stats["H"] == 105
        if key[0] == "M" and not admissible(key):
            continue
        cache = {}
        full = []
        g = M([], p)
        for row in rows2 if key[0] == "M" else rows:
            if key in row:
                continue
            h = M([1], p)
            for item in row:
                if item not in cache:
                    cache[item] = proj(L[key], L[item], lambda x: x)
                if not cache[item]:
                    break
                h *= cache[item]
            else:
                full.append(row)
                g = g.gcd(h)
                extra = g
                for r in old:
                    a = M([-r, 1], p)
                    while extra and not extra % a:
                        extra = extra // a
                if extra.degree() == 0:
                    break
        assert g and extra.degree() == 0, (key, g)
        exactcache = {}

        def get(item):
            if item not in exactcache:
                r = proj(shifts[key], shifts[item])
                assert cv(r) == cache[item], (r, cache[item])
                exactcache[item] = r
            return exactcache[item]

        # A nonvanishing top coefficient pins any shared root to finite reduction.
        ok = any(
            all(get(k).degrees()[1] == cache[k].degree() for k in row) for row in full
        )
        assert ok, key
        for j, r in enumerate(old):
            divisor = M([-r, 1], p)
            if g % divisor:
                continue

            # Every occurrence of this residual root in one full row is
            # accounted for by the same forbidden point in characteristic zero.
            def div(k):
                h = cache[k]
                if h % divisor:
                    return True
                poly = get(k)
                while not h % divisor:
                    if not exact(poly, P[j][0]):
                        return False
                    poly = poly.derivative(1)
                    h = h // divisor
                return True

            assert any(all(div(k) for k in row) for row in full), (key, j)
            stats["reflected" if j == 7 else "old"] += 1
        stats[key[0]] += 1
    assert stats["O"] == stats["H"] == 105
    print(sorted(stats.items()), flush=True)


if __name__ == "__main__":
    verify_formulas()
    assert z and pow(z, 30, p) == 1
    print("prime", p, "root", z)
    # Compare against the archived output of the independent upstream run.
    archive = Path(__file__).with_name("Erdos827RationalDirections.txt")
    rows = [
        literal_eval(l[l.index("(") : l.index(")") + 1])
        for l in archive.read_text().splitlines()
        if " 30 (0, 1, 2," in l
    ]
    assert sorted(rows) == reps
    for i, arr in enumerate(reps, 1):
        print("heptad", i, "good 4-sets, raw seeds, distinct comparison labels")
        check(arr)
    print("All five heptads have no extension.")
