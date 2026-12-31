"""Verify all mixed smooth triangle intersections for the low-multiplicity branch.
Uses the previously checked projections and uniqueness theorem. No numeric tolerances.
Run with python-flint and Singular. Keep Python assertions enabled.
"""

import json
from pathlib import Path
from collections import Counter
from functools import lru_cache, cache
from itertools import combinations as ch, combinations_with_replacement
from flint import nmod_mat as MM, nmod, fmpq_poly as Q
from Erdos827TrianglePairs import P, prod, inv, glued, m, n
from Erdos827TriangleNodes import Z, M, fmpz, r


@lru_cache(None)
def F(a, p=P[0]):
    return m.l.ring.from_dict(
        {(i, j): int(v) for i, j, v in m.l.transform(m.l.parse(n.F[a]), p)}
    )


def pairs():
    names = sorted(set(n.F) - {"2034", "7014", "8024"})
    G = {a: [p for p in P if F(a, p) == F(a)] for a in names}
    for a, b in combinations_with_replacement(names, 2):
        for p in P:
            orbit = {
                prod(i, prod(x, j))
                for x in ([p, inv(p)] if a == b else [p])
                for i in G[a]
                for j in G[b]
            }
            if p != min(orbit) or (a == b and p == P[0]):
                continue
            if m.s.possible(glued(a, (0, 1, 2, 3, 4)) | glued(b, p + (5, 6)), 7):
                yield a, b, p


def res(A, B):
    # Direction u has unit modulus. Write the reciprocal polynomial in u + 1/u.
    R = A.resultant(B, 0)
    assert R and R.degrees()[0] == 0
    h = Z([int(R[0, j]) for j in range(int(R.degrees()[1]) + 1)])
    assert h
    X = Z([0, 1])
    for f in [X, X + 1, X - 1]:
        while not h % f:
            h = h // f
    d = h.degree() // 2
    assert 2 * d == h.degree() and list(h) == list(h)[::-1]
    s = Z([h[d]])
    a, b = Z([2]), X
    for j in range(1, d + 1):
        s += b * h[d + j]
        a, b = b, b * X - a
    return s


L = list(pairs())


def cost(h):
    A, B = h
    a, b = map(int, A.degrees())
    c, d = map(int, B.degrees())
    return (a + c) ** 2 * (a * d + b * c)


def orient(i):
    a, b, p = L[i]
    return min(P, key=lambda q: cost((F(a, q), F(b, prod(q, p)))))


def get(i, q):
    a, b, p = L[i]
    return F(a, q), F(b, prod(q, p))


def factors(i, q):
    S = res(*get(i, q))
    return [(list(map(int, k)), e) for k, e in S.factor()[1]]


def expand(k):
    U = Z([0, 1])
    v = 1 + U**2
    f = Z([k[-1]])
    for j, h in enumerate(k[-2::-1]):
        f = v * f + h * U ** (j + 1)
    return f


@cache
def coeffs(a, q):
    A = F(a, q)
    r, s = map(int, A.degrees())
    return [[int(A[i, j]) for j in range(s + 1)] for i in range(r + 1)]


def ev(a, q, u, p):
    return M([int(M(row, p)(u)) for row in coeffs(a, q)], p)


def local(q, t, u, p):
    z = [[0, 1, t], [1, 0, u], [t, u, 0]]
    i, j, k = q
    d = pow(z[i][j], -1, p)
    return z[i][k] * d % p, z[j][k] * d % p


def signature(D):
    # Canonical order is independent of the order of factors returned by FLINT.
    return sorted(D, key=lambda row: (len(row[0]), row[0]))


def initialize():
    assert len(L) == len(set(L)) == 5517


def liftpt(y, H, p, t, u, order):
    # Use the parameter whose complementary partial derivative is a unit.
    # Rows below use logarithmic derivatives in the four torus variables.
    N, T = m.nameid(y)
    B = m.P[N][2]
    assert len(H) == 4
    X = [nmod(x, p) for x in H]
    if not all(X):
        return
    Z = {}
    for key, (b, e) in B.items():
        v = nmod((-1) ** b, p)
        for a, g in zip(X, e):
            if g:
                v *= a**g
        Z[key] = v

    def z(i, j):
        return Z[m.l.pair(i, j)]

    a, b, c = T
    if z(a, c) != t * z(a, b) or z(b, c) != u * z(a, b):
        return
    d = ev(y, P[0], u, p)
    if d(t):
        return
    if d.derivative()(t):
        side = (b, c)
    elif M([int(M(row, p).derivative()(u)) for row in coeffs(y, P[0])], p)(t):
        side = (a, c)
    else:
        return

    def e(i, j):
        return B[m.l.pair(i, j)][1]

    rows = [[v - w for v, w in zip(e(*side), e(a, b))]]
    for k, l in ch([2, 3, 4], 2):
        L = [((0, k), (k, l)), ((0, 1), (1, k)), ((0, l), (1, l))]
        R = [((0, l), (k, l)), ((0, 1), (1, l)), ((0, k), (1, k))]
        g = [0] * 4
        residual = 0
        for sign, h in [(1, L), (-1, R)]:
            val = nmod(sign, p)
            for i, j in h:
                val *= z(*i) - z(*j)
            residual += val
            for i, j in h:
                x, y0 = z(*i), z(*j)
                if x == y0:
                    return
                for a0, (b0, c0) in enumerate(zip(e(*i), e(*j))):
                    g[a0] += val * (x * b0 - y0 * c0) / (x - y0)
        assert not residual
        rows.append(list(map(int, g)))
    if not MM(rows, p).det():
        return
    perm = T + tuple(sorted(set(range(5)) - set(T)))
    seq = [perm[i] for i in inv(order)] + list(perm[3:])
    i, j = seq[:2]
    h = z(i, j)
    pts = [(nmod(0, p), nmod(0, p)), (nmod(1, p), nmod(1, p))]
    for k in seq[2:]:
        a, b = z(i, k), z(j, k)
        if a == b:
            return
        q = (h - b) / (a - b)
        pts.append((q * a / h, q))
    for x, y0 in ch(range(5), 2):
        v, w = pts[x][0] - pts[y0][0], pts[x][1] - pts[y0][1]
        if not w or v * h != w * z(seq[x], seq[y0]):
            return
    for x, y0, k in ch(range(5), 3):
        if z(x, y0) == z(x, k):
            return
    for i, j, k, l in ch(range(5), 4):
        if z(i, j) * z(k, l) == z(i, k) * z(j, l):
            return
    return pts


