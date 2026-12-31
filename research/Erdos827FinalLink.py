"""Run with Python -E without -O. Requires python-flint, Singular and a C++17 compiler.
See the project derivation for specialization, pole bounds and diagonal removal.
"""

import subprocess
from collections import Counter, defaultdict
from functools import lru_cache
from itertools import combinations, permutations
from math import prod
from pathlib import Path
from tempfile import TemporaryDirectory

from flint import nmod_mat as Mat
from flint import nmod_poly as Poly

import Erdos827QuarticCheck as local
from Erdos827FinalBranches import R, complete, dr, e, invert, m, places, test
from Erdos827QuinticCheck import compare

marks = [(0, 3), (0, 5), (3, 5), (3, 4)]
basis = list(m.q.basis())
mons = sorted({a[4:] for _, _, E in basis for a, x in E})


@lru_cache(None)
def functional(mark):
    """Coefficient rows in B monomials after reducing by the A marker."""
    rows = []
    for i, (_, _, E) in enumerate(basis):
        val = defaultdict(lambda: [0] * len(mons))
        for a, c in E:
            for e0, z in m.q.canon(mark, a[:4]):
                val[e0][mons.index(a[4:])] += z * c
        uniq = {tuple(x) for x in val.values() if any(x)}
        rows.extend((i, x) for x in uniq)
    return rows


def basisorders(order):
    out = []
    for mark in marks:
        per = defaultdict(list)
        for i, row in functional(mark):
            v = min(order[j] for j, z in enumerate(row) if z)
            per[v].append((i, row))
        out.append(per)
    return out


