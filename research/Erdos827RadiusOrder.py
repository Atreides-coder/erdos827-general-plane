"""Order and sign test for equal-radius constraints. Only --solve needs python-sat."""

import argparse
import gzip
import subprocess
from collections import Counter
from fractions import Fraction as F
from functools import cache
from itertools import combinations as C
from itertools import pairwise, permutations
from pathlib import Path

import Erdos827RadiusRigidity as rigidity
import Erdos827SwitchSpectrum as old

if not __debug__:
    raise RuntimeError("Enable assertions")
V = range(13)
HERE = Path(__file__).resolve().parent
ARCH = HERE / "Erdos827RadiusOrder.rup.gz"


def key(*t):
    return tuple(sorted(t))


def shift(t, j):
    return tuple(sorted((i + j) % 13 for i in t))


def canon(t):
    return min(shift(t, j) for j in V)


# Each triple with sum zero mod 13 specifies one translation orbit.
O = [
    ((0, 1, 12), 0),
    ((0, 2, 11), 0),
    ((0, 3, 10), 0),
    ((0, 4, 9), 0),
    ((0, 5, 8), 0),
    ((0, 6, 7), 0),
    ((1, 2, 10), 4),
    ((1, 3, 9), 4),
    ((1, 4, 8), 7),
    ((1, 5, 7), 9),
    ((2, 3, 8), 6),
    ((2, 4, 7), 8),
    ((2, 5, 6), 7),
    ((3, 4, 6), 12),
    ((3, 11, 12), 9),
    ((4, 10, 12), 9),
    ((5, 9, 12), 6),
    ((5, 10, 11), 7),
    ((6, 8, 12), 4),
    ((6, 9, 11), 5),
    ((7, 8, 11), 6),
    ((7, 9, 10), 1),
]
TAB = {shift(t, j): (x + j) % 13 for t, x in O for j in V}


def pieces(w):
    """Only require equality paths made of comparisons using all five labels."""
    parts = []
    for i in V:
        rem = [set(t) for t in C(w, 3) if TAB[t] == i]
        while rem:
            part = [rem.pop()]
            for q in part:
                for u in rem.copy():
                    if q & u:
                        part.append(u)
                        rem.remove(u)
            parts.append(part)
    return {tuple(sorted(t)): i for i, part in enumerate(parts) for t in part}


class Pool:
    def __init__(self):
        self.data = {}

    def id(self, x):
        return self.data.setdefault(x, len(self.data) + 1)


def formula(tab, V):
    pool = Pool()
    g = pool.id
    clauses = []

    def add(*x):
        clauses.append(list(x))

    L = sorted(set(tab.values()) - {-1})

    def le(x, y):
        return g(("le", x, y))

    for i in L:
        add(le(i, i))
    for i, j in C(L, 2):
        add(le(i, j), le(j, i))
    for i, j, k in permutations(L, 3):
        add(-le(i, j), -le(j, k), le(i, k))

    def b(t, x):
        return g(("b", t, x))

    for t in C(V, 3):
        for i, j in C(t, 2):
            add(-b(t, i), -b(t, j))
    for i, j in C(V, 2):
        L1 = [tab[tuple(sorted([i, j, k]))] for k in V if k != i and k != j]
        for a, c, d in C([x for x in L1 if x != -1], 3):
            add(-le(a, c), -le(c, d), -le(d, a))
    for q in C(V, 4):
        f = {i: tuple(j for j in q if i != j) for i in q}
        p = {i: tab[f[i]] for i in q}
        if -1 in p.values():
            continue
        inside = {i: g(("in", q, i)) for i in q}
        add(*inside.values())
        for z in C(q, 3):
            add(*[-inside[i] for i in z])
        allsame = g(("all", q))
        for i, j in permutations(q, 2):
            a = inside[i]
            h = b(f[j], i)
            add(-le(p[i], p[j]), -a, h)
            add(-le(p[i], p[j]), a, -h)
            add(-allsame, le(p[i], p[j]))
        for i in q:
            add(*[-le(p[i], p[j]) for j in q if j != i], -inside[i], allsame)
            add(
                *[-le(p[j], p[i]) for j in q if j != i],
                *[b(f[i], j) for j in q if j != i],
                allsame,
            )
    return pool, clauses


