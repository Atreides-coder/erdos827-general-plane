"""Shared comparison signs and a certified exclusion of the 14 remaining orders.
Only recreating the archive with --solve requires python-sat.
"""

import argparse
import gzip
import json
import subprocess
from itertools import product
from pathlib import Path

from Erdos827RadiusOrder import HERE, TAB, C, F, V, canon, key, old, pieces, plus, shift

if not __debug__:
    raise RuntimeError("Enable assertions")
ARCH = HERE / "Erdos827SignedOrder.rup.gz"


def tests():
    for v, *_ in json.loads((HERE / "Erdos827RadiusOrder.logs.json").read_text()):
        yield tuple(v)


def signed(pool, f, tab, v, opt="s"):
    g = pool.id

    # D is true for a negative determinant. S is true for a negative cross product.
    def orient(kind, *args):
        sign = (-1) ** sum(x > y for x, y in C(args, 2))
        return sign * g((kind, key(*args)))

    def xor(a, b, c):
        f.extend([[a, b, -c], [a, -b, c], [-a, b, c], [-a, -b, -c]])

    def prod(a, b, tag):
        out = g(tag)
        xor(a, b, -out)
        return out

    def gp(a, b, c):
        f.extend([[a, b, c], [-a, -b, -c]])

    for x, y in C(v, 2):
        others = [i for i in v if i not in (x, y)]

        def D(a, b, x=x, y=y):
            return orient("D", x, y, a, b)

        def S(a, b, x=x, y=y):
            return g(("S", (x, y, a, b)))

        # Reversing the ordered pair here exchanges the observers, not their base.
        def le(a, b, x=x, y=y):
            return g(
                ("le", tab[key(x, a, b)], tab[key(y, a, b)])
                if a < b
                else ("le", tab[key(y, a, b)], tab[key(x, a, b)])
            )

        if "s" in opt:
            for a, b in C(others, 2):
                xor(S(a, b), D(a, b), -g(("sign", (x, y, a, b))))
                w = g(("sign", (x, y, a, b)))
                f.extend([[le(a, b), -w], [le(b, a), w]])
        for a, b, c, d in C(others, 4):
            pairs = [((a, b), (c, d)), ((a, c), (b, d)), ((a, d), (b, c))]
            if "d" in opt:
                m = [prod(D(*e), D(*z), ("dp", (x, y, e, z))) for e, z in pairs]
                gp(m[0], -m[1], m[2])
            if "s" in opt:
                m = []
                for e, z in pairs:
                    t = prod(S(*e), S(*z), ("sp", (x, y, e, z)))
                    nz = g(("nz", (x, y, e, z)))
                    for j in (e, z):
                        f.append([-nz, -le(*j), -le(*j[::-1])])
                    for k, l in product((e, e[::-1]), (z, z[::-1])):
                        f.append([nz, le(*k), le(*l)])
                    m.append((t, nz))
                # In the three signed terms, a nonzero one needs an opposite sign.
                m[1] = (-m[1][0], m[1][1])
                for i, (t, nz) in enumerate(m):
                    for sgn in (1, -1):
                        for h, j in product((0, 1), repeat=2):
                            f.append(
                                [
                                    -nz,
                                    -sgn * t,
                                    *[
                                        (other if k else -sgn * p)
                                        for (p, other), k in zip(
                                            m[i + 1 :] + m[:i], (h, j)
                                        )
                                    ],
                                ]
                            )
    if "h" in opt:
        for x in v:
            for a, b, c, d in C([i for i in v if i != x], 4):
                m = [
                    prod(orient("h", x, *e), orient("h", x, *z), ("hp", (x, e, z)))
                    for e, z in [((a, b), (c, d)), ((a, c), (b, d)), ((a, d), (b, c))]
                ]
                gp(m[0], -m[1], m[2])
    return pool, f


