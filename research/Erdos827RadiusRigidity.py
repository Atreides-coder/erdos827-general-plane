"""Rational controls for radius-table rigidity. Standard library only."""

from collections import Counter
from fractions import Fraction as F
from itertools import combinations as C
from itertools import permutations, product
from math import isqrt

import Erdos827SwitchSpectrum as old
from Erdos827SpreadCounts import color

if not __debug__:
    raise RuntimeError("Enable assertions")
V = range(13)
Q4 = list(C(V, 4))
E = list(C(V, 2))


def key(*t):
    return tuple(sorted(t))


def edge(x, i, j):
    return x[key(i, j)] if i != j else F(0)


def pp(p, i, j, k):
    return p[key(i, j, k)]


def reduce_rows(rows):
    basis = {}
    for row in rows:
        row = list(map(F, row))
        for i in sorted(basis):
            if row[i]:
                m = row[i]
                row = [x - m * y for x, y in zip(row, basis[i])]
        if not any(row):
            continue
        i = next(i for i, x in enumerate(row) if x)
        row = [x / row[i] for x in row]
        for j, b in list(basis.items()):
            if b[i]:
                basis[j] = [x - b[i] * y for x, y in zip(b, row)]
        basis[i] = row
    return basis


def solve(rows, n):
    b = reduce_rows(rows)
    assert set(b) == set(range(n))
    return [b[i][-1] for i in range(n)]


def observers(p, q):
    a, b, c, d = q
    for o in V:
        if o in q:
            continue
        A = pp(p, o, a, b) * pp(p, o, c, d)
        B = pp(p, o, a, c) * pp(p, o, b, d)
        H = pp(p, o, a, d) * pp(p, o, b, c)
        yield A / B, F(1), H / B


def six(r):
    a, b, c = r
    return [a * a, b * b, c * c, -2 * a * b, -2 * a * c, -2 * b * c]


def split(a, b, c, d):
    return key(key(a, b), key(c, d))


def parts(q):
    a, b, c, d = q
    return [split(a, b, c, d), split(a, c, b, d), split(a, d, b, c)]


def ratios(p):
    obs = {q: list(dict.fromkeys(observers(p, q))) for q in Q4}
    vals = {}
    stats = Counter(map(len, obs.values()))
    if max(stats) == 1:
        return None
    for q, rows in obs.items():
        if len(rows) < 5:
            continue
        r = reduce_rows(map(six, rows))
        assert set(r) == set(range(5))
        v = [-r[j][-1] for j in range(5)] + [1]
        vals[q] = dict(zip(parts(q), [v[0], v[3], v[4]]))
    seed = len(vals)
    while len(vals) < 715:
        before = len(vals)
        for q in Q4:
            if q in vals:
                continue
            # Two solved replacements give one ratio. Collect them by partition.
            known = {}
            for e in V:
                if e in q:
                    continue
                for a, b in C(q, 2):
                    c, d = [i for i in q if i not in (a, b)]
                    r = vals.get(key(a, b, c, e))
                    s = vals.get(key(a, b, d, e))
                    if r and s:
                        h = (
                            r[split(a, c, b, e)]
                            / r[split(a, e, b, c)]
                            * s[split(a, e, b, d)]
                            / s[split(a, d, b, e)]
                        )
                        known[split(a, c, b, d), split(a, d, b, c)] = h
                if len(known) >= 2 or (known and len(obs[q]) >= 3):
                    break
            if not known:
                continue
            (u, v), h = next(iter(known.items()))
            w = next(t for t in parts(q) if t not in (u, v))
            table = {u: h, v: F(1)}
            for (i, j), f in known.items():
                if i == w:
                    table[w] = f * table[j]
                if j == w:
                    table[w] = table[i] / f
            if w not in table:
                if len(obs[q]) < 3:
                    continue
                eq = []
                for row in obs[q]:
                    t = dict(zip(parts(q), row))
                    a, b, c = t[u] * h, t[v], t[w]
                    eq.append([-2 * c * (a + b), c * c, -((a - b) ** 2)])
                z, zz = solve(eq, 2)
                assert z * z == zz
                table[w] = z
            vals[q] = table
        assert len(vals) > before
    for q, tab in vals.items():
        u, v, w = [tab[x] for x in parts(q)]
        assert min(u, v, w) > 0
        assert all(
            (a * u + b * v - c * w) ** 2 == 4 * a * b * u * v for a, b, c in obs[q]
        )
    print(
        "  row counts", sorted(stats.items()), "direct / propagated", seed, 715 - seed
    )
    return vals