def normalize(ar, p, N, K):
    a, b = ar
    va, vb = dr(a, p), dr(b, p)
    assert max(va, vb) + K <= N, (va, vb, N, K, p)
    return va - vb, (a // e**va * invert(b // e**vb, p, K)) % p % e**K


def weights(J, h, l, i, j, K=6):
    _b, _d, p, N, C = J
    Y = [normalize((x[k] - x[h], x[l] - x[h]), p, N, K) for k in (i, j) for x in C]

    @lru_cache(None)
    def prod(v):
        if not any(v):
            return 0, R.constant(1)
        z = next(k for k in range(4) if v[k])
        a, w = prod(v[:z] + (v[z] - 1,) + v[z + 1 :])
        return a + Y[z][0], w * Y[z][1] % p % e**K

    X = [prod(x) for x in mons]
    order = tuple(a for a, v in X)
    spaces = basisorders(order)
    ans = [[1000] * 45 for _ in marks]
    # row minimum + K is always a lower bound if all available terms vanish
    for k, Z0 in enumerate(spaces):
        for a, rows in Z0.items():
            for no, row in rows:
                if ans[k][no] <= a:
                    continue
                v = R.constant(0)
                for z, (t, x) in zip(row, X):
                    if z and t < a + K:
                        v += z * x * e ** (t - a)
                w = min(dr(v, p), K)
                ans[k][no] = min(ans[k][no], a + w)
    assert all(v < 1000 for row in ans for v in row)
    return ans


def bound(Js, h, l, i, j):
    D = {}
    for J in Js:
        b, d = J[:2]
        a = weights(J, h, l, i, j)
        if b == "inf":
            b = ()
        elif isinstance(b, int):
            b = (-b, 1)
        else:
            b = tuple(map(int, b))
            assert d == len(b) - 1
            d //= len(b) - 1
        out = D.setdefault(b, [[0] * 45 for _ in marks])
        for row, x in zip(out, a):
            for k, v in enumerate(x):
                row[k] += d * v
    return D


def deg(D):
    """Degree bounds after removing signed orders from the field norm."""
    return [
        [
            -sum((len(b) - 1 if b else 1) * v[z][k] for b, v in D.items())
            for k in range(45)
        ]
        for z in range(4)
    ]


P = m.P
q = m.q


def at(u):
    F = Poly([int(m.mod(x)(u)) for x in m.f], P)
    if F.degree() != m.D or F.gcd(F.derivative()).degree() != 0:
        return
    F = F * pow(int(F[m.D]), -1, P)

    def val(x):
        den = m.mod(x.d)(u)
        return Poly([int(m.mod(z)(u) / den) for z in x.a], P)

    if not all(m.mod(x.d)(u) for pt in m.pts for x in pt):
        return
    X = [tuple(val(x) for x in pt) for pt in m.pts]
    if any(
        any((a[i] - b[i]).gcd(F).degree() != 0 for i in range(2))
        for a, b in combinations(X, 2)
    ):
        return
    return F, X


@lru_cache(None)
def fibers(n, K):
    Y = []
    for u in range(2, P):
        if any(not m.mod(b)(u) for b in places(n)):
            continue
        a = at(u)
        if a:
            Y.append((u, *a))
        if len(Y) == K:
            break
    assert len(Y) == K
    M = Mat([[pow(u, i, P) for i in range(K)] for u, _, _ in Y], P).inv()
    return Y, M


def Bdata(fib, h, l, i, j):
    _u, F, X = fib

    def inverse(x):
        g, y, _ = x.xgcd(F)
        assert g == 1
        return y

    row = [
        (X[a][k] - X[h][k]) * inverse(X[l][k] - X[h][k]) % F
        for a in (i, j)
        for k in range(2)
    ]
    return " ".join(str(int(v[b])) for v in [F] + row for b in range(m.D))


def getwindows(k, A, h, l):
    for x, y, pt in q.mix(A, h, l):
        I = (h, l, x, y)
        edge = m.r.D[k][0][next(iter(set(range(5)) - set(I)))]
        key = tuple(sorted([0, 5, 3, 4][I.index(i)] for i in edge))
        if 4 in key and 3 not in key:
            key = tuple(sorted(3 if e == 4 else e for e in key))
            pt = pt[2:] + pt[:2]
        yield marks.index(key), pt


def interpolate(n, Js, lab, windows):
    D = bound(Js, *lab)
    degs = deg(D)
    K = (max(v for line in degs for v in line) // 32 + 1) * 32 + 4
    assert min(v for line in degs for v in line) >= 0
    pts, M = fibers(n, K)
    L = len(windows)
    data = (
        [str(m.D) + " " + str(K) + " " + str(L)]
        + [" ".join(map(str, pt)) for _, pt in windows]
        + [Bdata(fib, *lab) for fib in pts]
    )
    res = subprocess.check_output([exe], input=("\n".join(data) + "\n").encode())
    out = [list(map(int, s.split())) for s in res.splitlines()]
    assert len(out) == K * L and all(len(x) == 45 for x in out)
    # Audit two fibers against independently evaluated FLINT resultants.
    for z, w in [(0, 0), (K - 1, L - 1)]:
        F = pts[z][1]
        entries = list(map(int, Bdata(pts[z], *lab).split()))
        x, y, v, r = [Poly(entries[k * m.D : (k + 1) * m.D], P) for k in range(1, 5)]
        c, d1, d2, d3 = map(local.poly, windows[w][1])
        zero = local.poly(0)
        Z = [(zero, zero), (c, d1), (d2, d3), (x, y), (v, r)]
        assert [int(F.resultant(val)) for val in compare(Z, F)] == out[z * L + w]
    scale = []
    for u, _, _ in pts:
        values = [(int(Poly(list(b), P)(u)), d) for b, d in D.items() if b]
        assert all(x for x, _ in values)
        scale.append(
            [
                [prod(pow(x, -d[z][j], P) for x, d in values) % P for j in range(45)]
                for z in range(4)
            ]
        )
    for i, (key, pt) in enumerate(windows):
        V = Mat(
            [
                [x * y % P for x, y in zip(a, row[key])]
                for a, row in zip(out[i::L], scale, strict=True)
            ],
            P,
        )
        v = [Poly([int(x) for x in row], P) for row in (M * V).transpose().tolist()]
        for j, (p, d) in enumerate(zip(v, degs[key])):
            assert p.degree() <= d, (n, lab, pt, key, j, d, p.degree())
        yield v, any(p.degree() < d for p, d in zip(v, degs[key]))


def project(n, A, s, t, Js):
    """Intersect the projective zero sets. Different comparisons may use different sheets."""
    states = {
        (k, h, l): (None, True)
        for k in A
        for h, l in permutations(range(5), 2)
        if k != 10 or h == 0
    }
    for i, j in combinations(sorted(set(range(5)) - {s, t}), 2):
        if not states:
            break
        labels = list(states)
        windows = [w for k, h, l in labels for w in getwindows(k, A[k], h, l)]
        res = interpolate(n, Js, (s, t, i, j), windows)
        for label in labels:
            g, inf = states[label]
            for a in range(3):
                v, drop = next(res)
                inf = inf and drop
                if g is not None and g.degree() == 0:
                    continue
                y = Poly([1], P)
                for x in v:
                    y *= x
                    if g is not None:
                        y %= g
                    if not y:
                        break
                if g is None:
                    if y:
                        g = y
                else:
                    g = g.gcd(y)
            if g is not None and not inf and not g.degree():
                del states[label]
            else:
                states[label] = g, inf
    return states


order = [9, 4, 5, 10]


def pr(n, a):
    def z(i, j):
        x, y = a[i]
        v, w = a[j]
        return (x - v) * pow(y - w, -1, P) % P

    if n == 9:
        u = z(3, 4)
        t = z(0, 4) * pow(u, -1, P) % P
    if n == 4:
        t = z(2, 4)
        u = t * z(0, 3) % P
    if n == 5:
        t = z(2, 4)
        u = pow(z(1, 2), -1, P)
    if n == 10:
        t = z(1, 3) * pow(z(0, 2), -1, P) % P
        u = z(1, 4) * pow(z(0, 2), -1, P) % P
    data = at(u)
    if not data:
        return t, u, None
    F, X = data
    assert not F(t) and all(
        int(poly(t)) == val for pair, pt in zip(X, a) for poly, val in zip(pair, pt)
    )
    return t, u, F


def central_lift(u, t):
    # Hensel lift to order two on the distinguished simple sheet.
    U = local.poly(u) + local.eps
    V = local.poly(t)
    f = [m.mod(p)(U) % local.cut for p in m.f]
    for _ in range(2):
        a = sum(c * V**i for i, c in enumerate(f)) % local.cut
        d = sum(i * c * V ** (i - 1) for i, c in enumerate(f) if i) % local.cut
        V = (V - a * local.inv(d)) % local.cut
    assert not sum(c * V**i for i, c in enumerate(f)) % local.cut

    def val(x):
        return (
            sum(m.mod(p)(U) * V**i for i, p in enumerate(x.a))
            * local.inv(m.mod(x.d)(U))
            % local.cut
        )

    return [(val(x), val(y)) for x, y in m.pts]


def arguments(n):
    for h, l in combinations(range(5), 2):
        if n != 10 or h == 0 and l <= 2:
            yield h, l


def check(n, h, l):
    """One window rejects all other sheets and the punctured diagonal."""
    a = dict(list(q.samples())[:8])[n]
    t, u, F = pr(n, a)
    H = F // Poly([-t, 1], P)
    B = central_lift(u, t)

    def invh(x):
        g, v, _ = x.xgcd(H)
        assert g == 1
        return v

    def rel(A, i, inv, cut):
        return tuple(
            (A[i][z] - A[h][z]) * inv(A[l][z] - A[h][z]) % cut for z in range(2)
        )

    X = at(u)[1]
    for i, j, k in permutations(sorted(set(range(5)) - {h, l})):
        left = [tuple(map(local.poly, q.norm(a, h, l, v))) for v in (h, j, k)]
        Y = left + [rel(X, b, invh, H) for b in [i, j]]
        if not all(g.gcd(H) == 1 for g in compare(Y, H)):
            continue
        W = left + [rel(B, b, local.inv, local.cut) for b in [i, j]]

        def test(i, j, k, W):
            out = []
            labels = [h, j, k, i, j]
            for (A, D, _), g in zip(basis, local.compare(W), strict=True):
                v = next((k for k in range(3) if g[k]), 3)
                if v == 3:
                    return
                if v == 2 and not (
                    len(set(A) & set(D)) == 1 and any({1, 4} <= set(b) for b in (A, D))
                ):
                    return
                if v == 1:
                    orig = m.r.X
                    try:
                        m.r.X = [m.pts[i] for i in labels]
                        if m.r.coll(A, D):
                            return
                    finally:
                        m.r.X = orig
                out.append(v)
            return tuple(out.count(x) for x in range(3))

        out = test(i, j, k, W)
        if out:
            return i, j, k, out


def extra(n, H, L, h, l, u):
    """Retain the same root of F throughout the additional windows."""
    a = dict(list(q.samples())[:8])[n]
    F, X = at(u)

    def invf(x):
        g, v, _ = x.xgcd(F)
        assert g == 1
        return v

    def rel(i):
        return tuple(
            (X[i][z] - X[h][z]) * invf(X[l][z] - X[h][z]) % F for z in range(2)
        )

    Z = [
        tuple(map(local.poly, q.norm(a, H, L, v)))
        for v in [H, L] + sorted(set(range(5)) - {H, L})
    ] + [rel(b) for b in sorted(set(range(5)) - {h, l})]
    g = F
    hits = []
    for W in combinations(range(8), 5):
        if len(set(W) & {2, 3, 4}) < 2 or len(set(W) & {5, 6, 7}) < 2:
            continue
        v = Poly([1], P)
        for p in compare([Z[i] for i in W], F):
            v = v * p % F
        y = g.gcd(v)
        if y.degree() < g.degree():
            hits.append(W)
        g = y
        if g.degree() == 0:
            return hits
    raise AssertionError(g)


def coverage():
    # Canonicalize ordered A and unordered B shared endpoints, rotating each
    # type-10 pentad independently and preserving the matching of endpoints.
    a10 = m.r.D[10][0]
    assert all(
        tuple(sorted((v + 1) % 5 for v in edge)) == a10[(i + 1) % 5]
        for i, edge in enumerate(a10)
    )
    totals = Counter()
    for row, n in enumerate(order):
        for k in order[row:]:
            seen = set()
            for h, l in permutations(range(5), 2):
                for s, t in combinations(range(5), 2):
                    a, b, x, y = h, l, s, t
                    if n == 10:
                        if (y - x) % 5 > 2:
                            a, b, x, y = b, a, y, x
                        x, y = 0, (y - x) % 5
                    if k == 10:
                        a, b = 0, (b - a) % 5
                    seen.add((a, b, x, y))
            assert seen == {
                (a, b, x, y)
                for x, y in arguments(n)
                for a, b in permutations(range(5), 2)
                if k != 10 or a == 0
            }
            totals[n] += len(seen)
    assert totals == {9: 640, 4: 440, 5: 240, 10: 8}


def main():
    coverage()
    if not __debug__:
        raise RuntimeError("Run without -O")
    samples = list(q.samples())
    first, second = dict(samples[:8]), dict(samples[8:])
    counts = Counter()
    for n in order:
        G, d = m.r.el.base(n, *m.r.D[n][1:])
        roots = m.r.sections(n, G, d)
        for a in [first[n], second[n]]:
            assert tuple((m.r.el.F(i), m.r.el.F(j)) for i, j in a) in roots
        m.setup(n, G)
        fibers.cache_clear()
        t0, u0, F = pr(n, first[n])
        t1, u1, F1 = pr(n, second[n])
        assert F and F1 and u0 != u1
        Js = list(complete(n))
        test(n, Js)
        print("table", n, (t0, u0), (t1, u1), "120 pole sums checked", flush=True)
        A = {k: first[k] for k in order[order.index(n) :]}
        for s, t in arguments(n):
            result = project(n, A, s, t, Js)
            rev = (n, s, t) == (4, 1, 4)
            assert set(result) == {(n, s, t)} | ({(4, 4, 1)} if rev else set()), result
            counts[n, "empty"] += 20 * (len(A) - 1) + 4 - len(result)
            for (k, h, l), (g, inf) in result.items():
                assert g and not inf
                diag = (s, t) == (h, l)
                exp = Poly([-u0, 1], P) ** (35 if diag else 0)
                if not diag or (n, s, t) == (5, 0, 3):
                    u = 5628 if diag else 4891
                    exp *= Poly([-u, 1], P)
                    hits = extra(n, h, l, s, t, u)
                    assert hits == [
                        (0, 2, 3, 5, 6),
                        (1, 2, 3, 5, 7) if diag else (2, 3, 4, 5, 6),
                    ]
                    print("extra", n, h, l, s, t, u, hits, flush=True)
                    counts["extra"] += 1
                assert g == exp, (n, s, t, h, l, g.factor())
                if diag:
                    hit = check(n, h, l)
                    assert hit
                    counts[n, "diag"] += 1
                    print("diagonal", n, s, t, hit, flush=True)
    assert counts == {
        (9, "empty"): 630,
        (4, "empty"): 429,
        (5, "empty"): 230,
        (10, "empty"): 6,
        (9, "diag"): 10,
        (4, "diag"): 10,
        (5, "diag"): 10,
        (10, "diag"): 2,
        "extra": 2,
    }
    print("verified 1328 representatives", counts, flush=True)


if __name__ == "__main__":
    with TemporaryDirectory() as tmp:
        exe = str(Path(tmp) / "norm")
        subprocess.run(
            [
                "c++",
                "-std=c++17",
                "-O3",
                str(Path(__file__).with_name("Erdos827FinalNorm.cpp")),
                "-o",
                exe,
            ],
            check=True,
        )
        main()