def archive(folder, solve):
    cases = list(tests())
    assert len(cases) == len(set(cases)) == 14 and all(q == canon(q) for q in cases)
    old_cases = []
    with gzip.open(HERE / "Erdos827RadiusOrder.rup.gz", "rt") as z:
        for line in z:
            typ, w, kind, size = line.split()
            if typ == "points":
                old_cases.append((tuple(map(int, w.split(","))), kind))
            for _ in range(int(size)):
                next(z)
    assert sorted(old_cases) == [
        (q, "model" if q in cases else "rup") for q in C(V, 7) if q == canon(q)
    ]
    assert {shift(q, i) for q, _ in old_cases for i in V} == set(C(V, 7))
    total = 0
    with gzip.open(ARCH, "wt" if solve else "rt", compresslevel=6) as z:
        for q in cases:
            tab = pieces(q)
            pool, f = signed(*plus(tab, q), tab, q)
            f = [list(dict.fromkeys(row)) for row in f]
            tag = ",".join(map(str, q))
            if solve:
                from pysat.solvers import Solver

                with Solver(name="g4", bootstrap_with=f, with_proof=True) as s:
                    assert not s.solve()
                    lines = [a for a in s.get_proof() if not a.startswith("d")]
                print(tag, len(lines), file=z)
                for a in lines:
                    print(a, file=z)
            else:
                name, n = z.readline().split()
                assert tag == name
                lines = [z.readline().strip() for _ in range(int(n))]
            assert lines[-1] == "0"
            cnf = folder / "trial.cnf"
            rup = folder / "trial.rup"
            cnf.write_text(
                f"p cnf {len(pool.data)} {len(f)}\n"
                + "".join(" ".join(map(str, row)) + " 0\n" for row in f)
            )
            rup.write_text("\n".join(lines) + "\n")
            check = subprocess.run(
                [str(folder / "verify"), str(cnf), str(rup)],
                capture_output=True,
                text=True,
                check=True,
            )
            assert check.stdout.strip() == f"verified {len(lines)} RUP clauses"
            total += len(lines)
            print("signed", tag, "checked", len(lines))
        if not solve:
            assert not z.read()
    print("RUP steps", total, "forbidden labelled seven-sets", (118 + 14) * 13)