def plus(tab, V):
    g, F = formula(tab, V)

    def h(t):
        return g.id(("h", t))

    def x(a, b, c):
        F.extend([[a, b, -c], [a, -b, c], [-a, b, c], [-a, -b, -c]])

    for q in C(V, 4):
        if any(tab[x] == -1 for x in C(q, 3)):
            continue
        d = g.id(("D", q))
        for j, i in enumerate(q):
            x(h(tuple(y for y in q if y != i)), d, (-1) ** j * g.id(("in", q, i)))
    return g, F


def models():
    for w in C(V, 7):
        if w == canon(w):
            yield "points", w, pieces(w), w
    for s in C(V, 8):
        if s == canon(s):
            yield "colors", s, {t: c if c in s else -1 for t, c in TAB.items()}, V

    # Previously studied abstract examples, including the asymmetric one.
    def initial():
        yield "extra", (0,), {t: str(rigidity.color(t)) for t in TAB}, V
        merge = {
            (0, 2, 8): (0, 1, 4),
            (0, 2, 7): (0, 1, 10),
            (0, 3, 8): (0, 1, 2),
            (0, 2, 5): (0, 1, 7),
            (0, 1, 8): (0, 2, 4),
            (0, 1, 9): (0, 3, 6),
        }
        p = {t: merge.get(canon(t), canon(t)) for t in C(V, 3)}
        yield "extra", (1,), {t: str(c) for t, c in p.items()}, V
        alt = p.copy()
        alt[0, 1, 3] = (0, 1, 4)
        yield "extra", (2,), {t: str(c) for t, c in alt.items()}, V
        rigidity.dispersed_control(p)
        yield "extra", (3,), {t: str(c) for t, c in p.items()}, V

    yield from initial()


def archive(folder, solve):
    stats = Counter()
    steps = Counter()
    bad = set()
    cnf = folder / "order.cnf"
    rup = folder / "order.rup"
    with gzip.open(ARCH, "wt" if solve else "rt", compresslevel=5) as out:
        for typ, w, tab, v in models():
            pool, f = plus(tab, v)
            if typ == "extra":
                f = [list(dict.fromkeys(row)) for row in f]
            tag = typ + " " + ",".join(map(str, w))
            if solve:
                from pysat.solvers import Solver

                with Solver(name="g4", bootstrap_with=f, with_proof=True) as s:
                    if s.solve():
                        lines = [" ".join(map(str, s.get_model()))]
                        kind = "model"
                    else:
                        lines = [l for l in s.get_proof() if not l.startswith("d")]
                        kind = "rup"
                print(tag, kind, len(lines), file=out)
                for l in lines:
                    print(l, file=out)
            else:
                name, kind, num = out.readline().rstrip().rsplit(" ", 2)
                assert name == tag
                lines = [out.readline().strip() for _ in range(int(num))]
            stats[typ, kind] += 1
            if kind == "model":
                assert len(lines) == 1 and typ == "points"
                lits = set(map(int, lines[0].split()))
                assert len(lits) == len(pool.data) and all(
                    (i in lits) != (-i in lits) for i in pool.data.values()
                )
                assert all(not lits.isdisjoint(row) for row in f)
                continue
            assert kind == "rup" and lines[-1] == "0"
            if typ == "points":
                bad.update(shift(w, j) for j in V)
            steps[typ] += len(lines)
            cnf.write_text(
                f"p cnf {len(pool.data)} {len(f)}\n"
                + "".join(" ".join(map(str, row)) + " 0\n" for row in f)
            )
            rup.write_text("\n".join(lines) + "\n")
            res = subprocess.run(
                [str(folder / "verify"), str(cnf), str(rup)],
                check=False,
                text=True,
                capture_output=True,
            )
            assert (
                res.returncode == 0
                and res.stdout.strip() == f"verified {len(lines)} RUP clauses"
            ), (tag, res.stdout, res.stderr)
        if not solve:
            assert not out.read()
    print(
        "independently verified",
        sorted(stats.items()),
        "RUP steps",
        sorted(steps.items()),
    )
    assert stats == Counter(
        {
            ("points", "rup"): 118,
            ("points", "model"): 14,
            ("colors", "rup"): 99,
            ("extra", "rup"): 4,
        }
    )
    assert len(bad) == 118 * 13
    assert all(not bad.isdisjoint(C(w, 7)) for w in C(V, 8))
    return bad


