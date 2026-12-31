"""Two sign windows of the rank-four H5. Python-flint 0.9.0, with/without --second."""

from collections import Counter

from Erdos827FourSigns import H
from Erdos827GenericFive import (
    c,
    cc,
    cross,
    diff,
    infinity,
    initial,
    norm,
    p,
    projection,
    rr,
    s,
    second,
    sub,
    t,
    window,
)
from Erdos827MixedFive import fiber, field, testg

if not __debug__:
    raise SystemExit("Enable assertions")


def isolated(B):
    out = []
    for v in B[:2]:
        row = window([v] + B[2:])
        out.append([row[i * 7 + j] for i in range(3) for j in [4, 5, 6]])
    return out


def usable(fs, gs):
    return any(j != k for j in fs for k in gs)


def value(f, x):
    return sum(
        int(v) * (x[0] - c * x[1]) ** a * x[1] ** l for (a, l), v in f.to_dict().items()
    )


def grad(f, x):
    return [value(f.derivative(j), x) for j in (0, 1)]


def check(B):
    assert all(norm(diff(a, b)) % p for a, b in sub(B, 2))
    assert all(cross(*v) % p for v in sub(B, 3))
    assert all(cc(a, b, u)((x - c * y) % p, y % p) for a, b, u, (x, y) in sub(B, 4))
    assert len({rr(*v) for v in sub(B, 3)}) == 7
    rows = isolated(B)
    for row in rows:
        assert [g.degrees()[1] for g in row] == [4, 4, 6] * 3
    infinity(rows)
    G = projection(rows)
    L = fiber(rows, G)
    for i, z in enumerate(B[2:]):

        def tangent(f, z=z):
            h = f.compose(s + (z[0] - c * z[1]) % p, t + z[1])
            return initial(h, min(sum(m) for m in h.monoms()))

        for row in rows:
            assert [tangent(f).degree() for f in row] == [
                2 if k // 3 == i or k % 3 == 2 else 0 for k in range(9)
            ]
        assert all(
            tangent(f).gcd(tangent(g)).degree() == 0
            for j, f in enumerate(rows[0])
            for k, g in enumerate(rows[1])
            if j != k
        )
    use = {}
    stats = Counter()
    for d, V in L.items():
        F = field(d)[0]
        A = [tuple(map(F, v)) for v in B]
        use[d] = []
        for j, x, m in V:
            if x in A:
                assert x in A[2:]
                stats["old"] += d
                continue
            hits = [
                [k for k, f in enumerate(row) if value(f, x).is_zero()] for row in rows
            ]
            assert all(hits)
            if not usable(*hits):
                stats["identical"] += d
                continue
            if m > 1:
                I = [i for i, a in enumerate(A) if norm(diff(a, x)).is_zero()]
                assert len(I) == 2 and min(I) >= 2
                assert hits == [[3 * (v - 2) + 2 for v in I]] * 2
                for k in hits[0]:
                    for l in hits[1]:
                        if k == l:
                            continue
                        a, b = grad(rows[0][k], x)
                        u, v = grad(rows[1][l], x)
                        assert not (a * v - b * u).is_zero()
                stats["isotropic"] += d
                continue
            stats["simple"] += d
            use[d].append((j, x, 1))
    print(p, G.degree(), stats, flush=True)
    assert testg(B, use) <= 2


if __name__ == "__main__":
    check([H(v) for v in ([29, -29, 53, 83, 103] if second else [7, -7, 13, 18, 31])])