def check_sample(points, clause=True):
    P = [tuple(map(F, p)) for p in points]
    v = range(len(P))
    X = {e: old.dist(P[e[0]], P[e[1]]) for e in C(v, 2)}
    A = {t: old.area(*(P[i] for i in t)) for t in C(v, 3)}
    assert all(A.values())
    p = {t: old.p(*(P[i] for i in t)) for t in A}
    D = {
        q: sum(
            (-1) ** (j + 1)
            * A[tuple(k for k in q if k != a)]
            * sum(h * h for h in P[a])
            for j, a in enumerate(q)
        )
        for q in C(v, 4)
    }
    assert all(D.values())

    def vec(a, x, y, conj):
        u, w = [s - t for s, t in zip(P[a], P[x])]
        z, h = [s - t for s, t in zip(P[a], P[y])]
        return u * z - conj * w * h, w * z + conj * u * h

    def cross(z, t):
        return z[0] * t[1] - z[1] * t[0]

    S = {}
    n = eq = rows = uniform = 0
    for x, y in C(v, 2):
        others = [a for a in v if a not in (x, y)]
        d = {}
        delta = {}
        s = {}
        for a, b in C(others, 2):
            e = (a, b)
            q = (x, y, a, b)
            d[e] = cross(vec(a, x, y, -1), vec(b, x, y, -1))
            assert d[e] == (-1) ** sum(i > j for i, j in C(q, 2)) * D[key(*q)]
            S[q] = s[e] = cross(vec(a, x, y, 1), vec(b, x, y, 1))
            delta[e] = p[key(x, a, b)] - p[key(y, a, b)]
            assert (
                delta[e]
                * X[e]
                * X[key(x, a)]
                * X[key(x, b)]
                * X[key(y, a)]
                * X[key(y, b)]
                == d[e] * s[e]
            )
            n += 1
            eq += s[e] == 0
        for a, b, c, r in C(others, 4):
            pairs = [((a, b), (c, r)), ((a, c), (b, r)), ((a, r), (b, c))]
            for z in d, s:
                u, w, l = [z[i] * z[j] for i, j in pairs]
                assert u - w + l == 0
            h = [delta[i] * delta[j] for i, j in pairs]
            L = [l * X[i] * X[j] for l, (i, j) in zip(h, pairs)]
            disc = 2 * sum(z * z for z in L) - sum(L) ** 2
            assert disc >= 0
            if min(h) > 0 or max(h) < 0:
                uniform += 1
                k = max(range(3), key=lambda i: abs(L[i]))
                m, j, l = [abs(L[(k + t) % 3]) for t in range(3)]
                assert m > j + l and (m - j - l) ** 2 >= 4 * j * l
                assert abs(h[k]) > min(map(abs, h))
            rows += 1
    if not clause:
        return n, eq, rows, uniform, 0
    rs = {t: 1 / (4 * z) for t, z in p.items()}
    pool, f = signed(*plus(rs, v), rs, v, "sdh")

    def val(kind, i, j=None):
        if kind == "le":
            return i <= j
        if kind == "b":
            b, c = (k for k in i if k != j)
            return X[key(b, c)] > X[key(b, j)] + X[key(c, j)]
        if kind == "h":
            return A[i] > 0
        if kind == "D":
            return D[i] < 0
        if kind == "all":
            return len({p[t] for t in C(i, 3)}) == 1
        if kind == "in":
            a, b, c = [P[k] for k in i if k != j]
            return (
                sum(
                    old.dist(t, P[j]) * old.area(P[j], u, w)
                    for t, u, w in ((a, b, c), (b, c, a), (c, a, b))
                )
                * old.area(a, b, c)
                > 0
            )
        if kind == "S":
            return S[i] < 0
        if kind == "sign":
            k = (-1) ** sum(a > b for a, b in C(i, 2))
            return (S[i] < 0) == (k * D[key(*i)] < 0)
        if kind == "nz":
            x, y, e, z = i
            return S[x, y, *e] != 0 and S[x, y, *z] != 0
        if kind in ("sp", "dp"):
            x, y, e, z = i
            if kind == "sp":
                return (S[x, y, *e] < 0) == (S[x, y, *z] < 0)

            def sign(e):
                w = (x, y, *e)
                return (-1) ** sum(a > b for a, b in C(w, 2)) * D[key(*w)] < 0

            return sign(e) == sign(z)
        if kind == "hp":
            x, e, z = i
            return (
                old.area(P[x], P[e[0]], P[e[1]]) * old.area(P[x], P[z[0]], P[z[1]]) > 0
            )
        raise AssertionError(kind)

    vals = {j if val(*k) else -j for k, j in pool.data.items()}
    assert all(not vals.isdisjoint(r) for r in f)
    return n, eq, rows, uniform, len(f)


def controls():
    samples = [[(0, 0), (4, 0), (1, 2), (1, F(3, 2)), (3, 4), (2, -3)], old.X[:7]]
    for line in (HERE / "Erdos827DirectTrial.txt").read_text().splitlines():
        if line.startswith("exact witness "):
            samples.append(
                [
                    (F(x, w), F(y, w))
                    for x, y, w in (
                        map(int, z.split(","))
                        for z in line[len("exact witness ") :].split(" | ")
                    )
                ]
            )
    assert len(samples) == 6
    out = [check_sample(q) for q in samples] + [check_sample(old.X, False)]
    print("exact comparisons, ties, rows, same-sign rows, clauses", out)
    assert out[-1][2] == 25740


def choices(v):
    return [[(a, b) for a, b in C(C(w, 3), 2) if TAB[a] == TAB[b]] for w in C(v, 5)]


def pick(v):
    ch = choices(v)
    blocks = {t: i for i, t in enumerate(C(v, 3))}
    for opts in ch:
        if len(opts) == 1:
            ((a, b),) = opts
            i, j = blocks[a], blocks[b]
            blocks = {t: k if k != i else j for t, k in blocks.items()}
    p, f = signed(*plus(blocks, v), blocks, v, "sdh")
    g = p.id
    for opts in ch:
        row = []
        for a, b in opts:
            if blocks[a] == blocks[b]:
                break
            q = g(("sel", a, b))
            row.append(q)
            for m, n in [(a, b), (b, a)]:
                f.append([-q, g(("le", blocks[m], blocks[n]))])
        else:
            f.append(row)
    return p, f


