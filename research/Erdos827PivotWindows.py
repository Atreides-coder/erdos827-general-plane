"""Whole-fibre check for the divisors in Erdos827PivotDivisors.py.
Use the default prime. Requires python-flint 0.9.0, no -O.
"""
from collections import Counter
from itertools import combinations as sub

from flint import fmpz_mod_poly_ctx, fq_default_ctx
from Erdos827DoubleFive import (
    PP, add, bad, c, cc, center, cross, diff, infinity, initial, norm, p,
    points, projection, rr, tangents, window,
)
from Erdos827PivotDivisors import samples

assert p == 1000003 and c == 1729


def seed(K, L, y, z, t, q, sign):
    F = fq_default_ctx(modulus=fmpz_mod_poly_ctx(p)([1, 0, 1]))
    i = F.gen()

    def cayley(t):
        return (1+i*t)/(1-i*t)

    k, l = (K+1)*pow(K-1, -1, p) % p, (L+1)*pow(L-1, -1, p) % p
    b, g = k*cayley(y), l*cayley(z)
    a, b, g = b*g-1, b-1, g-1

    def pivot(t, m):
        u = cayley(t)
        C = b*u*(u-m)/(u*u-1)
        E = g*u*(u-k)/(u*u-1)
        assert (1-k*m) % p and C != E and u not in [0, 1, -1]
        Z = (E-C)/(C-E)**p
        value = C+(C**p)*Z
        assert value and value == (value**p)*Z
        assert ((1-k*m)*(u*u-1)*value+(a**p)*(1-k*u)*(1-m*u)*Z
                == a*(u-k)*(u-m))
        return value

    return [tuple(map(int, a0.to_list())) for a0 in
            (pivot(t, l), a, b, g, F(0), pivot(q, l*sign))]


def check_base(A, mode, paired):
    assert all(norm(diff(*u)) % p for u in sub(A, 2))
    assert all(cross(*U) % p for U in sub(A, 3))
    assert all(cc(a, b, g)((x-c*y) % p, y % p) for a, b, g, (x, y) in sub(A, 4))
    assert all(len({rr(*u) for u in sub(v, 3)}) == 4
               for v in sub(A, 4) if A[0] not in v or A[-1] not in v)
    assert all(len({rr(*u) for u in sub(v, 3)}) < 10 for v in sub(A, 5))
    slots = []
    for X in (A[0], A[-1]):
        a, b, g, d = A[1:5]
        h, j = rr(X, a, b), rr(X, a, g)
        assert rr(X, g, d) == h and rr(X, b, d) == j and h != j
        slots.append((h, j))
    assert slots[0][0] == slots[1][int(mode == "cross")]
    counts = Counter(Counter(rr(*v) for v in sub(A, 3)).values())
    assert counts == ({4: 2, 2: 2, 1: 8} if paired else {4: 1, 2: 2, 1: 12})


def inspect(A, mode, paired):
    check_base(A, mode, paired)
    B, Y = A[:-1], A[-1]
    windows = list(sub(B, 4))
    rows = [window(V) for V in windows]
    for row in rows:
        assert len(row) == 39
        assert all(f.total_degree() == f.degrees()[1] for f in row)
        assert sum(f.total_degree() for f in row) == 114
        assert sum(f.total_degree() == 2 and bool(initial(f, 2) %
                   PP([(1+c*c) % p, 2*c, 1], p)) for f in row) == 12
    infinity(rows)
    for j in B:
        tangents(rows, j, [33 if j in V else 2 for V in windows])
    gates = []
    for a, b, g, d in [(1, 2, 3, 4), (1, 3, 2, 4)]:
        J = diff(add(center(B[0], B[a], B[b]), center(B[0], B[g], B[d])), B[0])
        gates.append(tuple(q % p for q in J))
        tangents(rows, J, [4 if B[0] in V else 1 for V in windows])
    opposite = []
    if paired:
        for j in B:
            u = tuple(a % p for a in diff(add(B[0], Y), j))
            tangents(rows, u, [3 if j in V else 2 for V in windows])
            opposite.append(u)
        assert opposite[0] == Y
    G = projection(rows)
    F, S = points(rows, G)
    emb = lambda U: [tuple(map(F, j)) for j in U]
    exc = set(emb(B+gates+opposite))
    assert len(exc) == 7 + len(opposite) and exc == {q for q, m in S if m > 1}
    assert len(S) == len({x-c*y for (x, y), _ in S})
    U = emb(A)
    assert U[-1] in {v for v, _ in S}
    candidates = [v for v, _ in S if v not in set(emb(B+gates+[Y]))
                  and all(bad((*V, v), False) for V in sub(U, 4))]
    n = len(candidates)
    assert (G.degree(), len(S), n) == ((538, 182, 38) if paired else
        (531, 200, 1) if mode == "same" else (530, 199, 1))
    edges = [(v, w) for v, w in sub(candidates, 2)
             if all(bad((*V, v, w), False) for V in sub(U, 3))]
    assert len(edges) == (6 if paired else 0)
    if paired:
        assert {v for pair in edges for v in pair} == set(emb(opposite[1:]))
    print("G degree, positions, after sixth, pairs", G.degree(), len(S), n, len(edges))


if __name__ == "__main__":
    for (mode, sign), (K, L, y, z, r, t, q) in samples.items():
        paired = mode == "same" and sign == 1
        for j, h in [(t, q), (q, t)] if paired else [(t, q)]:
            A = seed(K, L, y, z, j, h, sign)
            print(mode, sign, A, flush=True)
            inspect(A, mode, paired)
