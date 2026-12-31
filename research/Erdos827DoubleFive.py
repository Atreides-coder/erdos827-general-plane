"""Two full-support collisions on an unmarked five-set. Run with or without --second."""

from itertools import product

from Erdos827GenericFive import (
    PP,
    add,
    bad,
    c,
    cc,
    cross,
    det,
    diff,
    dot,
    infinity,
    initial,
    norm,
    p,
    points,
    projection,
    rr,
    second,
    sub,
    window,
)
from Erdos827TwoMarks import tangents

if not __debug__:
    raise SystemExit("Enable assertions")


def sc(t, v):
    return tuple(t * i % p for i in v)


def rot(v):
    return -v[1], v[0]


def center(a, b, g):
    u, v = diff(b, a), diff(g, a)
    return add(
        a, sc(pow(-2 * det(u, v), -1, p), rot(diff(sc(norm(u), v), sc(norm(v), u))))
    )


def centers(A, a, b, k):
    v = diff(A[b], A[a])
    m = (rr(*(A[i] for i in k)) * pow(norm(v), -1, p) - 1) % p
    d = pow(m, (p + 1) // 4, p)
    if (d * d - m) % p:
        return []
    return [sc((p + 1) // 2, add(add(A[a], A[b]), sc(h, rot(v)))) for h in [d, -d]]


def generate(t):
    # first always 012=034; second 013=024 (missing 4) or 013=124 (missing 2)
    a, b, c1, d = [29, 53, 83, 103] if second else [7, 13, 18, 31]
    for q in range(25):
        A = [(0, 0), (1, 0), (a, b), (c1, d + q)]
        if t:
            A.insert(2, None)
        k = centers(A, 0, 1, [0, 3, 4]) if t else centers(A, 0, 3, [0, 1, 2])
        l = centers(A, 1, 4, [0, 1, 3]) if t else centers(A, 0, 2, [0, 1, 3])
        if k and l:
            break
    print("t q", t, q, flush=True)
    I = A[t]
    for V, W in product(k, l):
        r = rot(diff(V, W))
        u = sc(2 * dot(diff(V, I), r) * pow(norm(r), -1, p), r)
        B = list(A)
        if t:
            B[2] = add(I, u)
        else:
            B.append(add(I, u))
        yield B


def check2(B, t0):
    windows = list(sub(B, 4))
    assert all(norm(diff(a, b)) % p for a, b in sub(B, 2))
    assert all(cross(*U) % p for U in sub(B, 3))
    assert all(cc(a, b, g)((x - c * y) % p, y % p) for a, b, g, (x, y) in windows)
    assert all(len({rr(*U) for U in sub(V, 3)}) == 4 for V in windows)
    assert len({rr(*U) for U in sub(B, 3)}) == 8
    rows = [window(V) for V in windows]
    for row in rows:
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
    infinity(rows)
    for x in B:
        tangents(rows, x, [33 if x in V else 2 for V in windows])
    gates = []
    for r, u in [
        ([0, 1, 2], [0, 3, 4]),
        ([0, 1, 3], [0, 2, 4] if not t0 else [1, 2, 4]),
    ]:
        common = B[next(iter(set(r) & set(u)))]
        assert rr(*(B[i] for i in r)) == rr(*(B[i] for i in u))
        gate = diff(add(center(*(B[i] for i in r)), center(*(B[i] for i in u))), common)
        gates.append(gate)
        tangents(rows, gate, [4 if common in V else 1 for V in windows])
    G = projection(rows)
    F, S = points(rows, G)
    exc = {tuple(map(F, x)) for x in B + gates}
    assert len(exc) == 7 and exc == {x for x, m in S if m > 1}
    assert len(S) == len({x - c * y for (x, y), m in S})
    L = [x for x, m in S if x not in exc]
    assert (G.degree(), len(L)) == [(530, 192), (552, 214)][t0]
    T = list(sub([tuple(map(F, x)) for x in B], 3))
    adj = [set() for _ in L]
    for (i, x), (j, y) in sub(list(enumerate(L)), 2):
        if all(bad((*u, x, y), False) for u in T):
            adj[i].add(j)
            adj[j].add(i)
    assert sum(map(len, adj)) == 52 and max(map(len, adj)) == 2
    assert all(not (adj[i] & adj[j]) for i in range(len(L)) for j in adj[i])
    print(
        "type",
        t0,
        "fifth point",
        B[2 if t0 else 4],
        "degree",
        G.degree(),
        "positions",
        len(L),
        "edges 26, no triangle",
        flush=True,
    )


if __name__ == "__main__":
    for t0 in (0, 1):
        bases = list(generate(t0))
        assert len(bases) == 4
        for B in bases:
            check2(B, t0)
