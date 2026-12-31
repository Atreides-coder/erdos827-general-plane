"""Check every nontrivial sign choice on the generic triple loci, mod two primes."""

from Erdos827DoubleFive import (
    centers,
    center,
    rot,
    sc,
    product,
    p,
    sub,
    c,
    PP,
    cc,
    cross,
    rr,
    norm,
    diff,
    add,
    dot,
    infinity,
    initial,
    tangents,
    projection,
    points,
    window,
    bad,
)
import Erdos827ThreeFull as H


def generate3(i, pars):
    a, b, e, d = pars
    A = [(0, 0), (1, 0), (a, b), (e, d)]
    L = H.layout(i)
    C = [centers(A, *ch, tr) for ch, tr in L]
    assert all(len(set(z)) == 2 for z in C)
    for V, W, Z in product(*C):
        r = rot(diff(V, W))
        assert norm(r) % p
        X = sc(2 * dot(V, r) * pow(norm(r), -1, p), r)
        assert norm(X) % p
        if (norm(diff(X, Z)) - norm(diff(A[L[2][0][0]], Z))) % p:
            continue
        B = A + [X]
        assert all(cross(*u) % p for u in sub(B, 3))
        assert all(len({rr(*u) for u in sub(v, 3)}) == 4 for v in sub(B, 4))
        assert len({rr(*u) for u in sub(B, 3)}) == 7
        yield B


def verify(B, t0):
    windows = list(sub(B, 4))
    assert all(norm(diff(a, b)) % p for a, b in sub(B, 2))
    assert all(cross(*U) % p for U in sub(B, 3))
    assert all(cc(a, b, g)((x - c * y) % p, y % p) for a, b, g, (x, y) in windows)
    assert all(len({rr(*U) for U in sub(V, 3)}) == 4 for V in windows)
    assert len({rr(*U) for U in sub(B, 3)}) == 7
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
        tangents(rows, x, [33 if x in V else 3 for V in windows])
    gates = []
    for ch, u in H.layout(t0):
        r = ch + [4]
        common = B[next(iter(set(r) & set(u)))]
        assert rr(*(B[i] for i in r)) == rr(*(B[i] for i in u))
        gate = diff(add(center(*(B[i] for i in r)), center(*(B[i] for i in u))), common)
        gates.append(gate)
        tangents(rows, gate, [4 if common in V else 1 for V in windows])
    G = projection(rows)
    F, S = points(rows, G)
    exc = {tuple(map(F, x)) for x in B + gates}
    print(
        "sizes",
        G.degree(),
        len(exc),
        len(S),
        [m for x, m in S if x not in exc and m > 1],
        flush=True,
    )
    assert len(exc) == 8 and exc == {x for x, m in S if m > 1}
    assert len(S) == len({x - c * y for (x, y), m in S})
    L = [x for x, m in S if x not in exc]

    T = list(sub([tuple(map(F, x)) for x in B], 3))
    adj = [set() for _ in L]
    for (i, x), (j, y) in sub(list(enumerate(L)), 2):
        if all(bad((*u, x, y), False) for u in T):
            adj[i].add(j)
            adj[j].add(i)

    degrees = list(map(len, adj))
    tris = sum(len(adj[j] & adj[k]) for j in range(len(adj)) for k in adj[j]) // 6
    print(
        "vertices, edges, maximum degree, triangles",
        len(L),
        sum(degrees) // 2,
        max(degrees),
        tris,
        flush=True,
    )
    assert max(degrees) <= 3
    assert all(
        not (adj[i] & adj[j] & adj[k])
        for i in range(len(L))
        for j in adj[i]
        for k in adj[i] & adj[j]
    )
    pairs = list(sub([tuple(map(F, x)) for x in B], 2))
    survivors = [
        (i, j, k)
        for i in range(len(L))
        for j in adj[i]
        for k in adj[i] & adj[j]
        if i < j < k and all(bad((*u, L[i], L[j], L[k]), False) for u in pairs)
    ]
    print("triangles surviving all windows", len(survivors), flush=True)
    assert not survivors


if __name__ == "__main__":
    for i in range(4):
        pars = H.sample[p][i]
        Bs = list(generate3(i, pars))
        assert len(Bs) == 1 + (i == 3) and len({B[-1] for B in Bs}) == len(Bs)
        for B in Bs:
            print(
                "prime, type, base parameters, fifth point",
                p,
                i,
                pars,
                B[-1],
                flush=True,
            )
            verify(B, i)
