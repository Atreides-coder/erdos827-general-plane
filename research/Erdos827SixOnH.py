"""Rank four: six points on xy=1 with one antipodal pair, two collision types.
Python 3.10+, python-flint 0.9.0. Repeat with --second. Keep assertions on.
"""

from Erdos827FourSigns import H
from Erdos827GenericFive import (
    PP,
    bad,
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
    second,
    sub,
    window,
)
from Erdos827MixedFive import divided, embed, fiber, field
from Erdos827TwoMarks import tangents

if not __debug__:
    raise SystemExit("Enable assertions")


def negative(v):
    return tuple(-j % p for j in v)


def bases(case):
    a, b, g, h = (29, 53, 83, (105, 114)[case]) if second else (7, 13, 18, 31)
    m = a if case == 0 else b
    j = m * m * h * h
    G = PP(
        [
            1 + j,
            0,
            (1 + j) * (m * m + h * h) - j * rr(*map(H, [a, b, g])),
            0,
            (1 + j) * j,
        ],
        p,
    )
    assert G.degree() == 4 and G[0]
    roots = G.roots()
    assert len(roots) == 4
    for u, n in roots:
        assert n == 1
        B = [H(t) for t in [a, -a, b, g, h, int(u)]]
        assert rr(B[0], B[2], B[3]) == rr(B[2 * case], B[4], B[5])
        yield B


def check(B, case):
    C = B + [negative(t) for t in B[2:]]
    assert len(set(C)) == 10
    assert all(norm(diff(a, b)) % p for a, b in sub(C, 2))
    assert all(cross(*u) % p for u in sub(C, 3))
    assert all(cc(a, b, h)((x - c * y) % p, y) for a, b, h, (x, y) in sub(C, 4))
    assert len({rr(*v) for v in sub([B[0], *B[2:]], 3)}) == 9
    assert len({rr(*v) for v in sub(B, 3)}) == 13
    V, rows = divided(B)
    assert len(V) == 9
    orig = [window(v) for v in V]
    for r, s in zip(orig, rows, strict=True):
        assert all(f.total_degree() == f.degrees()[1] for f in r + s)
        assert sum(f.total_degree() for f in r) == 114
        assert (
            sum(
                f.total_degree() == 2
                and bool(initial(f, 2) % PP([(1 + c * c) % p, 2 * c, 1], p))
                for f in r
            )
            == 12
        )
    infinity(orig)
    for z in C:
        tangents(orig, z, [33 if z in v else 3 if negative(z) in v else 1 for v in V])
    G = projection(rows)
    L = fiber(rows, G)
    F, _ = field(12)
    ban = {tuple(map(F, x)) for x in C}
    A = [tuple(map(F, x)) for x in B]
    pts = set()
    seen = set()
    for d, orbit in L.items():
        assert 12 % d == 0
        phi = embed(d, 12)
        for _, x, m in orbit:
            t = tuple(map(phi, x))
            for _ in range(d):
                assert t not in seen
                seen.add(t)
                if t not in ban:
                    assert m == 1
                    pts.add(t)
                t = tuple(k**p for k in t)
    edges = 0
    for a, b in sub(pts, 2):
        if all(bad((*u, a, b), False) for u in sub(A, 3)):
            edges += 1
    print(
        "prime",
        p,
        "case",
        case,
        "fifth parameter",
        B[-1][0],
        "degree",
        G.degree(),
        "candidates",
        len(pts),
        "edges",
        edges,
        flush=True,
    )
    assert (G.degree(), len(pts), edges) == [(28, 18, 1), (12, 0, 0)][case]


if __name__ == "__main__":
    for case in (0, 1):
        for base in bases(case):
            check(base, case)
