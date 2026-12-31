"""Characteristic-zero projection of three full comparisons."""

from itertools import combinations, permutations
from flint import fmpz_mpoly_ctx
from math import prod

R = fmpz_mpoly_ctx.get(("s", "t", "r", "a", "b", "c", "d"))
s, t, r, a, b, c, d = R.gens()
zero = R.constant(0)
one = R.constant(1)
forms = [
    "012034 013024 014023",
    "012034 013024 014123",
    "012034 013124 014234",
    "012034 013124 024134",
]


def layout(i):
    leaf = "4" if i < 2 else "2"
    base = "0312" if i < 2 else "1043"
    W = []
    for pair in forms[i].split():
        x, y = pair[:3], pair[3:]
        if leaf in y:
            x, y = y, x
        assert leaf in x and leaf not in y
        W.append(([base.index(v) for v in x if v != leaf], [base.index(v) for v in y]))
    return W


def sub(x, y):
    return (x[0] - y[0], x[1] - y[1])


def add(x, y):
    return (x[0] + y[0], x[1] + y[1])


def sc(x, k):
    return (x[0] * k, x[1] * k)


def dot(x, y):
    return x[0] * y[0] + x[1] * y[1]


def det(x, y):
    return x[0] * y[1] - x[1] * y[0]


def turn(x):
    return (-x[1], x[0])


def norm(x):
    return dot(x, x)


def area(x, y, z):
    return det(sub(y, x), sub(z, x))


def rad(x, y, z):
    return norm(sub(x, y)) * norm(sub(y, z)) * norm(sub(z, x)), area(x, y, z) ** 2


def normdown(f, i, M):
    h, j = M[i]

    T = f.degrees()[i]
    pieces = [{} for _ in range(T + 1)]
    for e, val in f.terms():
        pieces[e[i]][e[:i] + (0,) + e[i + 1 :]] = val
    co = list(map(R.from_dict, pieces))
    u = sum(co[k] * (h ** (k // 2)) * (j ** ((T - k) // 2)) for k in range(0, T + 1, 2))
    v = sum(co[k] * (h ** (k // 2)) * (j ** ((T - k) // 2)) for k in range(1, T + 1, 2))
    return u * u * j - v * v * h if T % 2 else u * u - v * v * h * j


def polynomial(i, A, verbose=False):
    L = layout(i)
    C = []
    M = []
    for x, (ch, tr) in zip((s, t, r), L):
        u, v = [A[j] for j in ch]
        p, q = rad(*(A[j] for j in tr))
        q *= norm(sub(u, v))
        g = p.gcd(q)
        M.append(((p - q) // g, q // g))
        C.append(add(add(u, v), sc(turn(sub(v, u)), x)))
    D = sub(C[0], C[1])
    f = det(D, sub(C[0], C[2]))
    if i >= 2:
        f = f * det(D, C[0]) + dot(sub(C[2], u), u) * norm(D)
    for j in (2, 1, 0):
        f = normdown(f, j, M)
        if verbose:
            print(i, j, len(f), f.degrees(), flush=True)
    return f


def run(i):
    A = [(zero, zero), (one, zero), (a, b), (c, d)]
    f = polynomial(i, A, True)
    assert f
    c0, fac = f.factor()
    assert f == c0 * prod(x**k for x, k in fac)
    triples = list(combinations(A, 3))
    exclude = [norm(sub(u, v)) for u, v in combinations(A, 2)]
    exclude.extend(area(*tr) for tr in triples)
    exclude.extend(
        f * j - g * h
        for (f, g), (h, j) in combinations([rad(*tr) for tr in triples], 2)
    )
    large = []
    for x, k in fac:
        if any(not y % x for y in exclude):
            continue
        large.append((x, k))
    assert len(large) == 1
    F, k = large[0]
    assert k == 1 + (i == 3)
    print("principal", i, len(F), F.degrees(), k, flush=True)
    for p in sample:
        u, v, w, z = sample[p][i]
        specialization = {"a": u, "b": v, "c": w, "d": z}

        def value(h):
            return int(h.subs(specialization).to_dict().get((0,) * 7, 0)) % p

        assert not value(F) and value(F.derivative("d"))
        assert all(value(h) for h in exclude)
        print(p, value(F.derivative("d")), flush=True)
    return fac


sample = {
    1000003: [
        (7, 13, 18, 989679),
        (7, 13, 18, 101705),
        (7, 13, 18, 645971),
        (7, 13, 19, 328110),
    ],
    1000039: [
        (29, 53, 83, 26841),
        (29, 53, 86, 180001),
        (29, 53, 86, 89509),
        (29, 53, 83, 287479),
    ],
}


def orbits():
    labels = "01234"

    def key(links):
        return tuple(
            sorted(
                tuple(sorted(("".join(sorted(x)), "".join(sorted(y)))))
                for x, y in links
            )
        )

    edges = [
        (x, y)
        for x, y in combinations(combinations(labels, 3), 2)
        if len(set(x + y)) == 5
    ]
    all3 = {key(w) for w in combinations(edges, 3) if len(set(sum(w, ()))) == 6}
    for f in forms:
        orbit = set()
        for q in permutations(labels):
            h = f.translate(str.maketrans(labels, "".join(q)))
            orbit.add(key((x[:3], x[3:]) for x in h.split()))
        assert orbit <= all3
        all3 -= orbit
        print("orbit", f, len(orbit), flush=True)
    assert not all3


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("assertions required")
    orbits()
    for i in range(4):
        run(i)
