"""Characteristic-zero local expansions and pole exhaustion for the last four tables."""

from itertools import combinations
from math import gcd

from flint import fmpq, fmpq_mat, fmpq_mpoly_ctx
from flint import fmpq_poly as Q
from flint import fmpz_poly as Z

import Erdos827FinalField as m

R = fmpq_mpoly_ctx.get(("s", "e"))
s, e = R.gens()
R3 = fmpq_mpoly_ctx.get(("s", "e", "v"))


def inv(x, p):
    g, v, _ = Q([x[i, 0] for i in range(int(p.degrees()[0]))]).xgcd(
        Q([p[i, 0] for i in range(int(p.degrees()[0]) + 1)])
    )
    assert g == 1, (x, p)
    return sum(vv * s**i for i, vv in enumerate(v))


def pp(a):
    return sum(int(x) * s**i for i, x in enumerate(a))


def dr(x, p):
    return min((int(j) for i, j in x.to_dict()), default=999)


def lift(base, h, init, u, p, ram=1, rev=0, N=30):
    if isinstance(base, int):
        base = R.constant(base)
    if isinstance(init, int):
        init = R.constant(init)
    assert len(p.factor()[1]) == 1 and p.factor()[1][0][1] == 1
    _S, E, V = R3.gens()

    def cv(x):
        return R3.from_dict({(i, j, 0): y for (i, j), y in x.to_dict().items()})

    t = cv(base) + E**h * V
    U = cv(u)
    a = [R3.constant(1)]
    b = a[:]
    for i in range(16):
        a.append(a[-1] * t % cv(p))
        b.append(b[-1] * U % cv(p))
    G = sum(
        int(z) * a[m.D - i if rev else i] * b[j] for (i, j), z in m.F0.to_dict().items()
    ) % cv(p)
    G = G // E ** min(j for i, j, k in G.to_dict())
    C = [
        R.from_dict({(i, j): z for (i, j, l), z in G.to_dict().items() if l == k})
        for k in range(int(G.degrees()[2]) + 1)
    ]

    def ev(A, x, d):
        out = R.constant(0)
        for c in reversed(A):
            out = ((out * x + c) % e**d) % p
        return out

    x = init % p
    assert not ev(C, x, 1), (base, h, init, u, p, ev(C, x, 1))
    H = [i * c for i, c in enumerate(C)][1:]
    w = inv(ev(H, x, 1), p)
    k = 1
    while k < N:
        k = min(k * 2, N)
        x = (x - w * ev(C, x, k)) % e**k % p
        if k < N:
            w = (w * (2 - w * ev(H, x, k))) % e**k % p
    assert not ev(C, x, N)
    return (base + e**h * x) % e**N, u, rev, p, N, ram


def specs(n):
    if n == 9:
        yield (
            0,
            [
                (0, 2, 2, s),
                (0, 0, s, s * s + 2),
                (0, 2, 2, s, 1, 1),
                (0, 2, s, s * s - 2, 1, 1),
            ],
        )
        yield (
            1,
            [(0, 0, -1, s), (1, 1, s, s * s - 3), (1 - e**3, 5, fmpq(-1, 2) + s, s, 3)],
        )
        yield (
            -1,
            [
                (0, 0, -1, s),
                (0, 0, s, s * s + 6 * s + 1),
                (1, 1, s, 2 * s - 3),
                (1, 1, s, s * s - s - 1),
            ],
        )
    if n == 4:
        yield (
            0,
            [
                (0, 1, s, 4 + 4 * s - s**2, 1, 1),
                (0, 0, s, 2 * s * s - s + 1),
                (-2 * e, 2, s, s * s + 72),
                (0, 2, 2, s),
            ],
        )
        yield (
            1,
            [
                (0, 1, -1, s, 1, 1),
                (-1, 1, s, s * s - 2),
                (1, 1, s, s**3 - 3 * s - 1),
                (0, 1, 1, s),
            ],
        )
        yield (
            -1,
            [
                (0, 1, -1, s, 1, 1),
                (-1, 1, -2, s),
                (-1, 5, s, 16 * s + 1),
                (1 - e, 3, s, 16 * s * s + 28 * s + 1),
                (1, 3, s, 4 * s - 1),
                (0, 1, 1, s),
            ],
        )
    if n == 5:
        p = 25 * s**4 - 5 * s**2 + 10 * s + 1
        a = (-(2 + 22 * s + 25 * s * s) * inv(3 + 36 * s + 40 * s * s, p)) % p
        yield (
            0,
            [
                (e * inv(a, p), 2, -s * inv(a, p) ** 2 % p, p, 1, 1),
                (e, 2, 0, s, 2),
                (e, 2, 1, s, 2),
                (0, 1, 2, s),
                (0, 3, s, 2 * s - 1),
            ],
        )
        yield (
            1,
            [
                (-1, 1, -1, s),
                (-1, 5, s, 4 * s**3 + 1, 3),
                (1, 1, s, s * s + s - 1),
                (1, 1, s, s**3 - 2 * s**2 - 3 * s + 2),
                (1, 3, s, 8 * s - 1),
            ],
        )
        yield (
            -1,
            [
                (1 + e + e**2, 3, s, 8 * s * s - 14 * s + 7),
                (-1, 1, s, s**6 - 4 * s**3 - 16, 3),
                (-1, 1, s, s * s + 2 * s - 1),
            ],
        )
    if n == 10:
        p = 25 * s**4 + 50 * s**3 + 115 * s * s + 50 * s - 11
        a = ((46 + 16 * s + 10 * s * s) * inv(74 + 28 * s + 20 * s * s, p)) % p
        yield (
            0,
            [
                (0, 1, s, 1 + 4 * s**2 - s**4, 1, 1),
                (0, 0, s, s**4 + s * s - 1),
                (0, 1, s, s**4 + s * s - 1),
                (e * a, 2, s, p),
            ],
        )
        yield (
            1,
            [
                (-1, 1, s, s**3 + 4, 3),
                (-1, 1, s, s * s + s - 1),
                (-1, 3, s, 4 * s + 1),
                (1, 1, s, s**5 - 16, 5),
                (1, 1, s, s**5 - 10 * s**4 + 18 * s**3 - 3 * s * s - 8 * s + 1),
            ],
        )
        yield (
            -1,
            [
                (1 - e**3, 5, s, 4 * s**3 + 1, 3),
                (1 - e, 3, s, 16 * s * s - 44 * s - 1),
                (1, 5, s, 16 * s - 1),
                (-1, 1, s, s**6 - 28 * s**3 + 16, 3),
                (
                    -1 + e + e**3 * fmpq(1, 4) + e**4 * fmpq(1, 8),
                    5,
                    s,
                    256 * s * s + 48 * s + 1,
                ),
                (-1, 3, s, 16 * s * s + 4 * s - 1),
            ],
        )


