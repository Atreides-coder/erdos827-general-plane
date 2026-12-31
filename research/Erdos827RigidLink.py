"""Mixed windows with one full pentad and two fixed external points.
Prerequisites: the curve and triangle checks in Erdos827Slices, Erdos827Mixed
and Erdos827TriangleLink. Run with assertions, Singular and python-flint.
"""

import re
from pathlib import Path
from itertools import product, combinations, permutations
from collections import defaultdict
from math import gcd, lcm
from functools import lru_cache
import flint
from flint import fmpq_poly as L, fmpz_mat
import Erdos827Slices as el
import Erdos827TriangleLink as link
from Erdos827PairDegree import point_curve, bound
from Erdos827Slices import data, pair
from Erdos827TriangleLink import parse

# h, opposite anchor, first moving point, second moving point
ORDERS = {
    2: "1024 2013 3012 4012 1234 1324 4123 3214 2413 3412".split(),
    3: "1023 0213 0312 0412 1204 1324 1403 2301 2401 3412".split(),
    4: "0123 0213 0312 0412 1203 1302 1403 2301 2401 3401".split(),
    5: "0123 0213 0312 0412 1203 1302 1402 2301 2401 3401".split(),
    6: "1024 0213 0312 0413 1203 1302 1403 2304 2401 3401".split(),
    7: "0123 2034 3024 4023 2134 3124 4123 2314 2403 3402".split(),
    9: "0123 2013 0312 0413 1203 1302 1402 2304 2401 3401".split(),
    10: "0123 0213 0312 0412 1203 1302 1402 2301 2401 3401".split(),
}
CUTS = {
    2: "2483,5641,4523,6992,8863 69,5398,7342,1542,7449 6816,3974,6284,1234,3026 672,3640,2022,2792,8283".split(),
    3: "4754,6070,6060,8780,8376 6130,7578,8022,7562,4709 1530,3402,9267,6906,6142 5924,6913,3439,4663,4721".split(),
    4: "2964,3635,3364,3990,2880 1261,9185,8523,2877,6497 197,3808,1069,5772,1570 7004,7743,8776,7195,8676".split(),
    5: "1787,7187,189,6936,7098 9139,2498,8820,8582,659 6215,8196,6991,3329,8079 9169,2147,7457,1492,8080".split(),
    6: "4266,9969,9595,2469,9717 3980,9535,7063,3978,6464 2800,3010,7756,9382,4773 193,2069,8107,8447,3764".split(),
    7: "1421,616,5587,5045,5230 2333,4190,7678,9370,8404 1576,8713,5503,7315,3529 5068,592,3476,7056,6568".split(),
    9: "3081,685,7644,2965,277 5010,9522,8947,5602,2481 647,1103,6733,8991,8128 9254,4226,4093,3469,3067".split(),
    10: "2126,3889,2519,5499,9745 6800,2787,4954,4921,3842 8032,8099,9807,3261,5298".split(),
}
R = flint.fmpz_mpoly_ctx.get(tuple("abcdijkl"))
S = flint.fmpz_mpoly_ctx.get(tuple("abcd"))
a, b, c, d, i, j, k, l = R.gens()
X = [(R.constant(0), R.constant(0)), (a, b), (c, d), (i, j), (k, l)]


def z(r, s):
    x, y = X[r]
    u, v = X[s]
    return x - u, y - v


def radius(T):
    r, s, t = T
    a, b = z(r, s)
    c, d = z(r, t)
    e, f = z(s, t)
    return a * b * c * d * e * f, (a * d - b * c) ** 2


def coll(A, B):
    J = set(A) & set(B)
    if len(J) == 2:
        x, y = sorted(J)
        e, f = sorted(set(A) ^ set(B))
        a, b = z(x, e)
        c, d = z(x, f)
        u, v = z(y, e)
        g, h = z(y, f)
        return a * c * v * h - b * d * u * g
    a, b = radius(A)
    c, d = radius(B)
    return a * d - b * c