def split(g, K):
    a, b = map(int, g.degrees())
    return [Q([int(g[i, j]) for j in range(b + 1)]) % K for i in range(a + 1)]


def trim(A):
    while A and not A[-1]:
        A.pop()
    return A


def gcd(A, B, K):
    while B:
        g, v, _ = B[-1].xgcd(K)
        assert g == 1
        while len(A) >= len(B):
            c = A[-1] * v % K
            for j, q in enumerate(B):
                A[j - len(B)] = (A[j - len(B)] - c * q) % K
            trim(A)
        A, B = B, A
    return [a * A[-1].xgcd(K)[1] % K for a in A]


def degens(i, q, k):
    K = Q(expand(k))
    A, B = get(i, q)
    H = gcd(trim(split(A, K)), trim(split(B, K)), K)
    x = Q([0, 1])
    for v in (Q([]), Q([1]), Q([-1]), x, -x, x * x, x.xgcd(K)[1]):
        while len(H) > 1:
            D = H[:]
            for j in range(len(D) - 2, -1, -1):
                D[j] = (D[j] + v * D[j + 1]) % K
            if D[0]:
                break
            H = D[1:]
    while len(H) >= 3:
        D = H[:]
        for j in range(len(D) - 3, -1, -1):
            D[j] = (D[j] + x * D[j + 2]) % K
        if D[0] or D[1]:
            break
        H = D[2:]
    return H


def string(v):
    return (
        "("
        + "+".join("(" + str(c) + ")*u^" + str(i) for i, c in enumerate(v) if c)
        + ")"
    )


def fiber(name, K, t, u):
    a, b, c, d, e, f = n.setup(name)
    out = m.l.run(f"""option(redSB);LIB "elim.lib";
 ring r=(0,u),(w,x0,x1,x2,x3),dp;minpoly={string(K)};
 ideal A={a};ideal B={b};poly T=({c})-{string(t)}*({d});poly U=({e})-{string(u)}*({f});
 ideal h=std(A+ideal(T,U));
 int j;poly q;
 for(j=1;j<=size(B);j++){{
 if(h[1]==1){{break;}}
 q=reduce(B[j],h);if(q==0){{h=ideal(1);break;}}
 if(deg(q)>0 && vdim(std(h+ideal(q)))!=0){{h=std(sat(h,ideal(q)));}}
 }}
 h=std(h);vdim(h);string(h);
 """)
    return out.splitlines()


def valid(QK, pts, N, T, X):
    v = m.P[N][2]

    def z(i, j):
        b, e = v[m.l.pair(i, j)]
        y = Q([(-1) ** b])
        for x, h in zip(X, e):
            assert x
            if h:
                y = y * (x if h > 0 else x.xgcd(QK)[1]) ** abs(h) % QK
        return y

    for i, j in ch(range(5), 2):
        a, b = pts[i]
        c, d = pts[j]
        assert a != c and b != d
        assert not ((a - c) * z(*T[:2]) - (b - d) * z(T[i], T[j])) % QK
    for i, j, k in ch(range(5), 3):
        assert z(i, j) != z(i, k)
    for i, j, k, l in ch(range(5), 4):
        assert (z(i, j) * z(k, l) - z(i, k) * z(j, l)) % QK