def frame(d, i, j, k, indices):
    a, b, c = [edge(d, x, y) for x, y in [(i, j), (i, k), (j, k)]]
    t = (a + b - c) / 2
    det = a * b - t * t
    assert a > 0 and det > 0

    def norm(x, y):
        return a * x * x + 2 * t * x * y + b * y * y

    coords = {}
    for l in indices:
        r = edge(d, i, l)
        s = (r + a - edge(d, j, l)) / 2
        u = (r + b - edge(d, k, l)) / 2
        coords[l] = ((b * s - t * u) / det, (a * u - t * s) / det)
    for x, y in C(indices, 2):
        assert norm(*(u - v for u, v in zip(coords[x], coords[y]))) == edge(d, x, y)
    return coords, norm, (a, b, t, det)


def invert(p, vals):
    def quotient(i, j, k):
        tab = vals[key(0, i, j, k)]
        return tab[split(i, j, 0, k)] / tab[split(i, k, 0, j)]

    d = {(1, 2): F(1)}
    for j in range(3, 13):
        d[1, j] = quotient(1, j, 2)
    for i, j in C(range(2, 13), 2):
        d[i, j] = d[1, i] * quotient(i, j, 1)
    y, norm, (a, b, t, det) = frame(d, 1, 2, 3, range(1, 13))
    rows = []
    for i, j in d:
        x1, y1 = y[i]
        x2, y2 = y[j]
        l, m, n = y1 - y2, x2 - x1, x1 * y2 - x2 * y1
        rows.append(
            [
                l * l,
                m * m,
                n * n,
                2 * l * m,
                2 * l * n,
                2 * m * n,
                pp(p, 0, i, j) * (b * l * l - 2 * t * l * m + a * m * m) / det,
            ]
        )
    u, v, h, w, r, s = solve(rows, 6)
    assert h > 0 and (u * h, v * h, w * h) == (r * r, s * s, r * s)
    X = {(0, i): 1 / (h * norm(x - r / h, z - s / h)) for i, (x, z) in y.items()}
    for (i, j), value in d.items():
        X[i, j] = h * value * X[0, i] * X[0, j]
    return X


def sqrtq(x):
    a = F(isqrt(x.numerator), isqrt(x.denominator))
    assert a * a == x  # rational controls only
    return a


def weights(prod):
    # Recover positive weights divided by weight 01.
    def ratio(i, j, k):
        a, b = [u for u in V if u not in (i, j, k)][:2]

        def r(x, y):
            return pp(prod, i, x, y) / pp(prod, j, x, y)

        return sqrtq(r(k, a) * r(k, b) / r(a, b))

    w = {(0, 1): F(1)}
    for i in range(2, 13):
        w[0, i] = ratio(i, 1, 0)
    for i, j in C(range(1, 13), 2):
        w[i, j] = w[0, i] * ratio(j, 0, i)
    assert (
        len({prod[q] / (w[i, j] * w[i, k] * w[j, k]) for q in prod for i, j, k in [q]})
        == 1
    )
    return w


