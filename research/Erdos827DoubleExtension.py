"""Local seventh-point obstruction for the two surviving double pentads.
Run after Erdos827DoublePentad.py. All polynomial identities are in
Q[s]/(f)[T]; reduction at a degree-one prime detects the roots to inspect.
"""

import re
from collections import Counter
from itertools import combinations as ch
from itertools import pairwise
from pathlib import Path

from flint import fmpq_mpoly_ctx
from flint import fmpq_poly as Q
from flint import nmod_poly as M

import Erdos827DoublePentad as dp


def setup(i, line, systems):
    global f, X, zero, one, pts, good
    x4 = Q([0, 1])
    polys = line.split(",")
    assert len(polys) == 6 and polys[-1] == "w-1"

    def val(s):
        terms = re.findall("[+-]?[^+-]+", s)
        assert "".join(terms) == s
        out = Q()
        for term in terms:
            sign = -1 if term.startswith("-") else 1
            atom = term.lstrip("+-")
            if atom.isdigit():
                out += sign * int(atom)
                continue
            m = re.fullmatch(r"(?:(\d+)\*)?x4(?:\^(\d+))?", atom)
            assert m
            out += sign * int(m[1] or 1) * x4 ** int(m[2] or 1)
        return out

    f = val(polys[0])
    assert (
        f.degree() == {665: 18, 677: 14}[i]
        and len(f.factor()[1]) == 1
        and f.factor()[1][0][1] == 1
    )
    one, zero = Q([1]), Q()
    X = [x4]
    for j, row in enumerate(polys[1:-1]):
        b, c = row.split(f"x{3 - j}")
        assert b.endswith("*") and int(b[:-1]) != 0
        X.append(-val(c) / int(b[:-1]))
    X.reverse()
    n, V = systems[i]
    assert n == 1

    def prod(seq):
        r = one
        for x in seq:
            r = r * x % f
        return r

    def z(a, b):
        return prod(
            (x**k if k >= 0 else inv(x) ** (-k))
            for x, k in zip(X, V[dp.so.pair(a, b)][1])
        )

    pts = [(zero, zero), (one, one)]
    for j in range(2, 6):
        v = (1 - z(1, j)) * inv(z(0, j) - z(1, j)) % f
        pts.append((v * z(0, j) % f, v))
    assert all(
        (pts[a][0] - pts[b][0] - (pts[a][1] - pts[b][1]) * z(a, b)) % f == 0
        for a, b in V
    )
    D = {}
    for a, b, c in ch(range(6), 3):
        p, q = pts[a]
        r, s = pts[b]
        t, u = pts[c]
        D[a, b, c] = prod(
            [
                p - r,
                q - s,
                p - t,
                q - u,
                r - t,
                s - u,
                inv(((p - r) * (q - u) - (p - t) * (q - s)) ** 2 % f),
            ]
        )
    W = [{t for t in D if D[t] == D[k]} for k in D]
    R = []
    for w in W:
        if w not in R:
            R.append(w)
    good = [w for w in ch(range(6), 4) if all(D[a] != D[b] for a, b in ch(ch(w, 3), 2))]
    assert max(map(len, R)) == 3
    assert len(R) == 11
    assert all(D.values())
    global classes
    classes = R


def check_real():
    # For |s|=1, s^(-m) f(s) is a real polynomial in s+1/s.
    m = f.degree() // 2
    assert Q(list(reversed(f))) == f
    y = Q([0, 1])
    a, b = Q([2]), y
    H = Q([f[m]])
    for j in range(1, m + 1):
        H += f[m + j] * b
        a, b = b, y * b - a
    assert H(2) * H(-2) < 0
    seq = [H, H.derivative()]
    while seq[-1].degree() > 0:
        seq.append(-(seq[-2] % seq[-1]))
    assert seq[-1]

    def changes(x):
        signs = [p(x) > 0 for p in seq if p(x)]
        return sum(a != b for a, b in pairwise(signs))

    assert changes(-2) - changes(2) == 1
    u = inv(y)

    def conj(x):
        a = Q()
        for c in reversed(x):
            a = (a * u + c) % f
        return a

    assert all(conj(a) == b for a, b in pts)

    def z(i, j):
        return (pts[i][0] - pts[j][0]) * inv(pts[i][1] - pts[j][1]) % f

    for a, b, c, d in ch(range(6), 4):
        assert (z(a, b) * z(c, d) - z(a, c) * z(b, d)) % f
    assert all(
        any(set(u) <= set(D) and set(v) <= set(D) for C in classes for u, v in ch(C, 2))
        for D in ch(range(6), 5)
    )


