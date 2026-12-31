"""Erdos 827. Four orthocentric points and a free fifth point.
Run twice (default and --second). Python-flint 0.9.0, assertions on.
"""

from collections import Counter

from Erdos827AllTwoMarks import merge
from Erdos827GenericFive import (
    PP,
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
from Erdos827MixedFive import divided, fiber, field, testg
from Erdos827TwoMarks import tangents

if not __debug__:
    raise SystemExit("Enable assertions")


def verify():
    a, b, x, y = (29, 53, 83, 103) if second else (7, 13, 18, 31)
    B = [(0, 0), (1, 0), (a, b), (a, a * (1 - a) * pow(b, -1, p) % p), (x, y)]
    print("p", p, "c", c, "anchors", B, flush=True)
    assert all(norm(diff(i, j)) % p for i, j in sub(B, 2))
    assert all(cross(*t) % p for t in sub(B, 3))
    assert all(cc(i, j, k)((u - c * v) % p, v % p) for i, j, k, (u, v) in sub(B, 4))
    assert len({rr(*t) for t in sub(B[:4], 3)}) == 1
    assert len({rr(*t) for t in sub(B, 3)}) == 7
    V, rows = divided(B)
    assert len(V) == 4 and all(B[-1] in v for v in V)
    orig = [window(v) for v in V]
    for row in orig:
        assert all(f.total_degree() == f.degrees()[1] for f in row)
        assert sum(f.total_degree() for f in row) == 114
        assert (
            sum(
                f.total_degree() == 2
                and bool(initial(f, 2) % PP([(1 + c * c) % p, 2 * c, 1], p))
                for f in row
            )
            == 12
        )
    infinity(orig)
    for z in B:
        tangents(orig, z, [33 if z in v else 6 for v in V])
    assert all(f.total_degree() == f.degrees()[1] for row in rows for f in row)
    G = projection(rows)
    pts = fiber(rows, G)
    anchors = {tuple(map(field(1)[0], z)) for z in B}
    assert anchors <= {z for _, z, _ in pts[1]}
    pts[1] = [u for u in pts[1] if u[1] not in anchors]
    count = Counter()
    for d in pts:
        L = []
        for i, z, m in pts[d]:
            count[m] += d
            if m > 1:
                assert merge(B, d, z) == (0, False)
            L.append((i, z, 1))
        pts[d] = L
    print(
        "projection degree",
        G.degree(),
        "multiplicities excluding anchors",
        dict(count),
        flush=True,
    )
    assert G.degree() == 3438 and count == {1: 1452, 4: 24, 9: 1}
    assert testg(B, pts) == 5


if __name__ == "__main__":
    verify()