def alternatives(folder, solve):
    paths = HERE / "Erdos827SignedChoice.rup.gz"
    count = steps = 0
    passed = set()
    with gzip.open(paths, "wt" if solve else "rt", compresslevel=6) as z:
        for v in C(V, 7):
            if v != canon(v):
                continue
            pool, f = pick(v)
            f = [list(dict.fromkeys(row)) for row in f]
            tag = ",".join(map(str, v))
            if solve:
                from pysat.solvers import Solver

                with Solver(name="g4", bootstrap_with=f, with_proof=True) as s:
                    if s.solve():
                        kind = "model"
                        vals = set(s.get_model())
                        lines = [
                            "".join(
                                "1" if i in vals else "0"
                                for i in range(1, len(pool.data) + 1)
                            )
                        ]
                    else:
                        kind = "rup"
                        lines = [a for a in s.get_proof() if not a.startswith("d")]
                print(tag, kind, len(lines), file=z)
                for a in lines:
                    print(a, file=z)
            else:
                name, kind, n = z.readline().split()
                assert name == tag
                lines = [z.readline().strip() for _ in range(int(n))]
            if kind == "model":
                assert (
                    len(lines) == 1
                    and set(lines[0]) == set("01")
                    and len(lines[0]) == len(pool.data)
                )
                vals = {i if b == "1" else -i for i, b in enumerate(lines[0], 1)}
                assert all(not vals.isdisjoint(r) for r in f)
                passed.add(v)
                continue
            assert kind == "rup" and lines[-1] == "0"
            cnf = folder / "trial.cnf"
            rup = folder / "trial.rup"
            cnf.write_text(
                f"p cnf {len(pool.data)} {len(f)}\n"
                + "".join(" ".join(map(str, row)) + " 0\n" for row in f)
            )
            rup.write_text("\n".join(lines) + "\n")
            check = subprocess.run(
                [str(folder / "verify"), str(cnf), str(rup)],
                capture_output=True,
                text=True,
                check=True,
            )
            assert check.stdout.strip() == f"verified {len(lines)} RUP clauses"
            steps += len(lines)
            count += 1
            print("choice", tag, "checked", len(lines))
        if not solve:
            assert not z.read()
    print(
        "choice RUP cases, steps, Boolean survivors, survivors among previous 14",
        count,
        steps,
        len(passed),
        len(passed.intersection(tests())),
    )
    assert count + len(passed) == 132


def bounds():
    from functools import cache

    assert all(len(set(a + b)) != 4 for a, b in C(TAB, 2) if TAB[a] == TAB[b])
    assert max(sum(TAB[t] == 0 for t in C(w, 3)) for w in C(V, 9)) == 8
    # Each of the first 3 incidence bounds follows by deletion from the last one.
    assert [((n * d + n - 4) // (n - 3)) for n, d in ((11, 6), (12, 9), (13, 12))] == [
        9,
        12,
        16,
    ]
    # Two tables recalculated from the graphs in Erdos827RadiusOrder.py.
    for first in (
        [0, 4, 8, 11, 14, 14, 16, 18, 20, 20, 20, 22],
        [0, 12, 22, 30, 36, 41, 46, 48, 50, 54, 55, 56],
    ):
        c = list(first) + first[-2::-1]

        @cache
        def dp(x, m, c=tuple(c)):
            return min(
                (c[k] + dp(x - k, k, c) for k in range(1, min(x, m) + 1)), default=0
            )

        cost = [(c[22 - s] + dp(s, 22 - s) + 1) // 2 for s in range(22)]
        out = []
        for target, limit in ((16, 9), (17, 21)):
            z = {(0, 0): 0}
            for _ in V:
                y = {}
                for (a, b), val in z.items():
                    for k in range(limit + 1):
                        if target == 16 and a + k > 16:
                            continue
                        idx = (min(target, a + k), min(6, b + (k > 0)))
                        y[idx] = min(y.get(idx, 9999), val + cost[k])
                z = y
            out.append(z[target, 6])
        print("cut bound for 16 and >=17 triangle deviations", out, "minimum", min(out))


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("folder", type=Path)
    parser.add_argument("--solve", action="store_true")
    arg = parser.parse_args()
    controls()
    archive(arg.folder, arg.solve)
    alternatives(arg.folder, arg.solve)
    bounds()