def conic(p):
    W = weights({k: 1 / v for k, v in p.items()})
    I = (0, 1, 2)

    def mat(J):
        return [[edge(W, i, j) for i in I] for j in J]

    rank = len(reduce_rows(mat((3, 4, 5))))
    print("  conic disjoint block rank", rank)
    if rank == 2:
        return None
    assert rank == 3
    rows = {}
    for k in V:
        J = [j for j in V if j not in I and j != k][:3]
        s = solve([row + [edge(W, j, k)] for row, j in zip(mat(J), J)], 3)
        rows[k] = s
    solutions = []
    for a, b in product((1, -1), repeat=2):
        e = (1, a, b)
        signs = {i: sum(x * y for x, y in zip(e, r)) for i, r in rows.items()}
        if all(abs(v) == 1 for v in signs.values()):
            solutions.append((e, signs))
    assert len(solutions) == 1
    e, signs = solutions[0]
    print("  signed affine chart", "".join("+" if signs[i] == 1 else "-" for i in V))
    Y = {i: [r[j] * e[j] / signs[i] for j in (1, 2)] for i, r in rows.items()}
    X = weights({q: old.area(*(Y[i] for i in q)) ** 2 / p[q] for q in p})
    _, _, (_, _, _, det) = frame(X, 0, 1, 2, V)
    scale = det / (X[0, 1] * X[0, 2] * X[1, 2] * p[0, 1, 2])
    return {e: x * scale for e, x in X.items()}


def recover(p):
    rs = ratios(p)
    return conic(p) if rs is None else invert(p, rs)


def tests(p, X):
    old.P = 0
    n = m = 0
    for a, b, c in C(V, 3):
        x, y, z = [X[e] for e in C((a, b, c), 2)]
        assert 4 * x * y * z * p[a, b, c] == 4 * x * y - (x + y - z) ** 2
        for d in V:
            if d in (a, b, c):
                continue
            A, B, H = x * pp(p, a, b, d), y * pp(p, a, c, d), z * pp(p, b, c, d)
            assert (A + B - H) ** 2 == 4 * A * B * (1 - H)
            n += 1
    for a, b in E:
        x = X[a, b]
        for c, d in permutations([i for i in V if i not in (a, b)], 2):
            t = edge(X, a, c) / edge(X, b, c)
            f = old.quart(
                *(x * pp(p, *q) for q in [(a, b, c), (a, b, d), (a, c, d), (b, c, d)])
            )
            r = F(0)
            for v in reversed(f):
                r = r * t + v
            assert t > 0 and not r
            m += 1
    assert (n, m) == (2860, 8580)
    print("  equations / positive-root evaluations", n, m, "T012", X[0, 2] / X[1, 2])


def control(name, points, full=False, rect=False):
    print(name)
    A = [tuple(map(F, z)) for z in points]
    p = {q: old.p(*(A[i] for i in q)) for q in C(V, 3)}
    assert min(p.values()) > 0
    for q in Q4:
        assert (
            len(reduce_rows([[x, y, x * x + y * y, 1] for i in q for x, y in [A[i]]]))
            == 4
        )
    bad = sum(len({p[q] for q in C(w, 3)}) < 10 for w in C(V, 5))
    X = recover(p)
    print("  bad / good", bad, 1287 - bad)
    if rect:
        assert X is None and bad < 1287
        return
    assert X == {(i, j): old.dist(A[i], A[j]) for i, j in E}
    print("  recovered 78 / 78")
    if full:
        tests(p, X)
    return p