def signed_parts(q, o, h):
    a, b, c, d = q
    terms = []
    for i, j, k, l in ((a, b, c, d), (a, c, d, b), (a, d, b, c)):
        t, u = (o, i, j), (o, k, l)

        def sign(s):
            return (-1) ** sum(x > y for x, y in C(s, 2)) * h(key(*s))

        terms.append((sign(t) * sign(u), key(*t), key(*u), key(i, j), key(k, l)))
    m = [j for j in range(3) if terms[(j + 1) % 3][0] == terms[(j + 2) % 3][0]]
    assert len(m) == 1
    return terms, m[0]


def order_check(v, radii, area, P):
    directions = []
    for q in C(v, 4):
        r = {x: radii[tuple(j for j in q if j != x)] for x in q}
        if max(r.values()) > min(r.values()):
            for i, j in permutations(q, 2):
                if r[i] == min(r.values()) and r[j] == max(r.values()):
                    a, b = [x for x in q if x not in (i, j)]
                    assert old.area(P[i], P[j], P[a]) * old.area(P[i], P[j], P[b]) > 0
        for o in v:
            if o in q:
                continue
            ts, m = signed_parts(q, o, lambda t: 1 if area[t] > 0 else -1)
            s = [
                old.dist(*(P[i] for i in e))
                * old.dist(*(P[i] for i in f))
                / (radii[t] * radii[u])
                for _, t, u, e, f in ts
            ]
            a, b, c = s[m], s[(m + 1) % 3], s[(m + 2) % 3]
            assert a > b + c and (a - b - c) ** 2 == 4 * b * c
            directions.extend([(a / b, a / c), (a / c, a / b)])
    g = sorted(set(directions))
    assert all(a < c and b > d for (a, b), (c, d) in pairwise(g))


def logs(expected):
    import json

    data = json.loads((HERE / "Erdos827RadiusOrder.logs.json").read_text())
    assert {tuple(x[0]) for x in data} == expected
    extra = 0
    gap_failed = 0
    for v, bits, rs, xs in data:
        p = pieces(v)
        pool, cnf = plus(p, v)
        assert set(bits) == set("01") and len(pool.data) == len(bits)
        lits = {i if x == "1" else -i for i, x in enumerate(bits, 1)}
        assert all(not lits.isdisjoint(row) for row in cnf)
        R = list(map(F, rs))
        X = dict(zip(C(v, 2), map(F, xs), strict=True))
        for (kind, *a), k in pool.data.items():
            if kind == "le":
                assert (k in lits) == (R[a[0]] <= R[a[1]])
            if kind == "b" and k in lits:
                t, i = a
                assert all(
                    X[tuple(j for j in t if j != i)] > X[e] for e in C(t, 2) if i in e
                )
        dirs = []
        passes = True
        for q in C(v, 4):
            here = []
            for o in v:
                if o in q:
                    continue
                ts, m = signed_parts(
                    q,
                    o,
                    lambda t, pool=pool, lits=lits: (
                        1 if pool.data["h", t] in lits else -1
                    ),
                )
                z = [-R[p[t]] - R[p[u]] for _, t, u, e, f in ts]
                s = [x + X[e] + X[f] for x, (_, t, u, e, f) in zip(z, ts)]
                a, b, c = s[m], s[(m + 1) % 3], s[(m + 2) % 3]
                assert a > max(b, c)
                dirs.extend([(a - b, a - c), (a - c, a - b)])
                passes &= z[m] > min(z)
                for i, u in here:
                    if i == m:
                        d = [l - r for l, r in zip(z, u)]
                        passes &= min(d) < d[i] < max(d) or len(set(d)) == 1
                here.append((m, z))
        extra += passes
        g = sorted(set(dirs))
        gap_failed += any(a >= c or b <= d for (a, b), (c, d) in pairwise(g))
    print(
        "formal log controls: strict leaders, Ptolemy + same-leader interlacing, violating global gap order",
        len(data),
        extra,
        gap_failed,
    )
    assert extra == gap_failed == 14


