"""Check the four windows at five moving anchors, over F_251."""

from collections import Counter
from itertools import combinations as sub
from itertools import product
from math import prod

from flint import nmod_mpoly_ctx, nmod_poly

if not __debug__:
    raise SystemExit("Enable assertions")
p = 251
P = dict(
    zip("ABUVY", [(58, 203), (64, 134), (3, 0), (248, 0), (205, 170)], strict=True)
)
W = ["ABUY", "ABVY", "AUVY", "BUVY"]
R = nmod_mpoly_ctx.get(("x", "y"), p)
x, y = R.gens()
X = x, y


def diff(a, b):
    return a[0] - b[0], a[1] - b[1]


def det(a, b):
    return a[0] * b[1] - a[1] * b[0]


def norm(a):
    return a[0] ** 2 + a[1] ** 2


def mul(a, b):
    return a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0]


def cross(a, b, c):
    return det(diff(b, a), diff(c, a))


def N(a, b):
    return norm(diff(a, b))


def rad(t):
    a, b, c = map(P.get, t)
    return N(a, b) * N(b, c) * N(c, a) * pow(4 * cross(a, b, c) ** 2, -1, p) % p


def tri(t):
    return "".join(sorted(t))


T = {tri(t): rad(t) for t in sub(P, 3)}


def circle(t):
    a, b, c = map(P.get, t)
    return (
        norm(diff(X, a)) * cross(a, b, c)
        - N(a, b) * cross(a, X, c)
        - N(a, c) * cross(a, b, X)
    )


def poly(ab):
    a, b = map(P.get, ab)
    return N(a, b) * N(a, X) * N(b, X), 4 * cross(a, b, X) ** 2


def row(w):
    for i, j in sub(w, 2):
        edge = i + j
        a, b = P[i], P[j]
        rem = "".join(q for q in w if q not in edge)
        for c in rem:
            d = P[c]
            yield (
                "H" + edge + c,
                det(mul(diff(X, a), diff(X, b)), mul(diff(d, a), diff(d, b))),
            )
        num, den = poly(edge)
        for t in map(tri, sub(w, 3)):
            f = num - T[t] * den
            name = "K" + edge + "-" + t
            for old, value in T.items():
                if i in old and j in old and value == T[t]:
                    G = circle(old)
                    assert not f % G
                    f = f // G
                    name = "M" + name[1:]
            if f.total_degree():
                yield name, f
            else:
                assert f
        if i == w[0]:
            B, C = poly(rem)
            yield "D" + edge + "-" + rem, num * C - B * den


def init(F, u):
    a, b = P[u]
    M = F.compose(x + a, y + b)
    s = min(map(sum, M.monoms()))
    return tuple(int(M[s - i, i]) for i in range(s + 1))


def show(u, w):
    return {l: q for l, F in row(w) if len(q := init(F, u)) > 1}


def slope(q):
    return nmod_poly(list(q), p)


def common(Q):
    h = nmod_poly([], p)
    for q in Q:
        h = h.gcd(slope(q))
    return h.degree() > 0 or all(q[-1] == 0 for q in Q)


def check_origin(label, u):
    # 'H' vanishes at its three defining anchors or at A,B by ABU=ABV.
    if label[0] == "H":
        return u in label[1:] or (u, label) in [("A", "HUVB"), ("B", "HUVA")]
    if label[0] == "D":
        return u in label or (u, label) in [("U", "DAB-VY"), ("V", "DAB-UY")]
    return u in label[1:3]


LEFT = ("MAY-ABY", "HBYA")
RIGHT = ("MUY-UVY", "HVYU")
EXTRA = "MUY-ABU"


