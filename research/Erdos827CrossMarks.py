"""Upper bound for the number of mixed windows covered by marks on three
points from either pentad and one external point. See the proof in the notes.
Run Erdos827RigidLink.py first, including the stated prerequisites.
"""

from collections import Counter, defaultdict
import collections
import subprocess
from tempfile import TemporaryDirectory
from pathlib import Path
from functools import lru_cache
from itertools import combinations, combinations_with_replacement
import flint
from Erdos827Fifth import (
    triples,
    V,
    F,
    conics,
    chart,
    tangent,
    val,
    normalized,
    trim,
    possible,
)
import Erdos827RigidLink as a

# Two split roots for each table. This is only a lookup list; check all roots.
SAMPLES = """
2 0 0 1 1 8284 5366 4494 6697 6367 4826
3 0 0 1 1 423 2847 7847 1078 2327 2065
4 0 0 1 1 3209 1584 1757 8107 2504 9420
5 0 0 1 1 7586 3906 1891 9373 1342 6088
6 0 0 1 1 7560 2223 3984 6142 8961 3559
7 0 0 1 1 3533 915 726 4949 2367 7642
9 0 0 1 1 5402 5891 1906 2624 653 8690
10 0 0 1 1 3857 9204 3603 862 2182 8412
2 0 0 1 1 4871 8466 5231 5288 1653 8868
3 0 0 1 1 4639 1758 1921 1676 7952 1567
4 0 0 1 1 3669 5252 8441 3746 2244 2048
5 0 0 1 1 2038 3770 1290 7583 1822 5766
6 0 0 1 1 5436 2810 3416 5424 5603 1941
7 0 0 1 1 7147 9422 95 5274 915 9094
9 0 0 1 1 8994 8024 3921 9876 9057 9762
10 0 0 1 1 1437 7445 3266 7055 3825 3681
""".strip().splitlines()


def plane_forms():
    for nm, s in a.forms.items():
        if nm == "8024":
            continue
        for k in a.permutations(range(3)):
            g = a.link.ring.from_dict(
                {(i, j): x for i, j, x in a.link.transform(a.parse(s), k)}
            )
            yield nm + "".join(map(str, k)), a.point_curve(g)