def signature(J):
    """Separate places above a rational b even after e -> zeta*e."""
    t, _, rev, p, _, ram = J
    d = int(p.degrees()[0])
    if rev:
        assert dr(t, p) > 0
    coeff = [sum((t[i, j] * s**i for i in range(d)), R.constant(0)) for j in range(7)]
    assert gcd(ram, *(j for j, c in enumerate(coeff) if c)) == 1

    def minimal(c):
        rows = [(s**j * c) % p for j in range(d)]
        return fmpq_mat([[x[i, 0] for i in range(d)] for x in rows]).minpoly()

    # The d embeddings give d distinct series. At most ram belong to one place.
    assert max(minimal(c).degree() for c in coeff) == d
    return rev, ram, [minimal(c**ram % p) for c in coeff]


# Each tuple encodes (base,h,initial root,field polynomial[,ramification,reciprocal]).
# The d conjugate Puiseux series count d/ram places for non-rational roots.
def build(n):
    for b, A in specs(n):
        seen = []
        assert (
            sum(int(r[3].degrees()[0]) for r in A)
            + (2 if (n, b) in ((9, 1), (5, 0)) else 0)
            == m.D
        )
        for base, h, a, p, *v in A:
            ram = v[0] if v else 1
            rev = v[1] if len(v) > 1 else 0
            J = lift(base, h, a, b + e**ram, p, ram, rev, N=max(80, 28 * ram + 14))
            key = signature(J)
            assert key not in seen
            seen.append(key)
            yield b, J


def places(n):
    U = m.T
    return {
        9: [
            U**3 + 3 * U**2 + 2 * U + 2,
            2 * U**3 + 2 * U**2 + 3 * U + 1,
            U**2 + 3,
            3 * U**2 + 1,
        ],
        4: [U**2 + 3, 3 * U**2 + 1],
        5: [
            2 * U**5 + 2 * U**4 + 3 * U**2 + 1,
            U**5 + 3 * U**3 + 2 * U + 2,
            U**2 + 1,
            3 * U**2 - 2 * U + 3,
        ],
        10: [],
    }[n]


def reduce(x, p, N):
    return x % p % e**N


def invert(x, p, N):
    y = inv(x % e, p)
    k = 1
    while k < N:
        k *= 2
        y = reduce(y * (2 - reduce(x * y, p, k)), p, k)
    return y % e**N