def main():
    p = control("adjacent double hits", old.X, True)
    q = (0, 1, 2, 3)
    p[0, 1, 4] *= 2
    assert len(reduce_rows(map(six, observers(p, q)))) == 6
    print("changed p014: rank 6, rejected")
    parabola = [(i, i * i) for i in range(1, 14)]
    for k in (7, 8, 12, 13):
        control(
            f"parabola {k}",
            parabola[:k] + [(i, -(i**3)) for i in range(k + 1, 14)],
            k == 13,
        )
    for s in [1, -1]:
        control(
            "ellipse" if s == 1 else "ordinary hyperbola",
            [
                (F(2 * (1 - s * i * i), 1 + s * i * i), F(2 * i, 1 + s * i * i))
                for i in range(2, 15)
            ],
        )
    tt = [F(i) if i % 2 == 0 else F(1, i) for i in range(2, 15)]
    control(
        "ordinary hyperbola, both components",
        [(2 * (1 + t * t) / (1 - t * t), 2 * t / (1 - t * t)) for t in tt],
    )
    control("rectangular hyperbola", [(i, F(1, i)) for i in range(2, 15)], rect=True)
    c = {t: color(t) for t in C(V, 3)}
    assert all(len({c[t] for t in C(w, 3)}) < 10 for w in C(V, 5))
    assert all(c[t] == c[key(*(i ^ 1 if i < 2 else i for i in t))] for t in c)
    print("abstract control: all 1287 bad, preserves every color under (01)")


def cyclic_control():
    # Merge six disjoint pairs of shift orbits. No value is assigned to a color.
    merged = {
        (0, 2, 8): (0, 1, 4),
        (0, 2, 7): (0, 1, 10),
        (0, 3, 8): (0, 1, 2),
        (0, 2, 5): (0, 1, 7),
        (0, 1, 8): (0, 2, 4),
        (0, 1, 9): (0, 3, 6),
    }

    def shift(t, j):
        return key(*((i + j) % 13 for i in t))

    def col(t):
        r = min(shift(t, j) for j in V)
        return merged.get(r, r)

    tab = {t: col(t) for t in C(V, 3)}
    assert all(tab[shift(t, 1)] == tab[t] for t in tab)
    assert (
        max(
            max(Counter(tab[key(i, j, x)] for x in V if x not in (i, j)).values())
            for i, j in E
        )
        == 2
    )
    marks = {q for q in Q4 if len({tab[t] for t in C(q, 3)}) < 4}
    assert len(marks) == 78 and all(len({tab[t] for t in C(q, 3)}) == 3 for q in marks)
    z = n = 0
    for w in C(V, 5):
        m = sum(tab[t] == tab[u] for t, u in C(C(w, 3), 2))
        assert m
        if marks.isdisjoint(C(w, 4)):
            z += 1
            n += m
    print(
        "shift +1: colors, marks, bad, unmarked windows, full-support pairs therein",
        len(set(tab.values())),
        len(marks),
        1287,
        z,
        n,
    )

    dispersed_control(tab.copy())

    # Break literal shift invariance while preserving all-window coverage.
    tab[0, 1, 3] = (0, 1, 4)
    diff = [t for t in tab if tab[t] != tab[shift(t, 1)]]
    assert len(diff) == 2
    assert all(any(tab[t] != tab[shift(t, j)] for t in tab) for j in range(1, 13))
    assert (
        max(
            max(Counter(tab[key(i, j, x)] for x in V if x not in (i, j)).values())
            for i, j in E
        )
        == 2
    )
    counts = Counter(
        tuple(sorted(Counter(tab[t] for t in C(q, 3)).values())) for q in Q4
    )
    assert all(max(k) <= 2 for k in counts)
    assert all(len({tab[t] for t in C(w, 3)}) < 10 for w in C(V, 5))
    print(
        "changed color 013: all 1287 bad, shift differences",
        diff,
        "four-set multiplicities",
        sorted(counts.items()),
    )

    # Distinguish every point by incident color counts, or refine by neighbor data.
    tag = [0] * 13
    for _ in range(13):
        labels = [
            tuple(
                sorted(
                    (tab[key(i, a, b)], *sorted([tag[a], tag[b]]))
                    for a, b in C(V, 2)
                    if i not in (a, b)
                )
            )
            for i in V
        ]
        tag = [labels.index(x) for x in labels]
        if len(set(tag)) == 13:
            break
    print("number of vertex classes after color refinement", len(set(tag)))
    assert len(set(tag)) == 13


