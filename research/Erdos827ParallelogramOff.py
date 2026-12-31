"""Generic parallelogram 0+3=1+2 with a free point 4, off-H extensions.

Usage: .venv-827/bin/python Erdos827ParallelogramOff.py [--second].
Needs python-flint 0.9.0. All windows use all radius comparisons.
"""

import math
from collections import Counter
from functools import cache
from itertools import combinations_with_replacement

from Erdos827AllTwoMarks import exclude, merge
from Erdos827GenericFive import (
    PP,
    X,
    add,
    angle,
    bad,
    c,
    cc,
    cross,
    det,
    diff,
    exact,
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


def evaluate(h, Q, F):
    xx, yy = Q[0] - c * Q[1], Q[1]
    return sum((int(z) * xx**j * yy**v for (j, v), z in h.to_dict().items()), F(0))


def label_indices(B, v):
    """Reconstruct window(v)'s 39 slots before any specialization.
    For each chord ab the two other vertices in order give H, M, H, M,
    then two full 5-point comparisons K and (for a=v[0]) one D.
    For the diagonal only, return the H index with third corner and the
    M index with e, adjusted for the subsequent deletion of H.
    """
    names = []
    for a, b in sub(v, 2):
        for u in v:
            if u not in (a, b):
                names.extend([("H", a, b, u), ("M", a, b, u)])
        names.extend([None, None])
        if a == v[0]:
            names.append(None)
    assert len(names) == 39
    i, j = (0, 3) if B[0] in v and B[3] in v else (1, 2)
    k = next(q for q in v if q not in (B[i], B[j], B[4]))
    h = names.index(("H", B[i], B[j], k))
    del names[h]
    return (i, j), h, names.index(("M", B[i], B[j], B[4]))


def anchors():
    a, b, x, y = (29, 53, 83, 103) if second else (7, 13, 18, 31)
    B = [(0, 0), (1, 0), (a, b), (a + 1, b), (x, y)]
    print("p", p, "c", c, "anchors", B)
    assert all(norm(diff(i, j)) % p for i, j in sub(B, 2))
    assert all(cross(*t) % p for t in sub(B, 3))
    assert all(cc(i, j, k)((u - c * v) % p, v % p) for i, j, k, (u, v) in sub(B, 4))
    assert len({rr(*t) for t in sub(B[:4], 3)}) == 2
    assert len({rr(*t) for t in sub(B, 3)}) == 8
    V, rows = divided(B)
    orig = [window(v) for v in V]
    assert len(V) == 4 and all(B[4] in v for v in V)
    # Common support H. Check the omitted equation is the expected one
    # for the appropriate antipodes in each triple (before reduction as well).
    H = det(angle(B[1], B[2], X), angle(B[1], B[2], B[0]))
    assert H.total_degree() == 2 and H(B[4][0] - c * B[4][1], B[4][1])
    for v, poly, raw in zip(V, rows, orig, strict=True):
        (i, j), h, mirror_slot = label_indices(B, v)
        k = next(q for q in v if q not in (B[i], B[j], B[4]))
        f = det(angle(B[i], B[j], X), angle(B[i], B[j], k))
        assert not f % H
        for r in (poly, raw):
            assert r[h] == f
            del r[h]
            assert all(g % H for g in r)
        u, w, e = B[i], B[j], B[4]
        g = exact(
            norm(diff(u, w)) * norm(diff(u, X)) * norm(diff(w, X))
            - rr(u, w, e) * cross(u, w, X) ** 2,
            cc(u, w, e),
        )
        assert poly[mirror_slot] == raw[mirror_slot] == g
        assert all(g.total_degree() == g.degrees()[1] for g in poly + raw)
        assert sum(g.total_degree() for g in raw) == 112
        assert (
            sum(
                g.total_degree() == 2
                and bool(initial(g, 2) % PP([(1 + c * c) % p, 2 * c, 1], p))
                for g in raw
            )
            == 11
        )
    infinity(orig)
    for z in B:
        tangents(orig, z, [33 - (z != B[4]) if z in v else 1 for v in V])
    return B, V, H, rows


def candidates(B, V, H, rows):
    G = projection(rows)
    assert G.degree() == 1756
    L = fiber(rows, G)
    ban = {tuple(map(field(1)[0], x)) for x in B}
    assert ban <= {Q for _, Q, _ in L[1]}
    L[1] = [r for r in L[1] if r[1] not in ban]
    counts = Counter()
    for d in L:
        F, _ = field(d)
        A = [tuple(map(F, u)) for u in B]
        M = []
        for i, Q, m in L[d]:

            def ev(h, q=Q, K=F):
                return evaluate(h, q, K)

            # The two points on isotropic lines through e and e*.
            if (
                norm(diff(Q, A[4])).is_zero()
                and norm(diff(Q, diff(add(A[0], A[3]), A[4]))).is_zero()
            ):
                exclude(rows, d, Q, [1] * 4)
                counts["iso"] += d
                continue
            if ev(H).is_zero():
                Z = [
                    (s, t)
                    for s in [0, 3]
                    for t in [1, 2]
                    if ev(cc(B[s], B[t], B[4])).is_zero()
                ]
                if Z:
                    # Transverse intersections of H with the old circle s,t,e.
                    assert len(Z) == 1
                    s, t = Z[0]
                    C0 = cc(B[s], B[t], B[4])
                    assert det(
                        tuple(ev(H.derivative(j)) for j in (0, 1)),
                        tuple(ev(C0.derivative(j)) for j in (0, 1)),
                    ) != F(0)
                    assert all(not norm(diff(Q, u)).is_zero() for u in A)
                    assert all(not cross(*pair, Q).is_zero() for pair in sub(A, 2))
                    assert sum(ev(cc(*pair)).is_zero() for pair in sub(B, 3)) == 1
                    exclude(
                        rows, d, Q, [3 if B[s] in v and B[t] in v else 2 for v in V]
                    )
                    counts[s, t] += d
                    continue
            if m > 1:
                assert merge(B, d, Q) == (0, False)
                counts["merged"] += d
                m = 1
            M.append((i, Q, m))
        L[d] = M
    print("D", G.degree(), "local checks", counts)
    assert counts == {"iso": 2, "merged": 5, (0, 1): 2, (0, 2): 2, (3, 1): 2, (3, 2): 2}
    return L


def mirror(B, V, rows, Q, F):
    # If only one factor survives in a window, any lift must satisfy it.
    # Identify forced reflection of a fixed old circle in the diagonal ij.
    out = set()
    for v, r in zip(V, rows, strict=True):
        pair, _, slot = label_indices(B, v)
        indices = [index for index, f in enumerate(r) if evaluate(f, Q, F).is_zero()]
        assert indices
        if indices == [slot]:
            out.add(pair)
    return out


# Adapted from Erdos827MixedFive.testg; keep all edges for the 4-clique test.
def graph(B, pts):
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

    assert set(W.values()) == {1}
    data.cache_clear()
    old.cache_clear()
    return adj


def check_cliques(B, V, rows, pts, adj):
    def cliques(prefix, choices):
        if len(prefix) == 4:
            yield prefix
            return
        for i in sorted(choices):
            yield from cliques((*prefix, i), {j for j in choices & adj[i] if j > i})

    degrees = {i + j: d for d in pts for i, _, _ in pts[d] for j in range(d)}
    F, _ = field(2)
    A = [tuple(map(F, u)) for u in B]
    small = {}
    for d in (1, 2):
        lift = embed(d, 2)
        for i, z, _ in pts[d]:
            q = tuple(map(lift, z))
            for j in range(d):
                small[i + j] = q
                q = tuple(e**p for e in q)
    assert len(adj) == 490
    counts = Counter()
    for ids in cliques((), set(adj)):
        # Degrees 1 and 2 already live in the same quadratic field.
        assert all(degrees[i] in (1, 2) for i in ids)
        Z = [small[i] for i in ids]
        assert len(set(Z)) == 4
        marks = [mirror(B, V, rows, z, F) for z in Z]
        if any(a & b for a, b in sub(marks, 2)):
            counts["common mirror"] += 1
            continue
        # Extra window using two old points and three new ones.
        assert any(
            not bad(a + b, False)
            and all(not cross(*r).is_zero() for r in sub(a + b, 3))
            for a in sub(A, 2)
            for b in sub(Z, 3)
        )
        counts["good five"] += 1
    print(
        "positions",
        len(adj),
        "edges",
        sum(map(len, adj.values())) // 2,
        "max degree",
        max(map(len, adj.values())),
        "4-cliques excluded",
        counts,
    )
    assert counts == {"common mirror": 2, "good five": 2}
    print("Off H, at most THREE additional points beyond point 4.")


if __name__ == "__main__":
    B, V, H, rows = anchors()
    pts = candidates(B, V, H, rows)
    check_cliques(B, V, rows, pts, graph(B, pts))