def inv(x):
    g, u, _ = x.xgcd(f)
    assert g == 1
    return u % f


def cv(v):
    return M([int(x.numerator) * pow(int(x.denominator), -1, p) % p for x in v], p)(
        root
    )


ctx = fmpq_mpoly_ctx.get(("s", "T"))
s, T = ctx.gens()


def lift(x):
    return ctx.from_dict({(i, 0): y for i, y in enumerate(x) if y})


def serialize(h):
    assert not h or h.degrees()[0] < f.degree()
    a = h.to_dict()
    return (
        [
            Q([a.get((i, j), 0) for i in range(f.degree())])
            for j in range(int(h.degrees()[1]) + 1)
        ]
        if h
        else []
    )


def modpoly(coeff):
    return M([int(cv(x)) for x in coeff], p)


def ok(mark, pair=None):
    # A point under test cannot consume a slot in the class of 024.
    sets = [set(c) for c in classes]
    for a, b in [mark] if pair is None else [mark, pair]:
        block = {tuple(sorted(a)), tuple(sorted(b))}
        for group in sets[:]:
            if group & block:
                block.update(group)
                sets.remove(group)
        if len(block) > 3 or (0, 2, 4) in block:
            return False
        sets.append(block)
    return True


def order(v, u):
    g = M([-int(u), 1], p)
    k = 0
    assert v
    while not v % g:
        v = v // g
        k += 1
    return k


def divides(a, u, k):
    # Synthetic division by (T-u) in Q[s]/f, repeated k times.
    for _ in range(k):
        b = []
        c = Q()
        for v in reversed(a):
            c = (c * u + v) % f
            b.append(c)
        if c:
            return False
        a = b[-2::-1] if len(b) > 1 else []
    return True


def parameter(i, j, k, cir):
    def z(i, j):
        a, b = pts[i]
        c, d = pts[j]
        return (a - c) * inv(b - d) % f

    a, b = pts[j]
    c, d = pts[k]
    u, v = 1 + T, slope * T
    if cir:
        h = z(i, k) * inv(z(i, j)) % f
        L = (u * lift(b - d) - v * lift(h * (a - c))) % F
        W = u * v * lift(1 - h) % F
    else:
        h = z(i, j) * z(i, k) % f
        L = (u * lift(a - c) - v * lift(h * (b - d))) % F
        W = (u * u - v * v * lift(h)) % F
    X, Y = (W * lift(a) - L * u) % F, (W * lift(b) - L * v) % F
    assert (
        modpoly(serialize(W)).degree() == 2
        and modpoly(serialize(W)).gcd(modpoly(serialize(L))).degree() == 0
    )
    # T=0,-1 keeps respectively the second, first coordinate of j or goes to infinity.
    roots = [Q(), Q([-1])]
    l = serialize(L)
    if len(l) == 2:
        roots.append(-l[0] * inv(l[1]) % f)
    for h0, h1 in pts:
        if (h0, h1) == (a, b):
            continue
        den = slope * (h0 - a) - (h1 - b)
        if den:
            roots.append((h1 - b) * inv(den) % f)

    # Only retain forbidden parameters over the actual number field.
    def at(A, r):
        z = Q()
        for c in reversed(serialize(A)):
            z = (z * r + c) % f
        return z

    bad = {}
    for r in roots:
        x, y, w = [at(C, r) for C in (X, Y, W)]
        if not w or any(not (x - w * a) % f or not (y - w * b) % f for a, b in pts):
            bad[int(cv(r))] = r
    return X, Y, W, bad