def exact(i, q, k, V):
    K = Q(expand(k))
    a, b, h = L[i]
    w = prod(q, h)
    u = Q([0, 1])
    t = V[0]
    assert all(v.degree() < K.degree() for v in V)
    assert all(
        not sum((x * t**j for j, x in enumerate(split(f, K))), Q([])) % K
        for f in get(i, q)
    )
    Pts = []
    for y, o, X in [(a, q, V[1:5]), (b, w, V[5:9])]:
        N, T = m.nameid(y)
        seq = tuple(T[k0] for k0 in inv(o))
        A = r.old(N, seq, 1, X, K)
        valid(K, A, N, seq + tuple(sorted(set(range(5)) - set(T))), X)
        Pts.append(A)
    A, B = Pts
    assert A[:3] == B[:3]
    v, z = A[2]
    assert v == t * z % K and (v - 1) == u * (z - 1) % K
    Z = A + B[3:]
    for i0, j0 in ch(range(7), 2):
        if Z[i0][0] == Z[j0][0] or Z[i0][1] == Z[j0][1]:
            return "same", i0, j0
    for i0, j0, k0 in ch(range(7), 3):
        a, b = Z[i0]
        c, d = Z[j0]
        f, g = Z[k0]
        if not ((a - c) * (b - g) - (a - f) * (b - d)) % K:
            return "line", i0, j0, k0
    for I in ch(range(7), 4):
        if not r.H(Z, I) % K:
            return "circle", *I
    raise AssertionError("not forbidden")


def forbidden_count(i, q, k):
    # Count distinct excluded roots in the number field, including the quadratic fiber.
    K = Q(expand(k))
    A, B = get(i, q)
    x = Q([0, 1])
    one = Q([1])
    values = [v % K for v in (Q([]), one, -one, x, -x, x * x, x.xgcd(K)[1])]
    for i0, v in enumerate(values):
        assert v not in values[:i0] and (v * v - x) % K
    rows = [split(g, K) for g in [A, B]]
    h = 0
    for v in values:
        if all(
            not sum((a * v**j for j, a in enumerate(row)), Q([])) % K for row in rows
        ):
            h += 1
    H = [-x, Q([]), one]
    for row in rows:
        if len(H) > 1:
            H = gcd(trim(row), H, K)
    return h + len(H) - 1


def check_place(i, q, k, p, x):
    # A unit leading coefficient on either side bounds every common t.
    assert fmpz(p).is_prime() and 0 < x < p
    v = M(list(map(int, expand(k))), p)
    assert not v(x) and v.derivative()(x)
    a, b, h = L[i]
    w = prod(q, h)
    f, g = ev(a, q, x, p), ev(b, w, x, p)
    assert f.degree() == len(coeffs(a, q)) - 1 or g.degree() == len(coeffs(b, w)) - 1
    return f.gcd(g)


def verify_factor(i, q, k, cert):
    # All implications are conditional on a real solution. Its existence makes
    # expand(k) irreducible, since u is nonreal and u+1/u is real.
    tag = cert[0]
    a, b, h = L[i]
    w = prod(q, h)
    if tag == "no-real":
        assert not n.readable(tuple(map(int, expand(k))))
    elif tag == "infield":
        assert k == [0, 1] and len(degens(i, q, k)) == 1
    elif tag == "empty":
        H = degens(i, q, k)
        assert len(H) == 2
        K = Q(expand(k))
        u = Q([0, 1])
        t = -H[0]
        z = [[0, Q([1]), t], [Q([1]), 0, u], [t, u, 0]]
        for name, o in [(a, q), (b, w)]:
            j, l, d = o
            assert z[j][l]
            den = z[j][l].xgcd(K)[1]
            if fiber(name, K, z[j][d] * den % K, z[l][d] * den % K) == ["0", "1"]:
                break
        else:
            raise AssertionError(i)
    elif tag == "geometry":
        assert len(cert[1]) == 9 and check_place(i, q, k, *cert[2:]).degree() == 1
        return exact(i, q, k, [Q(row[:-1]) / row[-1] for row in cert[1]])[0]
    elif tag == "forbidden":
        assert forbidden_count(i, q, k) == check_place(i, q, k, *cert[1:]).degree()
    else:
        assert tag == "win"
        _, p, x, T = cert
        G = check_place(i, q, k, p, x)
        assert len({t for t, _, _ in T}) == len(T) == G.degree()
        for t, A, B in T:
            assert 0 < t < p and not G(t) and x != t and 1 not in (x, t)
            left = liftpt(a, A, p, *local(q, t, x, p), q)
            right = liftpt(b, B, p, *local(w, t, x, p), w)
            assert left and right and left[:3] == right[:3]
            assert any(all(row) for row in r.mix(left + right[3:]))
    return tag


def main():
    initialize()
    C = Counter()
    path = Path(__file__).with_name("Erdos827TriangleCross.jsonl")
    certs = path.read_text().splitlines()
    assert len(certs) == len(L)
    for i, record in enumerate(certs):
        cert = json.loads(record)
        q = orient(i)
        E = signature(factors(i, q))
        assert len(E) == len(cert)
        for (k, e), item in zip(E, cert):
            C[verify_factor(i, q, k, item)] += 1
        if (i + 1) % 500 == 0:
            print(i + 1, dict(C), flush=True)
    assert C == {
        "forbidden": 134,
        "win": 5547,
        "no-real": 194,
        "same": 49,
        "circle": 7,
        "infield": 94,
        "empty": 11,
        "line": 2,
    }
    print("verified", len(L), sum(C.values()), dict(C))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("assertions required")
    main()