def make():
    seen = set()
    for A, B in combinations(combinations(range(5), 3), 2):
        if not set(A + B) >= {3, 4}:
            continue

        def sw(x):
            return 3 - x if x in [1, 2] else x

        if tuple(sorted(tuple(sorted(map(sw, U))) for U in (A, B))) in seen:
            continue
        seen.add((A, B))
        C = coll(A, B)
        by = defaultdict(dict)
        for e, w in C.to_dict().items():
            by[e[4:]][e[:4]] = int(w)
        yield (
            "".join(map(str, A)) + "_" + "".join(map(str, B)),
            {h: S.from_dict(v) for h, v in by.items()},
        )


def sub(pts, I):
    p, q, x, y = I
    a, b = pts[p]
    c, d = pts[q]
    return [
        r
        for t in (x, y)
        for r in ((pts[t][0] - a) / (c - a), (pts[t][1] - b) / (d - b))
    ]


def vv(pt, mons):
    h = [[x**r for r in range(5)] for x in pt]
    return [(h[0][i] * h[1][j] * h[2][k] * h[3][l]).to_list() for i, j, k, l in mons]


def basis(co):
    x = sorted({e for y in co.values() for e in y.to_dict()})
    return x, [[int(y[e]) for e in x] for y in co.values()]


def mark(x, y):
    U = [0, 3, 4, 5]
    X.append((R.constant(1), R.constant(1)))
    m, n = [i for i in U if i not in (x, y)]
    pol = coll([x, y, m], [x, y, n])
    X.pop()
    return pol


def rem(c, f):
    d = defaultdict(lambda: S.constant(0))
    for e, s in c.items():
        m = R.from_dict({(0, 0, 0, 0) + e: 1}) % f
        for k, v in m.to_dict().items():
            d[k[4:]] += int(v) * s
    return dict(d)


def test(cases):
    lines = [
        """ring r=0,(a,b,c,d),dp;
 ideal H; ideal B=a,b,c,d,a-1,b-1,c-1,d-1,a-c,b-d,a-b,c-d,a*d-b*c,(a-1)*(d-1)-(b-1)*(c-1),a*(1-c)*d*(1-b)-b*(1-d)*c*(1-a);
 poly p; int i;
 proc go(ideal I,ideal J){
  ideal h=std(I);int k;poly f;
  for(k=1;k<=size(J);k++){if(h[1]==1){break;} f=reduce(J[k],h);if(f==0){h=ideal(1);break;}if(deg(f)>0){h=std(quotient(h,ideal(f)));}}
  if(h[1]!=1){return(0);}return(1);}
 """
    ]
    for tag, polys in cases:
        lines.append(
            "H="
            + ",".join(str(p).replace(" ", "") for p in polys)
            + ';if(!go(H,B)){"'
            + tag
            + '";}'
        )
    lines.append('"PASS";')
    output = link.run("\n".join(lines))
    assert output.strip() == "PASS", output[:800]


# For deficient modular ranks use direct relations in the char-zero graph.
def inverse_rows(n, G, v):
    name = {2: "2012", 3: "3013", 7: "7012"}[n]
    code = (
        link.graph(G, v, tuple(map(int, name[1:])))
        + """
 ring s=0,(w,x0,x1,x2,x3,t,u),(dp(5),dp(2));
 ideal H=std(imap(r,h));int j;intvec wt=1,1,1,1,1,0,0;
 for(j=1;j<=size(H);j++){if(deg(H[j],wt)<=1){string(H[j]);}}
 """
    )
    lines = link.run(code).splitlines()
    assert parse(lines[0]) in (parse(forms[name]), -parse(forms[name]))
    assert lines[-1] == ("w+1" if D[n][1] == 2 else "w-1")
    for i in range(4):
        row = next(r for r in lines if "x%d" % i in r)
        assert "w" not in row and all("x%d" % k not in row for k in range(i))
    return tuple(lines)