def planar_check(v, radii, area, inside):
    """Test all induced subsets, recomputing minima even after deletions."""
    disks = {t: {x for x in v if x not in t and inside(key(*t, x), x)} for t in radii}
    counts = [0, 0, 0, 0]
    for n in range(4, len(v) + 1):
        for w in C(v, n):
            adj = {e: [key(*e, x) for x in w if x not in e] for e in C(w, 2)}
            faces = set(C(w, 3))
            empty = {t for t in faces if disks[t].isdisjoint(w)}
            delaunay = {e for t in empty for e in C(t, 2)}
            h = 2 * n - 2 - len(empty)
            assert 3 <= h <= n and len(delaunay) == 3 * n - 3 - h
            kept = set()
            other = False
            values = set()
            while faces:
                root = faces.pop()
                r = radii[root]
                pending = [root]
                part = {root}
                lower = False
                while pending:
                    for e in C(pending.pop(), 2):
                        for t in adj[e]:
                            if radii[t] < r:
                                lower = True
                            if radii[t] == r and t in faces:
                                part.add(t)
                                faces.remove(t)
                                pending.append(t)
                if lower:
                    continue
                kept.update(part)
                values.add(r)
                if part - empty:
                    assert len(part) == len(set().union(*part)) == 4
                    assert len(part - empty) == 1
                    counts[1] += 1
                else:
                    other = True
            edges = {e for t in kept for e in C(t, 2)}
            assert edges <= delaunay
            assert 3 * len(kept) <= 2 * len(edges) - 3 * other
            counts[0] += 1
            counts[2] += len(values) > 1
            counts[3] = max(counts[3], len(kept))
    return tuple(counts)


def concrete(points):
    """Directly evaluate every clause using the actual coordinates (not a solver)."""
    v = range(len(points))
    P = [tuple(map(F, q)) for q in points]
    area = {t: old.area(*(P[i] for i in t)) for t in C(v, 3)}
    assert all(area.values())
    radii = {t: 1 / (4 * old.p(*(P[i] for i in t))) for t in area}

    def dot(t, i):
        a, b = [P[j] for j in t if i != j]
        return sum((x - u) * (y - u) for x, y, u in zip(a, b, P[i]))

    def det(q):
        return sum(
            (-1) ** (j + 1)
            * area[tuple(x for x in q if x != i)]
            * sum(u * u for u in P[i])
            for j, i in enumerate(q)
        )

    determinants = {q: det(q) for q in C(v, 4)}
    assert all(determinants.values())

    def inside(q, i):
        a, b, c = (P[j] for j in q if i != j)
        x, y = P[i]

        def row(p):
            return p[0] - x, p[1] - y, old.dist(p, P[i])

        l, m, n = row(a)
        r, s, t = row(b)
        u, w, z = row(c)
        return (
            l * (s * z - t * w) - m * (r * z - t * u) + n * (r * w - s * u)
        ) * old.area(a, b, c) > 0

    def value(kind, i, j=None):
        if kind == "le":
            return i <= j
        if kind == "b":
            return dot(i, j) < 0
        if kind == "all":
            return len({radii[t] for t in C(i, 3)}) == 1
        if kind == "in":
            return inside(i, j)
        if kind == "h":
            return area[i] > 0
        if kind == "D":
            return determinants[i] < 0
        raise ValueError(kind)

    order_check(v, radii, area, P)
    pool, cls = plus(radii, v)
    assignment = {i if value(*k) else -i for k, i in pool.data.items()}
    assert all(not assignment.isdisjoint(row) for row in cls)
    return (
        len(cls),
        sum(dot(t, i) == 0 for t in area for i in t),
        sum(value("all", q) for q in C(v, 4)),
        planar_check(v, radii, area, inside),
    )


def controls():
    samples = [
        [(0, 0), (4, 0), (1, 2), (1, F(3, 2))],
        [(0, 0), (1, 0), (0, 1), (3, 4)],
        old.X[:8],
    ]
    for line in (HERE / "Erdos827DirectTrial.txt").read_text().splitlines():
        if line.startswith("exact witness "):
            pts = [
                tuple(map(int, z.split(",")))
                for z in line[len("exact witness ") :].split(" | ")
            ]
            samples.append([(F(x, w), F(y, w)) for x, y, w in pts])
    assert len(samples) == 7
    control = {t: rigidity.color(t) for t in C(V, 3)}
    assert max(len({control[t] for t in C(w, 3)}) for w in C(V, 5)) == 9
    assert Counter(Counter(control.values()).values())[1] == 6
    assert Counter(control.values())[control[0, 1, 12]] == 1
    results = list(map(concrete, samples))
    print(
        "exact controls (clauses, right angles, all equal four-sets)",
        [x[:3] for x in results],
    )
    print(
        "planar controls (subsets, K4, multiple minima levels, max kept)",
        [x[3] for x in results],
    )
    assert results[0][2] == 1 and results[1][1] > 0