def dispersed_control(p):
    W = {t: [list(C(w, 3)) for w in C(V, 5) if set(t) <= set(w)] for t in p}

    def ok(t, x):
        for i, j in C(t, 2):
            if sum(p[tuple(sorted((i, j, u)))] == x for u in V if u not in (i, j)) >= 2:
                return False
        for w in W[t]:
            s = {p[u] for u in w if u != t}
            if len(s) == 9 and x not in s:
                return False
        for q in C(V, 4):
            if set(t) <= set(q) and len({p[u] if u != t else x for u in C(q, 3)}) < 3:
                return False
        for i, j in C(t, 2):
            u = next(a for a in t if a not in (i, j))
            for b in V:
                if b in t or p[tuple(sorted((i, j, b)))] != x:
                    continue
                for c in V:
                    if c in t or c == b:
                        continue
                    for d in (i, j):
                        if p[tuple(sorted((u, d, c)))] == p[tuple(sorted((b, d, c)))]:
                            return False
        return True

    def diff():
        d = [Counter(p[t] for t in p if i in t) for i in V]
        return Counter(sum((d[i] - d[j]).values()) for i, j in C(V, 2))

    init = p.copy()
    for t in p:
        for x in sorted(set(init.values())):
            if x != p[t] and ok(t, x):
                p[t] = x
                break

    assert min(diff()) == 5
    assert sum(p[t] != init[t] for t in p) == 132
    assert all(len({p[t] for t in C(w, 3)}) < 10 for w in C(V, 5))
    assert Counter(len({p[t] for t in C(q, 3)}) for q in Q4) == Counter(
        {4: 528, 3: 187}
    )
    assert all(
        max(Counter(p[key(i, j, x)] for x in V if x not in (i, j)).values()) <= 2
        for i, j in E
    )
    for o, t in C(V, 2):

        def match(i, j, o=o, t=t):
            return p[tuple(sorted((o, i, j)))] == p[tuple(sorted((t, i, j)))]

        assert all(
            match(i, j) + match(i, k) + match(j, k) <= 1
            for i, j, k in C([x for x in V if x not in (o, t)], 3)
        )
    rows = []
    for i, j in E:
        for u, v in C([x for x in V if x not in (i, j)], 2):
            if p[tuple(sorted((i, j, u)))] == p[tuple(sorted((i, j, v)))]:
                r = [0] * len(E)
                for a in (u, v):
                    for b, h in [(i, 1), (j, -1)]:
                        r[E.index(tuple(sorted((a, b))))] = h
                rows.append(r)

    assert len(rows) == 187

    def eliminate(start):
        for k in range(start, 78):
            z = next(
                (
                    (i, j)
                    for i in range(k, len(rows))
                    for j in range(k, 78)
                    if abs(rows[i][j]) == 1
                ),
                None,
            )
            if not z:
                return k
            i, j = z
            rows[i], rows[k] = rows[k], rows[i]
            if rows[k][j] == -1:
                rows[k] = [-x for x in rows[k]]
            for r in rows:
                r[j], r[k] = r[k], r[j]
            for i, r in enumerate(rows):
                if i != k and r[k]:
                    rows[i] = [x - r[k] * y for x, y in zip(r, rows[k])]
        return 78

    k = eliminate(0)
    assert k == 65
    # For every resulting row r we only need that 2r lies in the integral span.
    for n in range(k, len(rows)):
        assert not any(x % 2 for x in rows[n])
        rows[n] = [x // 2 for x in rows[n]]
    assert eliminate(k) == 77
    assert all(
        row == [int(i == j) for j in range(77)] + [-1]
        for i, row in enumerate(rows[:77])
    )
    print(
        "dispersed control: 132 changes, all 1287 bad, 187 marked, min incident color difference 5, direction pivots 65+12"
    )


if __name__ == "__main__":
    main()
    cyclic_control()