D = dict(enumerate(data()))
forms = dict(
    row.split()
    for row in Path(__file__)
    .with_name("Erdos827TriangleImages.txt")
    .read_text()
    .splitlines()
)


def inv(x, f):
    g, a, _ = x.xgcd(f)
    if not g.is_one():
        raise ValueError()
    return a


@lru_cache(None)
def sample(n, t, lines):
    def at(s, x):
        assert re.fullmatch(r"[0-9utx+*^()\-]+", s)
        return L(
            eval(
                s.replace("^", "**"),
                dict(
                    t=t,
                    u=L([0, 1]),
                    __builtins__={},
                    **{"x%d" % i: b for i, b in enumerate(x)},
                ),
            )
        )

    X = [0] * 4
    f = at(lines[0], X)
    if f.degree() != int(parse(lines[0]).degrees()[1]):
        raise ValueError()
    for i in range(3, -1, -1):
        r = next(s for s in lines if "x%d" % i in s)
        a = at(r, X)
        X[i] = 1
        b = at(r, X) - a
        X[i] = -(a * inv(b, f)) % f
    assert all((at(r, X) % f).is_zero() for r in lines[1:-1])
    a, N, v = D[n]
    z = {}
    for (i, j), (b, e) in v.items():
        h = L([(-1 if N == 2 else 1) ** b])
        for k, l in zip(X, e):
            h = (h * (k**l if l >= 0 else inv(k, f) ** (-l))) % f
        z[i, j] = z[j, i] = h
    pts = [(L([]), L([])), (L([1]), L([1]))]
    for i in range(2, 5):
        q = ((z[0, 1] - z[1, i]) * inv(z[0, i] - z[1, i], f)) % f
        pts.append(((z[0, i] * q * inv(z[0, 1], f)) % f, q))
    return pts, f


def pointrows(pts, f, I, mons):
    a, b, x, y = I
    z = [
        ((pts[i][k] - pts[a][k]) * inv(pts[b][k] - pts[a][k], f)) % f
        for i in [x, y]
        for k in range(2)
    ]
    h = [[(v**r) % f for r in range(5)] for v in z]
    y = [
        (((h[0][a] * h[1][b]) % f) * ((h[2][c] * h[3][d]) % f)) % f
        for a, b, c, d in mons
    ]
    for i in range(f.degree()):
        row = [v[i] for v in y]
        l = lcm(*(int(x.q) for x in row))
        yield [int(x * l) for x in row]


def tests(n, Is, lines):
    kk = dict(make())
    total = []
    for I, names in Is:
        mons = sorted(set().union(*(kk[nm] for nm in names)))
        raw = []
        for s in range(2, 34):
            try:
                raw.extend(pointrows(*sample(n, s, lines), I, mons))
            except ValueError:
                continue
            if len(raw) >= 52:
                break
        assert len(raw) >= 42
        M = fmpz_mat(raw)
        for nm in names:
            c = kk[nm]
            x, A = basis(c)
            mat = M * fmpz_mat(
                [A[list(c).index(m)] if m in c else [0] * len(x) for m in mons]
            )
            h, d, r = mat.rref()
            forms = [
                S.from_dict({e: int(y) for e, y in zip(x, row) if y})
                for row in h.tolist()[:r]
            ]
            total.append((str(I) + " " + nm, forms))
    test(total)
    return len(total)