def hits(bad):
    # Each 9-set must contain >=3 triangle errors. Each 10-set must contain >=5 etc.
    assert max(sum(t not in bad for t in C(w, 7)) for w in C(V, 9)) == 8
    assert 36 - 2 * 15 + 3 > 8
    lo = 3
    for n in range(10, 14):
        lo = (n * lo + n - 4) // (n - 3)
    assert lo == 13
    # Obstruction to the degree-3 equality case.
    mx = max(
        sum(key(*t, *q) not in bad for t in C(s, 3))
        for s in C(V, 6)
        if canon(s) == s
        for q in C(sorted(set(V) - set(s)), 4)
    )
    assert mx == 6
    print(
        "forbidden 7-sets",
        len(bad),
        "maximum exceptions per 9-set / fixed 4 with 6 candidates",
        8,
        mx,
    )


def cut_cost(edges):
    # The split cost is complement-symmetric. Fix the last bit and enumerate by Gray code.
    adj = [sum(1 << j for j in range(22) if (i, j) in edges) for i in range(22)]
    cut = [0] + [1000] * 21 + [0]
    h = 0
    for i in range(1, 1 << 21):
        e = i & -i
        j = e.bit_length() - 1
        m = i ^ (i >> 1)
        b = adj[j].bit_count() - 2 * (adj[j] & m).bit_count()
        h += b if m & e else -b
        k = m.bit_count()
        if h < cut[k]:
            cut[k] = cut[22 - k] = h

    @cache
    def dp(x, cap):
        if x == 0:
            return 0
        return min(cut[k] + dp(x - k, k) for k in range(1, min(cap, x) + 1))

    cost = [(cut[22 - s] + dp(s, 22 - s) + 1) // 2 for s in range(22)]
    z = {(0, 0): 0}
    for _ in V:
        y = {}
        for (changes, splits), v in z.items():
            for k in range(22):
                idx = (min(14, changes + k), min(6, splits + (k > 0)))
                y[idx] = min(y.get(idx, 9999), v + cost[k])
        z = y
    print("minimum cut by smaller side", cut[:12], "sum lower bound", z[14, 6])
    return z[14, 6]


def counts():
    assert (
        set(TAB) == set(C(V, 3))
        and len(O) == 22
        and all(sum(t) % 13 == 0 for t, x in O)
    )
    assert all(len({TAB[t] for t in C(q, 3)}) == 4 for q in C(V, 4))
    assert all(TAB[shift(t, 1)] == (c + 1) % 13 for t, c in TAB.items())
    pairs = Counter(
        key(*set(t + u))
        for t, u in C(TAB, 2)
        if TAB[t] == TAB[u] and len(set(t + u)) == 5
    )
    assert set(pairs) == set(C(V, 5))
    assert Counter(pairs.values()) == Counter({1: 884, 2: 364, 3: 26, 5: 13})
    print(
        "abstract full-support comparisons",
        sum(pairs.values()),
        "window multiplicities",
        sorted(Counter(pairs.values()).items()),
    )
    a = [t for t in TAB if TAB[t] == 0]
    assert len(a) == 22
    for single, target in [(True, 40), (False, 114)]:
        edges = {
            (i, j)
            for i, j in permutations(range(22), 2)
            if 0 < pairs[key(*set(a[i] + a[j]))] <= (1 if single else 5)
        }
        assert len(edges) // 2 == (68 if single else 135)
        assert cut_cost(edges) == target


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("folder", type=Path)
    parser.add_argument("--solve", action="store_true")
    args = parser.parse_args()
    controls()
    counts()
    bad = archive(args.folder, args.solve)
    hits(bad)
    logs({w for w in C(V, 7) if w == canon(w) and w not in bad})
