"""A real algebraic lift of each surviving pair in Erdos827Anchor251.py.
Exact Q(sqrt(h)) operations. Run under SymPy with assertions enabled.
"""

from itertools import combinations

import sympy as S

if not __debug__:
    raise SystemExit("Enable assertions")
Q = S.Rational
p = 251


def turn(t):
    return (1 - t * t) / (1 + t * t), 2 * t / (1 + t * t)


def mul(t, v):
    return t * v[0], t * v[1]


def add(a, b):
    return a[0] + b[0], a[1] + b[1]


def sub(a, b):
    return a[0] - b[0], a[1] - b[1]


def norm(a):
    return a[0] ** 2 + a[1] ** 2


def det(a, b):
    return a[0] * b[1] - a[1] * b[0]


def J(a):
    return -a[1], a[0]


def prod(a, b):
    return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])


def red(t, m=p):
    t = Q(t)
    return int(t.p) * pow(int(t.q), -1, m) % m


k, t = turn(Q(33, 5))
l, r = turn(Q(88, 83)), turn(Q(27, 49))
j = mul(Q(1, 2), add(l, r))
w = mul(Q(1, 2), sub(l, r))
U = t, S.Integer(0)
V = -t, S.Integer(0)
Y = add((0, k), turn(Q(-6, 103)))
D = sub(U, j)
h = (1 - norm(D)) / norm(D)
assert h == Q(2086361281489, 12123443139721)
assert h > 0 and S.sqrt(h).is_rational is False
# Use a formal generator L with L^2=h. Real embedding L>0, 251-adic L=39 mod p.
L = S.symbols("L")
C = mul(L, J(D))
A = add(C, w)
B = sub(C, w)


def parts(expr):
    a, b = S.fraction(S.cancel(expr))

    def pair(f):
        g = S.Poly(f, L, domain="QQ").rem(S.Poly(L**2 - h, L, domain="QQ"))
        return g.nth(0), g.nth(1)

    u, v = pair(a)
    s, t0 = pair(b)
    n = s * s - h * t0 * t0
    assert n
    return (u * s - h * v * t0) / n, (v * s - u * t0) / n


def clean(expr):
    u, v = parts(expr)
    return u + v * L


def sgn(expr):
    a, b = parts(expr)
    if a * b >= 0:
        return int(S.sign(a + b))
    return int(S.sign(a) * S.sign(a * a - b * b * h))


assert red(h) == 39**2 % p
L2 = (39 - (39**2 - red(h, p * p)) * pow(78, -1, p * p)) % (p * p)
assert (L2 * L2 - red(h, p * p)) % (p * p) == 0


def mod(expr, m=p):
    a, b = parts(expr)
    return (red(a, m) + L2 * red(b, m)) % m


assert [tuple(map(mod, Z)) for Z in [A, B, U, V, Y]] == [
    (58, 203),
    (64, 134),
    (3, 0),
    (248, 0),
    (205, 170),
]
for O, points in [(add(C, j), (A, B, U)), (sub(C, j), (A, B, V)), ((0, k), (U, V, Y))]:
    for Z in points:
        assert clean(norm(sub(O, Z)) - 1) == 0


def polys(a, b):
    # X=Y+rho*(1,z). Return (linear,quadratic) in ascending powers of z.
    s = sub(a, Y)
    q = sub(b, Y)
    c = mul(1 / (2 * det(s, q)), J(sub(mul(norm(q), s), mul(norm(s), q))))
    m = sub(s, c)
    d = prod(sub(a, b), s)
    raw = [
        ([-2 * m[0], -2 * m[1]], [1, 0, 1]),
        ([det(mul(-1, q), d), -det(J(q), d)], [d[1], -2 * d[0], -d[1]]),
    ]
    return [[list(map(clean, row)) for row in F] for F in raw]


def crosspol(f, g):
    (a, b), (x, y, z) = f
    (c, d), (u, v, w0) = g
    return list(
        map(
            clean,
            [
                a * u - c * x,
                b * u + a * v - c * y - d * x,
                a * w0 + b * v - c * z - d * y,
                b * w0 - d * z,
            ],
        )
    )


def disc(poly):
    d, c, b, a = poly
    return (
        b * b * c * c
        - 4 * a * c**3
        - 4 * b**3 * d
        - 27 * a * a * d * d
        + 18 * a * b * c * d
    )


def ev(coef, z):
    return sum(q * z**i for i, q in enumerate(coef))


left, right = polys(A, B), polys(U, V)
for pair in [left, right]:
    assert clean(det(pair[0][0], pair[1][0])) == 0
for F, expected in zip(left + right, [85, 132, 128, 16], strict=True):
    assert mod(ev(F[0], 120)) == 0
    assert -mod(ev(F[1], 120)) * pow(mod(F[0][1]), -1, p) % p == expected
for i, F in enumerate(left):
    for j0, G in enumerate(right):
        # Check nonparallel tangents in characteristic zero, even mod p^2.
        v = mod(det(F[0], G[0]), p * p)
        assert v % p == 0 and v != 0
        coeff = crosspol(F, G)
        z0 = 120
        assert mod(ev(coeff, z0)) == 0
        der = mod(ev([n * a for n, a in enumerate(coeff)][1:], z0))
        assert der
        z2 = (z0 - mod(ev(coeff, z0), p * p) * pow(der, -1, p * p)) % (p * p)
        assert mod(ev(coeff, z2), p * p) == 0
        rho = (
            -mod(ev(F[0], z2), p * p)
            * pow(mod(ev(F[1], z2), p * p), -1, p * p)
            % (p * p)
        )
        assert rho and rho % p == 0
        assert mod(ev(G[0], z2) + rho * ev(G[1], z2), p * p) == 0
        if i == j0 == 0:
            assert coeff[:2] == coeff[2:] and mod(coeff[1])
        else:
            assert coeff[3] != 0 and sgn(disc(coeff)) == 1
        print(
            "MH"[i] + "MH"[j0],
            "Jac/251",
            v // p,
            "slope",
            z2,
            "rho/251",
            rho // p,
            "dP",
            der,
            "real lift OK",
        )


# Independent real check for the mirror/mirror second intersection.
def radius(a, b, c):
    u, v = sub(b, a), sub(c, a)
    return clean(norm(u) * norm(v) * norm(sub(u, v)) / (4 * det(u, v) ** 2))


def concyclic(a, b, c, d):
    u, v, w0 = sub(b, a), sub(c, a), sub(d, a)
    return clean(norm(w0) * det(u, v) - norm(u) * det(w0, v) - norm(v) * det(u, w0))


z = clean((right[0][0][0] - left[0][0][0]) / (left[0][0][1] - right[0][0][1]))
rho = clean(-ev(left[0][0], z) / (1 + z * z))
assert mod(z) == 120 and mod(rho, p * p) == 135 * p
X = tuple(map(clean, add(Y, mul(rho, (1, z)))))
points = [A, B, U, V, Y, X]
for a, b, c in combinations(points, 3):
    assert clean(det(sub(a, b), sub(a, c))) != 0
for quad in combinations(points, 4):
    assert concyclic(*quad) != 0
assert radius(A, Y, X) == radius(A, B, Y)
assert radius(U, Y, X) == radius(U, V, Y)
for five in combinations(points, 5):
    assert len({radius(*triple) for triple in combinations(five, 3)}) < 10
print(
    "MM: 20 triples, 15 quadruples and 6 five-sets verified over the real quadratic field."
)