def valcol(J):
    t, u, rev, p, N, _ram = J

    def red(x):
        return x % p % e**N

    def powers(x, k):
        v = [R.constant(1)]
        for j in range(k):
            v.append(red(v[-1] * x))
        return v

    D = m.D
    T = powers(t, D - 1)
    U = powers(u, max(z.degree() for pt in m.pts for v in pt for z in [*v.a, v.d]))

    def at(f):
        return sum(int(c) * U[i] for i, c in enumerate(f) if c) if f else R.constant(0)

    def calc(v):
        if not v:
            return R.constant(0), 0
        den = red(at(v.d) * (T[-1] if rev else 1))
        num = red(sum(red(at(g) * z) for g, z in zip(v.a, T[::-1] if rev else T)))
        k = dr(den, p)
        assert k < N - 4, (p, k, N, t % e**4, u % e**4)
        return red(num * invert(den // e**k, p, N)), k

    A = [calc(x) for pt in m.pts for x in pt]
    K = max(k for _, k in A)
    # Denominator e^k times a unit known modulo e^(N-k). All scaled
    # coordinates e^K*x are therefore valid at least modulo e^(N-K).
    N -= K
    assert N > 6

    cols = []
    for w in range(2):
        C = [(x * e ** (K - k)) % e**N for x, k in A[w::2]]
        assert all(x - y for x, y in combinations(C, 2)), (p, K, N)
        cols.append(C)
    return p, N, cols


def chosen(n):
    for b, J in build(n):
        p, N, C = valcol(J)
        d = int(p.degrees()[0])
        w = J[-1]
        if d > 1 and w > 1:
            assert d % w == 0
            d //= w
        yield b, d, p, N, C
        if b == 0:
            yield "inf", d, p, N, C[::-1]


def degrees(n):
    data = {}
    for T in m.r.link.reps(m.r.D[n][0]):
        f = m.r.parse(m.r.forms[str(n) + "".join(map(str, T))])
        for p in m.r.permutations(range(3)):
            g = f.context().from_dict(
                {(i, j): x for i, j, x in m.r.link.transform(f, p)}
            )
            h = m.r.point_curve(g)
            a = tuple(T[p.index(j)] for j in range(3))
            assert h.degrees()[0] == h.degrees()[1] and a not in data
            data[a] = int(h.degrees()[1])
    for a, v in list(data.items()):
        if n == 10:
            for r in range(5):
                data[tuple((i + r) % 5 for i in a)] = v
    return data


def test(n, Js):
    D = degrees(n)
    out = {}
    for (h, l, i), v in D.items():
        for j in range(2):
            w = 0
            for b, d, p, N, cols in Js:
                c = cols[j]
                w += d * max(0, dr(c[l] - c[h], p) - dr(c[i] - c[h], p))
            if w != v:
                out[h, l, i, j] = (v, w)
    assert len(D) == 60 and not out, (n, len(D), out)


def root(p, g):

    A = [sum([int(c) * s**k for k, c in enumerate(x)], R.constant(0)) % p for x in m.f]
    B = [R.constant(int(c)) for c in g]
    while len(B) > 1:
        y = inv(B[-1], p)
        while len(A) >= len(B):
            v = A[-1] * y % p
            for i in range(1, len(B) + 1):
                A[-i] = (A[-i] - v * B[-i]) % p
            while A and not A[-1]:
                A.pop()
        A, B = B, A
    assert len(A) == 2
    return (-A[0] * inv(A[1], p)) % p


def add(n):
    for B in places(n):
        p = pp(B)

        if n == 9:
            x = s if B.degree() == 3 else -1
        if n == 4:
            x = s
        if n == 5:
            if B.degree() == 5:
                g = Z([1, 4, 5, 2, 0, 4] if B[0] == 1 else [4, 0, 2, 5, 4, 1])
                x = root(p, g)
            elif B[1]:
                x = -s
            else:
                yield B, lift(0, 0, s, s + e, p)
                # t=-s+e,U=s+O(e^2)
                t, u, f = m.r.link.t, m.r.link.u, m.F0
                m.F0 = f.compose(u, t)
                try:
                    J = lift(s, 1, 0, -s + e, p)
                finally:
                    m.F0 = f
                assert J[0][0, 2] or J[0][1, 2]
                yield B, (J[1], J[0], 0, p, J[4], 2)
                continue
        yield B, lift(0, 0, x, s + e, p)


def whole(n):
    yield from chosen(n)
    for b, J in add(n):
        p, N, C = valcol(J)
        yield b, b.degree(), p, N, C


def complete(n):
    A = list(whole(n))
    yield from A
    if n == 10:
        for b, d, p, N, C in A[2:4]:
            assert p == s**4 + s**2 - 1 and b in (0, "inf") and d == 4
            x, y = [a[1:] + a[:1] for a in C]
            num = (x[1] - x[4]) * (y[0] - y[2]) % p
            den = (y[1] - y[4]) * (x[0] - x[2]) % p
            k = dr(num, p)
            assert k == dr(den, p) and k < N
            u = (num // e**k * inv(den // e**k % e, p)) % p % e
            B = Z([-1, 0, -1 if b == 0 else 1, 0, 1])
            assert not sum(int(c) * u**i for i, c in enumerate(B)) % p
            assert len(B.factor()[1]) == 1
            yield B, d, p, N, [x, y]
