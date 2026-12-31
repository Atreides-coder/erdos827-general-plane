"""Rank four after the exclusion of parallelograms. Python-flint 0.9.0.
Three extra marked four-sets through the apex of the pentad.
"""

from itertools import product

from Erdos827GenericFive import (
    add,
    c,
    cc,
    cross,
    diff,
    norm,
    p,
    points,
    projection,
    rr,
    second,
    sub,
    turn,
)
from Erdos827TwoMarks import mark, tangents, verify_rows

if not __debug__:
    raise SystemExit("Enable assertions")


def check(m):
    a, b, e, f = map(turn, [2, 29, 53, 83] if second else [2, 7, 13, 18])
    A = [add(a, e), add(b, f), (0, 0), add(a, b)]
    assert all(norm(diff(x, y)) % p for x, y in sub(A, 2))
    assert all(cross(*v) % p for v in sub(A, 3))
    assert cc(*A[:3])((A[3][0] - c * A[3][1]) % p, A[3][1] % p)
    assert len({rr(*v) for v in sub(A, 3)}) == 3
    assert rr(A[0], A[2], A[3]) == rr(A[1], A[2], A[3])
    inds = [j for j in range(4) if j != m]
    rows = [mark(A[:j] + A[j + 1 :]) for j in inds]
    verify_rows(rows)
    for i, u in enumerate(A):
        tangents(rows, u, [5 if i != j else 1 for j in inds])
    G = projection(rows)
    K, S = points(rows, G)
    B = [tuple(map(K, x)) for x in A]
    assert len(S) == len({x - c * y for (x, y), _ in S})
    assert set(B) <= {z for z, _ in S}
    assert G.degree() == sum(w for _, w in S)
    candidates = [(z, w) for z, w in S if z not in B]
    if m == 3:
        assert len(candidates) == 2
        assert {z for z, _ in candidates} == {diff(add(B[0], B[1]), q) for q in B[2:]}
        assert all(w == 1 for _, w in candidates)
    else:
        assert len(candidates) == 5
        for q, _ in candidates:
            D = B + [q]
            assert all(not cross(*v).is_zero() for v in sub(D, 3))

            def value(t, A0=D):
                x, y, z = [A0[j] for j in t]
                return (
                    norm(diff(x, y))
                    * norm(diff(x, z))
                    * norm(diff(y, z))
                    / cross(x, y, z) ** 2
                )

            E = []
            for T in sub((0, 2, 3, 4), 3):
                E.append([edge for edge in sub(T, 2) if value((*edge, m)) == value(T)])
            assert not any(len(set(assignment)) == 4 for assignment in product(*E))
    print(
        "prime",
        p,
        "apex",
        m,
        "projection",
        G.degree(),
        "non-anchor multiplicities",
        sorted(w for _, w in candidates),
    )


if __name__ == "__main__":
    check(3)
    check(1)