def generate(n, pts, file):
    tab = a.D[n][0]
    C = [r for t in triples for r in conics(pts, t)]
    tab0 = {(i, 5): e for i, e in enumerate(tab)}

    def ok(u, j, v, k):
        d = tab0.copy()
        for b, h in [(u, j), (v, k)]:
            l = b[h // 2]
            d[tuple(sorted(V - set(b)))] = (
                tuple(sorted(set(b) - {l})) if h % 2 else (l, 5)
            )
        return possible(d, 6)

    count = collections.Counter()

    def small(x):
        h = x.to_list()
        assert not any(h[1:])
        return int(h[0])

    def uni(x):
        return flint.nmod_poly([small(z) for z in x.coeffs()], 10009)

    seen = set()

    def send(x, y, h):
        key = (x, y, h)
        if key in seen:
            return
        seen.add(key)
        print(n, l1, l2, len(h), *h, *x, *y, file=file)

    for l1, l2 in combinations(range(60), 2):
        u, j = triples[l1 // 6], l1 % 6
        v, k = triples[l2 // 6], l2 % 6
        if u == v or not ok(u, j, v, k):
            continue
        r, s = C[l1], C[l2]
        bad = False
        seen.clear()
        if normalized(r) == normalized(s):
            bad = True
        if k % 2 == j % 2 == 0 and r[2] == s[2]:
            bad = True
        for i, (x, y) in enumerate(pts + [(F(1), F(0)), (F(0), F(1))]):
            w = F(int(i < 5))
            if val(r, x, y, w) != 0 or val(s, x, y, w) != 0:
                continue
            rr = normalized(tangent(r, x, y, w))
            ss = normalized(tangent(s, x, y, w))
            if rr is None or ss is None:
                bad = True
            if rr == ss:
                if i >= 5 or rr is None:
                    bad = True
                else:
                    print(n, l1, l2, -1, i, small(rr[1]), small(-rr[0]), file=file)
            if i >= 5:
                continue
            for b, l in [(u, j), (v, k)]:
                if i in b:
                    if b[l // 2] == i and l % 2:
                        assert n == 7 and set(b) == {0, 1, 4} and i == 0
                else:
                    e = tab[next(iter(V - set(b) - {i}))]
                    if set(e) != (set(b) - {b[l // 2]} if l % 2 else {b[l // 2], i}):
                        bad = True
        hy = []
        if j % 2 == k % 2 == 0 and set(u) - {u[j // 2]} == set(v) - {v[k // 2]}:
            for c, d in a.permutations(set(u) - {u[j // 2]}):
                x, y = pts[c][0], pts[d][1]
                if normalized(tangent(r, x, y, F(1))) != normalized(
                    tangent(s, x, y, F(1))
                ):
                    hy.append((x, y))
        if not bad:
            i = next(i for i in u if u[j // 2] != i)
            seen.clear()
            for X, Y, W in chart(r, *pts[i]):
                assert val(r, X, Y, W).is_zero()
                if W.is_zero():
                    continue
                if max(X.degree(), Y.degree(), W.degree()) == 0:
                    if any(X == W * x and Y == W * y for x, y in pts + hy):
                        continue
                    if val(s, X, Y, W).is_zero():
                        send((small(X[0] / W[0]),), (small(Y[0] / W[0]),), (0,))
                    continue
                H = val(s, X, Y, W)
                if H.is_zero():
                    bad = True
                    break
                H = trim(H, W)
                for x, y in pts + hy:
                    if H.degree() <= 0:
                        break
                    H = trim(H, (X - W * x).gcd(Y - W * y))
                if H.degree() <= 0:
                    continue
                f = uni(H.monic())
                xx, yy, ww = map(uni, (X, Y, W))
                factors = f.factor()[1]
                total = flint.nmod_poly([1], 10009)
                for g, m in factors:
                    total *= g**m
                assert total == f
                for g, m in factors:
                    deg = g.degree()
                    h, wi, _ = ww.xgcd(g)
                    assert h == 1
                    x, y = xx * wi % g, yy * wi % g
                    send(
                        tuple(int(x[k]) for k in range(deg)),
                        tuple(int(y[k]) for k in range(deg)),
                        tuple(int(g[k]) for k in range(deg)),
                    )
        if bad:
            count["bad"] += 1
            print(n, l1, l2, 0, file=file)
        else:
            count["checked"] += 1
    print(n, count, flush=True)


def produce(ps, file):
    print(408, file=file)
    for nm, g in plane_forms():
        L = []
        t, u = a.link.t, a.link.u

        def jet(g):
            d = min(i + j for i, j in g.to_dict())
            return a.link.ring.from_dict(
                {(i, j): c for (i, j), c in g.to_dict().items() if i + j == d}
            )

        for h in (g, jet(g), jet(g.compose(t + 1, u + 1))):
            L.extend(
                [
                    len(h),
                    *[
                        x
                        for (i, j), z in h.to_dict().items()
                        for x in (i, j, int(z) % 10009)
                    ],
                ]
            )
        print(nm, *L, file=file)
    for n, pts in ps.items():
        print(n, *[int(x.to_list()[0]) for pt in pts for x in pt], file=file)
    grads(ps, file)
    for n, pts in ps.items():
        generate(n, pts, file)


def grads(ps, out):
    forms = dict(plane_forms())
    for n, pts in ps.items():
        for h, i, z in a.permutations(range(5), 3):
            if h > i:
                continue
            nm = key(n, h, i, z)
            g = forms[nm]
            p, q = pts[z]
            x, y = [
                int(((pts[z][j] - pts[h][j]) / (pts[i][j] - pts[h][j])).to_list()[0])
                for j in range(2)
            ]
            assert g(x, y) % 10009 == 0
            print(
                n,
                h,
                i,
                z,
                nm,
                int(g.derivative(0)(x, y)) % 10009,
                int(g.derivative(1)(x, y)) % 10009,
                file=out,
            )


def read(lines):
    G = defaultdict(set)
    skip = defaultdict(set)
    for l in lines:
        n, x, y, r, *k = l.split()
        if r == "skip":
            skip[n].add((int(x), int(y)))
        else:
            G[n, r, k[0]].add((int(x), int(y)))
    return G, skip


def key(n, h, i, j):
    table = a.D[n][0]

    def tr(p):
        return tuple(
            a.pair(p[a0], p[b0]) for a0, b0 in (table[p.index(i)] for i in range(5))
        )

    for p in a.permutations(range(5)):
        if tr(p) == table:
            ids = [p[m] for m in [h, i, j]]
            if tuple(sorted(ids)) in list(a.link.reps(table)):
                return (
                    str(n)
                    + "".join(map(str, sorted(ids)))
                    + "".join(str(ids.index(k)) for k in sorted(ids))
                ).replace("2012210", "2012201")
    assert False


key = lru_cache(None)(key)


def mark(t, n):
    out = []
    for i, (j, k) in enumerate(a.D[n][0]):
        es = [tuple(sorted([t[j], t[k], t[b]])) for b in V - {i, j, k}]
        out.append(set(es))
    return out


def edges(U, a0):
    ts = []
    for i in range(60):
        v = triples[i // 6]
        l = v[(i % 6) // 2]
        b = tuple(sorted(set(v) - {l})) if i % 2 else (l, 5)
        t = list(U) + [a0]
        ts.append(
            {
                tuple(sorted([t[z] for z in b] + [t[y]]))
                for y in set(v) | {5}
                if y not in b
            }
        )
    return ts


def ok(t):
    return all(sum(bool(e & r) for r in t) <= 2 for e in t)


@lru_cache(None)
def masks(common):
    sets = [
        set(v)
        for v in combinations(range(8), 5)
        if len(set(v) & set(V)) <= 3 and len(set(v) & (set(common) | {5, 6, 7})) <= 3
    ]
    assert len(sets) == 24
    return sets


def options(n, m, A, B):
    h, i = sorted(set(A) & set(B))
    if A.index(h) > A.index(i):
        h, i = i, h
    tab = mark(A, n) + mark(B, m)
    out = []
    for z in set(B) - set(A):
        k = (
            str(n),
            str(A.index(h)) + str(A.index(i)),
            key(m, B.index(h), B.index(i), B.index(z)),
        )
        E = (G.get(k, set()) | S[str(n)]) & (H.get(k, set()) | U[str(n)])
        mat = edges(A, z)
        g = defaultdict(set)
        for x, y in E:
            if all(
                not {A.index(h), A.index(i)} <= set(triples[j // 6]) for j in [x, y]
            ):
                g[x].add(y)
        covers = [
            sum(
                1 << j
                for j, W in enumerate(masks(tuple(sorted(set(A) & set(B)))))
                if {A[i] for i in v} | {z} <= W
            )
            for v in triples
        ]
        assert sum(bool(x) for x in covers) == 7

        def rec(st, t, mask):
            for x in st:
                if ok(t + [mat[x]]):
                    yield from rec(st & g[x], t + [mat[x]], mask | covers[x // 6])
            yield mask

        can = set(covers) | set(rec(set(i for e in E for i in e), tab, 0))
        out.append(
            tuple(sorted(x for x in can if not any(x != y and x & y == x for y in can)))
        )
    return out


@lru_cache(None)
def unions(a, b, c):
    return tuple(sorted(set(i | j | k for i in a for j in b for k in c)))


@lru_cache(None)
def best(X, Y):
    all_bits = (1 << 24) - 1
    small = frozenset(
        all_bits ^ (x | y)
        for x in unions(*X)
        for y in unions(*Y)
        if (x | y).bit_count() >= 20
    )
    return max((x | y).bit_count() for x in unions(*X) for y in unions(*Y)), small


def cover():
    dic = Counter()
    overlaps = Counter()
    for n, m in combinations_with_replacement(a.ORDERS, 2):
        for h, i in combinations(range(5), 2):
            for r, s in a.permutations(range(5), 2):
                A = tuple(range(5))
                oth = iter([5, 6, 7])
                B = tuple(h if j == r else i if j == s else next(oth) for j in range(5))
                assert ok(mark(A, n) + mark(B, m))
                X = options(n, m, A, B)
                Y = options(m, n, B, A)
                bound, small = best(tuple(X), tuple(Y))
                dic[bound] += 1
                sets = masks((h, i))
                shared = max(
                    (
                        len(
                            set.intersection(
                                *(W for j, W in enumerate(sets) if (v >> j) & 1)
                            )
                        )
                        for v in small
                    ),
                    default=0,
                )
                overlaps[24 - bound, shared] += 1
                assert bound <= 21 and shared <= 3
    print("Bounds on 24 windows", dic, flush=True)
    print("Minimum residual, max intersection if at most four residuals", overlaps)
    assert dic == {18: 269, 19: 2612, 20: 4017, 21: 302}


def select():
    pts = [{}, {}]
    for s, line in enumerate(SAMPLES):
        n, *arr = map(int, line.split())
        pts[s // 8][n] = [(F(arr[i]), F(arr[i + 1])) for i in range(0, 10, 2)]
    for n in a.ORDERS:
        g, d = a.el.base(n, *a.D[n][1:])
        roots = a.sections(n, g, d)
        for side in pts:
            assert tuple(side[n]) in roots
        assert pts[0][n] != pts[1][n]
    return pts


def main():
    global G, H, S, U
    if not __debug__:
        raise RuntimeError("keep assertions on")
    forms = dict(plane_forms())
    assert forms["2012210"] == forms["2012201"]
    pts = select()
    with TemporaryDirectory() as temp:
        binary = Path(temp) / "evaluate"
        subprocess.run(
            [
                "c++",
                "-std=c++17",
                "-O3",
                str(Path(__file__).with_suffix(".cpp")),
                "-o",
                str(binary),
            ],
            check=True,
        )
        results = []
        for i, ps in enumerate(pts):
            with (Path(temp) / "input").open("w+") as fp:
                produce(ps, fp)
                fp.seek(0)
                lines = subprocess.check_output(
                    [str(binary)], stdin=fp, text=True
                ).splitlines()
            assert lines[-1] == "DONE " + str([113710, 113990][i])
            print("point/anchor tests", lines[-1], flush=True)
            results.append(read(lines[:-1]))
    (G, S), (H, U) = results
    cover()


if __name__ == "__main__":
    main()
