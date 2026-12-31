"""Erdos 827, exchange at a fixed algebraic angle. Exact Q[f] certificates.

Run with Python 3.10+ and SymPy. Complex coordinates are pairs (z,zbar)
in the complexification. Unit vectors have the form (a,1/a).
"""

from itertools import combinations, product

import sympy as S

if not __debug__:
    raise SystemExit("Enable assertions")

f, h = S.symbols("f h")


def add(a, b):
    return a + b, S.Integer(1) / a + S.Integer(1) / b


def marks(A):
    """Six directed-angle products. The variable point is index 3."""
    for i, j in combinations(range(4), 2):
        k, l = sorted(set(range(4)) - {i, j})

        def w(q, t, i=i, j=j):
            return (A[q][t] - A[i][t]) * (A[q][t] - A[j][t])

        yield S.fraction(S.together(w(k, 0) * w(l, 1) - w(k, 1) * w(l, 0)))[0]


def residual(n, drop_origin):
    # h=0 is outside the torus. h=-1 means point 3 coincides with 0.
    P = S.Poly(n, h, f, domain="QQ")
    assert P
    for a in [0, -1] if drop_origin else [0]:
        D = S.Poly(h - a, h, f, domain="QQ")
        while not P.rem(D):
            P = P.exquo(D)
    return P.as_expr()


def rows(m, k, b, e, d):
    # M marked on base (2,3). m denotes Y, k denotes the original 0.
    A = [add(1, e), add(b, d), (0, 0), add(1, b)]
    i, j = [j for j in range(4) if j not in (m, k)]
    U, V = [tuple(a - c for a, c in zip(A[z], A[k], strict=True)) for z in (i, j)]
    x, y = U
    z, w = V
    L = (x * y * z - z * w * x) / (y * z - w * x)
    M = (x * y * w - z * w * y) / (x * w - z * y)
    assert L and M and L * y + M * x == x * y and L * w + M * z == z * w
    B = [((a - A[k][0]) / L, (q - A[k][1]) / M) for a, q in A]
    assert B[k] == (0, 0)
    T = add(f, f * h)
    R = []
    for i in range(4):
        if i == m:
            continue
        row = [residual(n, True) for n in marks(B[:i] + B[i + 1 :] + [T])]
        # The upper bound 18 loses five forced anchor factors or one.
        assert sum(S.degree(n, h) for n in row) == (17 if i == k else 13)
        R.append(row)
    x, y = B[m]
    z, w = f * h, 1 / (f * h)
    mirror = residual(S.fraction(S.together((x - z) * (y - w) - 1))[0], False)
    assert S.degree(mirror, h) == 2
    R.append([mirror])
    return R


def sample(m, k, p):
    R = rows(m, k, *map(S.Integer, p))
    D = {}
    for i, j in combinations(range(4), 2):
        for a, b in product(range(len(R[i])), range(len(R[j]))):
            D[i, j, a, b] = S.Poly(S.resultant(R[i][a], R[j][b], h), f, domain="QQ")
    return D


def check(polys):
    G = S.Poly(0, f, domain="QQ")
    for q in polys:
        G = G.gcd(q)
    assert G
    for a in (0, 1):
        while not G.eval(a):
            G = G.exquo(S.Poly(f - a, f, domain="QQ"))
    assert G.degree() == 0, G


def go(m, k):
    p = [sample(m, k, t) for t in [(2, 7, 13), (3, 17, 29)]]
    for I in product(range(6), repeat=3):
        check(D[i, j, I[i], I[j]] for D in p for i, j in combinations(range(3), 2))
    j = [z for z in range(4) if z != m].index(k)
    for i in range(6):
        check(D[j, 3, i, 0] for D in p)
    print(f"Y={m} origin={k}  three marks 216/216  mirror 6/6")


if __name__ == "__main__":
    print("SymPy", S.__version__)
    for m in (1, 3):
        for k in range(4):
            if k != m:
                go(m, k)
