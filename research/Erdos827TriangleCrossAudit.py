"""Cross-check of modular coordinates, Jacobians and mixed windows.
This uses the main verifier for the table data and pair enumeration only.
Run the main verifier as well for the resultant and characteristic-zero steps.
"""

from functools import cache
from flint import fmpz_mpoly_ctx
import Erdos827TriangleCross as c
from itertools import combinations
from pathlib import Path
import json
from collections import Counter
from flint import nmod_mat as mat


@cache
def jacobian(name):
    N, _ = c.m.nameid(name)
    a, b, u0, v0, u1, v1 = c.n.setup(name)
    ring = fmpz_mpoly_ctx.get(("w", "x0", "x1", "x2", "x3"))
    env = dict(zip(("w", "x0", "x1", "x2", "x3"), ring.gens()))
    env["w"] = ring.constant(1 if c.m.P[N][1] == 1 else -1)

    def raw(expr):
        # Internal equations only, not the certificate.
        return ring.constant(0) + eval(
            expr.replace("^", "**"), dict(__builtins__={}, **env)
        )

    return [
        [raw(row).derivative(j) for j in range(1, 5)]
        for row in a.split(",")[1:4] + [u0, v0, u1, v1]
    ]


def direct(name, order, p, T, U, X):
    N, A = c.m.nameid(name)
    V = c.m.P[N][2]

    def z(i, j):
        s, Y = V[tuple(sorted((i, j)))]
        v = (-1) ** s
        for x, y in zip(X, Y):
            v = v * pow(x, y, p) % p
        return v

    # Previous verifier orders labels by the global permutation.
    ix = [None] * 3
    for l, i in zip(A, order):
        ix[i] = l
    ix.extend(sorted(set(range(5)) - set(A)))
    i, j, k = ix[:3]
    assert z(i, k) == T * z(i, j) % p and z(j, k) == U * z(i, j) % p
    a, b, h = A
    t = z(a, h) * pow(z(a, b), -1, p) % p
    u = z(b, h) * pow(z(a, b), -1, p) % p
    rows = [[int(poly(0, *X)) % p for poly in row] for row in jacobian(name)]
    form = c.m.l.parse(c.n.F[name])
    assert not int(form(t, u)) % p
    ok = False
    for fixed, val in enumerate((t, u)):
        if int(form.derivative(1 - fixed)(t, u)) % p:
            vec = [
                (x - y * val) % p
                for x, y in zip(rows[3 + 2 * fixed], rows[4 + 2 * fixed])
            ]
            assert mat(rows[:3] + [vec], p).det()
            ok = True
    assert ok
    pp = [(0, 0), (1, 1)]
    for h in ix[2:]:
        a, b = z(i, h), z(j, h)
        y = (z(i, j) - b) * pow(a - b, -1, p) % p
        pp.append((a * y * pow(z(i, j), -1, p) % p, y))
    for a, b in combinations(range(5), 2):
        assert (
            z(i, j) * (pp[a][0] - pp[b][0]) - z(ix[a], ix[b]) * (pp[a][1] - pp[b][1])
        ) % p == 0
    return pp


def verify(Z, p, l):
    def D(i, j):
        return Z[i][0] - Z[j][0], Z[i][1] - Z[j][1]

    def R(A):
        i, j, k = A
        a, b = D(i, j)
        q, r = D(i, k)
        s, t = D(j, k)
        return a * b * q * r * s * t % p, (a * r - b * q) ** 2 % p

    triangles = list(combinations([l, 3, 4, 5, 6], 3))
    for A, B in combinations(triangles, 2):
        if len(set(A) & set(B)) == 1:
            x, y = R(A)
            u, v = R(B)
            if not (x * v - u * y) % p:
                return False
        else:
            i, j = set(A) & set(B)
            k, h = set(A) ^ set(B)
            a, b = D(i, k)
            q, r = D(j, k)
            u, v = D(i, h)
            s, t = D(j, h)
            if not (a * r * u * t - b * q * v * s) % p:
                return False
    return True


def main():
    if not __debug__:
        raise RuntimeError("assertions required")
    C = Counter()
    for i, line in enumerate(
        Path(c.__file__).with_suffix(".jsonl").read_text().splitlines()
    ):
        a, b, h = c.L[i]
        q = c.orient(i)
        for z in json.loads(line):
            if z[0] != "win":
                continue
            _, p, u, ww = z
            for t, x, y in ww:
                A = direct(a, q, p, t, u, x)
                B = direct(b, tuple(q[x] for x in h), p, t, u, y)
                assert A[:3] == B[:3]
                flag = tuple(j for j in range(3) if verify(A + B[3:], p, j))
                assert flag
                C[len(flag)] += 1
    print(C, sum(C.values()))
    assert C == {3: 5557, 1: 24, 2: 22}


if __name__ == "__main__":
    main()
