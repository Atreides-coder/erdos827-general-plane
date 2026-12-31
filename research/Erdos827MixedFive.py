"""Rank-four pentads with both four- and five-point equalities. See the proof note.
Run with Python 3.10+, python-flint 0.9.0 and assertions enabled.
"""

import math
from collections import defaultdict
from functools import cache
from itertools import combinations_with_replacement

from Erdos827DoubleFive import center, centers, rot, sc
from Erdos827GenericFive import (
    PP,
    add,
    c,
    cc,
    cross,
    diff,
    exact,
    fq_default_ctx,
    fq_default_poly_ctx,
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
from Erdos827TwoMarks import tangents

if not __debug__:
    raise SystemExit("Enable assertions")
cases = [
    ((0, 1, 2), (2, 3, 4)),
    ((0, 1, 4), (0, 2, 3)),
    ((0, 1, 4), (2, 3, 4)),
    ((0, 2, 3), (1, 2, 4)),
    ((0, 2, 4), (1, 3, 4)),
]


def gen(n):
    a, b, g, d = [29, 53, 83, 103] if second else [7, 13, 18, 31]
    m = 3 if n in (0, 3) else 2
    U, V = cases[n]
    if m in U:
        U, V = V, U
    i, j = [k for k in V if k != m]
    for h in range(2 if n == 1 else 0, 100):
        B = [(0, 0), (1, 0), (a, b), (g, d + h)]
        B.insert(m, None)
        D = center(B[0], B[1], B[5 - m])
        D = D[0] % p, -D[1] % p
        W = centers(B, i, j, U)
        if not W or W[0] == W[1]:
            continue
        out = []
        for C in W:
            r = diff(C, D)
            u = norm(r) % p
            v = norm(D)
            w = norm(diff(C, B[i]))
            v0 = (v - w + u) % p
            disc = (4 * v * u - v0 * v0) % p
            z = pow(disc, (p + 1) // 4, p)
            if not u or not disc or z * z % p != disc:
                break
            for e in (z, -z):
                x = add(D, sc(pow(2 * u, -1, p), add(sc(v0, r), sc(e, rot(r)))))
                if i in (0, 1) and x[0] % p == i and not x[1] % p:
                    continue
                A = list(B)
                A[m] = x
                out.append(A)
        else:
            assert len(out) == (2 if i in (0, 1) else 4) and len(
                {u[m] for u in out}
            ) == len(out)
            print("case", n, "h", h, flush=True)
            return out


def divided(B):
    V = [v for v in sub(B, 4) if len({rr(*u) for u in sub(v, 3)}) == 4]
    rows = []
    for v in V:
        row = window(v)
        for j, f in enumerate(row):
            if f.total_degree() == 4:
                for u in sub(B, 3):
                    d = cc(*u)
                    if not f % d:
                        row[j] = exact(f, d)
                        break
        rows.append(row)
    return V, rows


@cache
def field(d):
    F = fq_default_ctx(p, d)
    return F, fq_default_poly_ctx(F)


def fiber(rows, G):
    out = defaultdict(list)
    rs = [[[(*u, int(l)) for u, l in f.to_dict().items()] for f in r] for r in rows]
    idx = 0
    for f, m in G.factor()[1]:
        d = f.degree()
        F, P = field(d)
        # One representative per irreducible, including merges in the weight.
        a = P([int(z) for z in f]).roots()[0][0]
        pw = [a**j for j in range(7)]
        H = P([])
        for row in rs:
            A = []
            for g in row:
                v = [F(0)] * 7
                for i, j, k in g:
                    v[j] += pw[i] * k
                A.append(P(v))
            while len(A) > 1:
                A = [
                    A[i] * A[i + 1] if i + 1 < len(A) else A[i]
                    for i in range(0, len(A), 2)
                ]
            H = H.gcd(A[0])
        if H.degree() <= 0:
            # No common vertical solution over the algebraic closure.
            continue
        roots = H.roots()
        assert sum(mul for _, mul in roots) == H.degree(), (
            d,
            m,
            H.degree(),
            len(roots),
        )
        for y, _ in roots:
            # Charge the entire projected multiplicity to each point of this fiber.
            out[d].append((idx, (a + c * y, y), m))
            idx += d
    return out


@cache
def embed(d, l):
    F, P = field(l)
    if d == l:
        return lambda x: x
    g = P([int(x) for x in field(d)[0].modulus()]).roots()[0][0]
    return lambda a: (
        sum(int(z) * g**i for i, z in enumerate(a.to_list()) if int(z))
        if not a.is_zero()
        else F(0)
    )


def testg(B, pts):
    W = {}
    for d in pts:
        for i, x, m in pts[d]:
            for j in range(d):
                W[i + j] = m
    adj = {i: set() for i in W}
    T = list(sub(range(5), 3))

    @cache
    def old(l):
        F, _P = field(l)
        return [tuple(map(F, v)) for v in B]

    # Consistent embeddings are needed within each pair of degree classes.
    @cache
    def data(d, l):
        A = old(l)
        u = embed(d, l)
        D = []
        for i, (x, y), m in pts[d]:
            t = (u(x), u(y))
            for j in range(d):
                dist = [norm(diff(t, a)) for a in A]
                val = []
                for V in T:
                    radii = set()
                    for g, h in sub(V, 2):
                        v = cross(t, A[g], A[h])
                        if v.is_zero():
                            break
                        radii.add(dist[g] * dist[h] * norm(diff(A[g], A[h])) / (v * v))
                    val.append(
                        radii
                        if len(radii) == 3
                        and field(l)[0](rr(*(B[r] for r in V))) not in radii
                        else None
                    )
                D.append((i + j, t, dist, val))
                t = t[0] ** p, t[1] ** p
        return D

    def edge(x, y, A):
        _, a, u, V = x
        _, b, v, U = y
        h = norm(diff(a, b))
        Z = {}
        for j in range(10):
            if not V[j] or not U[j] or not V[j].isdisjoint(U[j]):
                continue
            q = V[j] | U[j]
            q.add(field(l)[0](rr(*(B[r] for r in T[j]))))
            for r in T[j]:
                if r not in Z:
                    den = cross(a, b, A[r])
                    Z[r] = None if den.is_zero() else u[r] * v[r] * h / (den * den)
                z = Z[r]
                if z is None or z in q:
                    break
                q.add(z)
            else:
                return False
        return True

    total = 0
    for d, e in combinations_with_replacement(sorted(pts), 2):
        l = math.lcm(d, e)
        g = math.gcd(d, e)
        A = old(l)
        I = data(d, l)
        J = data(e, l)
        # Representatives of the diagonal Frobenius action on unordered pairs.
        for i in range(0, len(I), d):
            for j in range(i if d == e else 0, len(J), e):
                for r in range(g):
                    if i == j and d == e and (r == 0 or r * 2 > d):
                        continue
                    total += l // 2 if d == e and i == j and r * 2 == d else l
                    if edge(I[i], J[j + r], A):
                        if d != e and g > 1:
                            # Allow every relative Frobenius shift across different fields.
                            for ii in range(i, i + d):
                                for jj in range(j, j + e):
                                    v1, v2 = I[ii][0], J[jj][0]
                                    adj[v1].add(v2)
                                    adj[v2].add(v1)
                            continue
                        for k in range(l):
                            s1 = I[i + k % d][0]
                            s2 = J[j + (r + k) % e][0]
                            adj[s1].add(s2)
                            adj[s2].add(s1)
    assert total == len(W) * (len(W) - 1) // 2

    def cl(C):
        return max(
            [0] + [W[i] + cl({j for j in adj[i] if j in C and i < j}) for i in C]
        )

    bound = cl(set(W))
    print(
        "positions, edges, max degree, weight",
        len(W),
        sum(map(len, adj.values())) // 2,
        max(map(len, adj.values())),
        bound,
        flush=True,
    )
    assert bound < 8
    data.cache_clear()
    old.cache_clear()
    return bound


def check(B, n):
    assert all(norm(diff(a, b)) % p for a, b in sub(B, 2))
    assert all(cross(*U) % p for U in sub(B, 3))
    assert all(cc(a, b, g)((x - c * y) % p, y % p) for a, b, g, (x, y) in sub(B, 4))
    assert rr(B[0], B[1], B[2]) == rr(B[0], B[1], B[3])
    u, w = cases[n]
    assert rr(*(B[i] for i in u)) == rr(*(B[i] for i in w))
    assert len({rr(*u) for u in sub(B, 3)}) == 8
    V, rows = divided(B)
    assert len(V) == 4
    # Use original rows for the local checks. Drop old circumcircles for projection.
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
    for a in B:
        tangents(orig, a, [33 if a in v else 2 + (n == 0) for v in V])
    ban = B[:]
    for u, w in sub(list(sub(range(5), 3)), 2):
        if len(set(u + w)) == 5 and rr(*(B[i] for i in u)) == rr(*(B[i] for i in w)):
            a = B[next(iter(set(u) & set(w)))]
            g = diff(add(center(*(B[i] for i in u)), center(*(B[i] for i in w))), a)
            tangents(orig, g, [4 if a in v else 1 + 2 * (n == 0) for v in V])
            ban.append(g)
    exc = {tuple(map(field(1)[0], x)) for x in ban}
    assert len(exc) == 6 + (n == 0)
    assert all(f.total_degree() == f.degrees()[1] for row in rows for f in row)
    G = projection(rows)
    L = fiber(rows, G)
    print("degree", G.degree(), flush=True)
    L[1] = [v for v in L[1] if v[1] not in exc]
    testg(B, L)


if __name__ == "__main__":
    for n in range(5):
        for B in gen(n):
            check(B, n)