def shape_bounds(n, table):
    # Absolute irreducibility for ONE generically injective projection.
    f = parse(forms[str(n) + ("013" if n == 3 else "012")])
    assert f != link.t + 1
    assert (
        gcd(
            *(
                min(i * a + j * b for i, j in g.to_dict())
                for g in [f, point_curve(f)]
                for a, b in product(range(-3, 4), repeat=2)
            )
        )
        == 1
    )

    def tr(p):
        return tuple(pair(p[a], p[b]) for a, b in (table[p.index(i)] for i in range(5)))

    group = [p for p in permutations(range(5)) if tr(p) == table]
    out = {}
    for T in link.reps(table):
        f = parse(forms[str(n) + "".join(map(str, T))])
        for p in [(0, 1, 2), (0, 2, 1), (2, 0, 1)]:
            g = link.ring.from_dict({(i, j): x for i, j, x in link.transform(f, p)})
            lower = bound(g)
            upper = max(map(int, point_curve(g).degrees()))
            for a in group:
                i, j, k = [a[T[p.index(m)]] for m in range(3)]
                out[pair(i, j), k] = lower, upper
    assert len(out) == 30
    return out


def sections(n, G, ds):
    degree = link.run(f"ring r=0,(w,x0,x1,x2,x3),dp;ideal g={G};degree(std(g));")
    assert list(map(int, re.findall(r"// degree .*?= (\d+)", degree))) == [el.deg[n]]
    saved = el.cuts[2 * (n - 2)]
    pts = []
    try:
        for c in CUTS[n]:
            el.cuts[2 * (n - 2)] = c
            pts.extend(tuple(el.getpts(*D[n], x)) for x in el.cut(G, ds, n, 0))
    finally:
        el.cuts[2 * (n - 2)] = saved
    return pts


def check(n, mon, mat, ranks, G, ds):
    table, N, v = D[n]
    bounds = shape_bounds(n, table)
    pts = sections(n, G, ds)
    cases = []
    low, high = 100, 0
    orders = [tuple(map(int, x)) for x in ORDERS[n]]
    assert [pair(*I[:2]) for I in orders] == list(combinations(range(5), 2))
    for I in orders:
        assert len(set(I)) == 4
        key = pair(*I[:2])
        for z in I[2:]:
            lo, hi = bounds[key, z]
            assert lo > 2
            low, high = min(low, lo), max(high, hi)
        (missing,) = set(range(5)) - set(I)
        m = tuple(sorted([0, 5, 3, 4][I.index(v)] for v in table[missing]))
        rows = []
        past = set()
        for pt in pts:
            if pt in past:
                continue
            s = pt
            for _ in range(12):
                past.add(s)
                s = tuple((x.frobenius(), y.frobenius()) for x, y in s)
            rows.extend(map(list, zip(*vv(sub(pt, I), mon))))
        mm = flint.nmod_mat(rows, 10009)
        bad = []
        for name, A in mat.items():
            r = (mm * A).rank()
            assert r <= ranks[m, name]
            if r < ranks[m, name]:
                bad.append(name)
        if bad:
            cases.append((I, bad))
    count = tests(n, cases, inverse_rows(n, G, v)) if cases else 0
    print(n, len(pts), low, high, 190 - count, count, flush=True)
    return count


def main():
    if not __debug__:
        raise RuntimeError("keep assertions on")
    pols = dict(make())
    assert len(pols) == 19
    mon = sorted(set().union(*pols.values()))
    mat = {}
    for name, c in pols.items():
        x, A = basis(c)
        mat[name] = flint.nmod_mat(
            [A[list(c).index(m)] if m in c else [0] * len(x) for m in mon], 10009
        )
    ranks = {}
    ideals = []
    for m in combinations([0, 3, 4, 5], 2):
        for name, c in pols.items():
            r = rem(c, mark(*m))
            ranks[m, name] = fmpz_mat(basis(r)[1]).rank()
            ideals.append((str(m) + " " + name, r.values()))
    test(ideals)
    print("Universal ideals", len(ideals), "PASS", flush=True)
    print("table samples min_degree max_degree rank_equal exact", flush=True)
    assert list(ORDERS) == [2, 3, 4, 5, 6, 7, 9, 10]
    count = 0
    for n in ORDERS:
        G, ds = el.base(n, *D[n][1:])
        count += check(n, mon, mat, ranks, G, ds)
    assert count == 70
    print("PASS", count)


if __name__ == "__main__":
    main()