def compare(pts, W, pair):
    def delta(i, j):
        if j == 6:
            a, b = delta(j, i)
            return -a, -b
        if i == 6:
            return (pts[6][0] - W * pts[j][0]) % F, (pts[6][1] - W * pts[j][1]) % F
        return pts[i][0] - pts[j][0], pts[i][1] - pts[j][1]

    def radius(A):
        a, b, c = A
        x, y = delta(a, b)
        u, v = delta(a, c)
        s, t = delta(b, c)
        return (x * y % F) * (u * v % F) % F * (s * t % F) % F, (
            (x * v - y * u) % F
        ) ** 2 % F

    A, B = pair
    if len(set(A) & set(B)) == 2:
        i, j = sorted(set(A) & set(B))
        k, l = sorted(set(A) ^ set(B))
        x, y = delta(i, k)
        u, v = delta(i, l)
        a, b = delta(j, k)
        c, d = delta(j, l)
        return ((x * u % F) * (b * d % F) - (y * v % F) * (a * c % F)) % F, 4
    a, b = radius(A)
    c, d = radius(B)
    if 6 in A and 6 in B:
        return (a * d - b * c) % F, 12
    if 6 in A:
        return (a * d - (b * c % F) * W**2) % F, 8
    return ((a * d % F) * W**2 - b * c) % F, 8


def check(lab, stats):
    i, j, k, cir = lab
    mark = ((i, j, k), (6, j, k)) if cir else ((6, i, j), (6, i, k))
    if not ok(mark):
        stats["capacity"] += 1
        return
    X, Y, W, bad = parameter(*lab)
    Z = [tuple(map(lift, P)) for P in pts] + [(X, Y)]
    g = M([], p)
    inf = True
    full = []
    cache = {}
    for S in good:
        if {i, j, k} <= set(S):
            continue
        row = []
        h = M([1], p)
        low = False
        for pair in ch(ch(S + (6,), 3), 2):
            A, B = pair
            if 6 not in A + B or not ok(mark, pair):
                continue
            if pair not in cache:
                C, d = compare(Z, W, pair)
                a = serialize(C)
                assert len(a) <= d + 1
                cache[pair] = a, modpoly(a), d
            a, v, d = cache[pair]
            if not v:
                break
            low |= v.degree() < d
            h *= v
            row.append((a, v))
        else:
            full.append(row)
            inf &= low
            g = g.gcd(h)
    assert not inf and g, (lab, inf, g)
    stats["charts"] += 1
    for factor, _ in g.factor()[1]:
        assert factor.degree() == 1, (lab, factor)
        u = int(-factor[0] / factor[1])
        assert u in bad, (lab, u, bad.keys())
        r = bad[u]
        for row in full:
            if all(divides(a, r, order(v, u)) for a, v in row):
                stats["local"] += 1
                break
        else:
            raise AssertionError((lab, r))


def main():
    global F, root, p, slope
    if not __debug__:
        raise RuntimeError("Run without -O")
    systems = list(dp.systems(False))
    for p, slope, cases in [
        (1000000007, 37, [(665, 516185277), (677, 877807898)]),
        (1000000009, 71, [(665, 844062220), (677, 755913868)]),
    ]:
        for no, root in cases:
            setup(
                no,
                Path(__file__).with_name(f"Erdos827Double{no}.txt").read_text().strip(),
                systems,
            )
            assert cv(f) == 0 and cv(f.derivative()) != 0
            check_real()
            F = lift(f)
            assert good == [(i, j, 4, 5) for i, j in ch(range(4), 2)]
            assert {(0, 2, 4), (1, 2, 4)} in classes
            stats = Counter()
            for U in ch(range(6), 3):
                if U[-1] < 4:
                    continue
                for i in U:
                    j, k = sorted(set(U) - {i})
                    for cir in (False, True):
                        check((i, j, k, cir), stats)
            assert stats["capacity"] + stats["charts"] == 96
            assert stats["capacity"] == {665: 30, 677: 21}[no]
            print(no, p, slope, stats, flush=True)


if __name__ == "__main__":
    main()