def report(u):
    print("\nold", u)
    rows = [show(u, w) for w in W]
    for w, r in zip(W, rows, strict=True):
        print(w, len(r), "order", sum(len(z) - 1 for z in r.values()))
        for l, q in r.items():
            assert check_origin(l, u)
            expected = 2 if (l[0] == "K" or (l[0] == "D" and u in w)) else 1
            assert len(q) == expected + 1
            print(" ", l, *q)
    tally = Counter()
    rem = set()
    for sel in product(*rows):
        Q = [r[k] for r, k in zip(rows, sel, strict=True)]
        lin = [q for q in Q if len(q) == 2]
        if lin and any(det(lin[0], v) % p for v in lin[1:]):
            tally["J"] += 1
        elif not common(Q):
            tally["initial"] += 1
        else:
            rem.add(sel)
    assert sum(tally.values()) + len(rem) == prod(map(len, rows))
    print("Jacobian", tally["J"], "initial forms", tally["initial"], "left", len(rem))
    if u != "Y":
        assert not rem
        return
    assert rem == set(product(LEFT + (EXTRA,), LEFT, RIGHT, RIGHT))
    slopes = {}
    for label, i, expect in zip(
        LEFT + RIGHT + (EXTRA,), [0, 0, 2, 2, 0], [85, 132, 128, 16, 128], strict=True
    ):
        a, b = rows[i][label]
        assert b and (a + 120 * b) % p == 0
        G = dict(row(W[i]))[label].compose(x + 205, y + 170)
        assert G.total_degree() == 2
        k = -int(G(1, 120)) * pow(b, -1, p) % p
        assert k == expect
        print("curvature", label, k)
        slopes[label] = k
    valid = []
    for s in sorted(rem):
        l, r = s[1], s[2]
        if slopes[s[3]] != slopes[r]:
            continue
        if slopes[s[0]] != slopes[r if s[0] == EXTRA else l]:
            continue
        valid.append(s)
        print("local", *s)
    assert len(valid) == 6 and {(s[1], s[2]) for s in valid} == set(
        product(LEFT, RIGHT)
    )


def dot(a, b):
    return a[0] * b[0] + a[1] * b[1]


def inv(t):
    return pow(t, -1, p)


def pair_test():
    # Contrast two X's in the Y residue class. All derivatives are
    # coefficients of the actual tangent slope difference, not of 251.
    v = (1, 120)
    Y = P["Y"]

    def deriv(ij):
        a, b = map(P.get, ij)
        r, s = diff(Y, a), diff(Y, b)
        return (
            2
            * T[tri(ij + "Y")]
            * (
                dot(v, r) * inv(norm(r))
                + dot(v, s) * inv(norm(s))
                - det(diff(b, a), v) * inv(det(diff(b, a), r))
            )
            % p
        )

    def mixed(i, a, b, z):
        r = diff(Y, P[i])
        baseline = norm(r) ** 2 * norm(v) * inv(4 * det(r, v) ** 2) % p
        assert baseline == {"A": 180, "B": 15, "V": 64}[i]
        # Reference slope for A belongs to the left pair. B and V have unique residues.
        w = 0, z
        return (
            2
            * baseline
            * (
                (a + b) * dot(v, r) * inv(norm(r))
                + dot(w, v) * inv(norm(v))
                - det(r, w) * inv(det(r, v))
            )
            % p
        )

    for u in "ABV":
        mixed(u, 0, 0, 0)
    assert [T[t] for t in ("ABV", "ABY", "AVY", "BVY")] == [1, 180, 127, 76]
    classes = list(product([85, 132], [128, 16]))
    alpha = [inv(i - j) for i, j in classes]
    assert alpha == [35, 211, 63, 132]
    for i, j in sub(range(4), 2):
        a, b = alpha[i], alpha[j]
        z = (classes[j][0] * b * b - classes[i][0] * a * a) * inv(b - a) % p
        R = [
            (a - b) * deriv("AB"),
            a * deriv("AB") - mixed("A", a, b, z),
            b * deriv("AB") - mixed("A", a, b, z),
            (a - b) * deriv("AV"),
            (a - b) * deriv("BV"),
        ]
        print("ABV", a, b, z, *[q % p for q in R])
        assert all(q % p for q in R)


if __name__ == "__main__":
    print("R^2", T)
    assert len(set(T.values())) == 8 and T["ABU"] == T["ABV"] == T["UVY"] == 1
    for t in T:
        for u, point in P.items():
            if u not in t:
                assert circle(t)(*point)
    assert W == [
        "".join(t) for t in sub(P, 4) if len({T[tri(v)] for v in sub(t, 3)}) == 4
    ]
    assert [len(list(row(w))) for w in W] == [38, 38, 39, 39]
    v = 1, 120
    assert norm(v) % p
    for i in "ABUV":
        assert det(diff(P[i], P["Y"]), v) % p
    for i, j in sub("ABUV", 2):
        G = circle(i + j + "Y").compose(x + 205, y + 170)
        assert (int(G[1, 0]) + 120 * int(G[0, 1])) % p
    for u in P:
        report(u)
    pair_test()
