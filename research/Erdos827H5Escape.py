"""H5 circle pairs at a single escaping parameter.  Python-flint 0.9.0.
All lower bounds are computed over a universal integer polynomial ring.
The finite-field checks retain identically vanishing initial forms.
"""

if __name__ == "__main__" and "_h5_checked" not in globals():
    from Erdos827H5Check import run as run_isolated

    run_isolated("Escape")

from fractions import Fraction as Fr
from functools import lru_cache
from itertools import combinations as sub, product
from flint import fmpz_mpoly_ctx
from Erdos827GenericFive import p, norm, det, diff, dot, add, prod, mul
from Erdos827MixedFive import field
from Erdos827H5Circles import lab

if not __debug__ or p != 1000003:
    raise SystemExit("Use the first prime and enable assertions.")


def rot(u):
    return -u[1], u[0]


def scale(u, k):
    return u[0] * k, u[1] * k


def inv(a):
    if a.is_zero():
        raise ZeroDivisionError("unsafe inverse")
    return a.inverse()


def invpoly(A):
    if A[0].is_zero():
        raise ZeroDivisionError("unsafe inverse series")
    return A.inverse_series_trunc(9)


F, P = field(2)
X = P.gen()


def shift(q, n):
    if n < 0:
        assert all(q[i].is_zero() for i in range(-n))
        return q.right_shift(-n)
    return q.left_shift(n)


def val(q):
    return next((i for i in range(q.degree() + 1) if not q[i].is_zero()), 10000)


def hv(a):
    k = val(a)
    assert k < 10000
    return k, shift(a, -k)


def setup(j, infty=False):
    const = [P([F(x)]) for x in [7, 13, 18, 31]]
    ratios = [(t * X, X * inv(t[0])) for t in const]
    ratios[j] = (X**2, P([1])) if not infty else (P([1]), X**2)
    B = [ratios[0], scale(ratios[0], -1), *ratios[1:]]

    def radii(I):
        a, b, c = I
        y = [B[i] for i in (0, a, c)]
        u, v, w = [t[0] ** 2 for t in y]
        r = (X**4 + u * v) * (X**4 + v * w) * (X**4 + u * w)
        d = X**4 * (u * v * w)
        m, R = hv(r)
        n, D = hv(d)
        assert D.degree() == 0
        return m - n, R * inv(D[0])

    def theta(I):
        k, r = radii(I)
        i, j, m = [B[z] for z in I]
        n, N = hv(norm(diff(i, j)))
        e = min(k - n, 0)
        assert e % 2 == 0
        A = (shift(r, k - n - e) * invpoly(N) - X ** (-e)).truncate(9)
        assert not A[0].is_zero() and A[0].is_square()
        return -e // 2, A.sqrt_trunc(9)

    return B, [theta(I) for I in lab]


def geometry(B, I, J, a, b, x=23):
    i, j, k = [B[z] for z in I]
    u = diff(j, i)
    M = add(u, scale(rot(tuple(shift(z, -a[0]) for z in u)), a[1]))
    X1 = add(i, scale((1, x), dot(M, (1, x)) * inv(F(1 + x * x))))

    A = [*B, X1]
    l, m, n = J
    L = B[l]
    v = diff(B[m], L)
    e = b[0]
    B0 = b[1]
    M = add(v, scale(rot(tuple(shift(z, -e) for z in v)), B0))

    W = [[r, c] for r, c in zip(rot(v), v)]
    W = [[shift(z, -e) for z in w] for w in W]
    # d/c = 1/(b+t) gives D'=1+t² and W'=(b+t)(t*v + Jv)
    W = [[B0 * r, B0 * c + X**e * r, X**e * c] for r, c in W]
    D = [P([1]), P([]), P([1])]
    return A, W, D, M


def mark(U, V, I, J):
    E = U & V
    full = len(E) == 1

    def degree(h, r, j):
        if full:
            return (
                4 * (int(h in U) + int(h in V)),
                2 * sum({h, r} <= w for w in [U, V]),
                2 * sum({h, j} <= w for w in [U, V]),
            )
        return (
            4 if h in E else 2,
            int(r in U | V and (h in E or r in E)),
            int(j in U | V and (h in E or j in E)),
        )

    d, hi, lo = degree(6, *J[:2])
    D1, H1, L1 = degree(5, *I[:2])
    return 0 if d == lo + hi or D1 == H1 + L1 else (d, hi, lo)


def makefun(A, W, D, M, J):
    # Coefficients in the second angular variable, over either exact polynomials or series.
    def cp(w):
        return tuple(map(C, w))

    W = cp(W)
    D = C(D)
    L = A[J[0]]

    def di(u):
        return diff(W, scale(cp(diff(u, L)), D))

    def size(u):
        return D * norm(diff(u, L)) + dot(W, cp(diff(M, scale(diff(u, L), 2))))

    def rad(T):
        i, j, k = sorted(T)
        x, y = A[i], A[j]
        if k != 6:
            z = A[k]
            return C(norm(diff(x, y)) * norm(diff(x, z)) * norm(diff(y, z))), C(
                det(diff(y, x), diff(z, x)) ** 2
            )
        area = D * det(diff(x, L), diff(y, L)) + det(W, cp(diff(x, y)))
        return size(x) * size(y) * norm(diff(x, y)), area**2

    def quad(E, U):
        i, j = sorted(E)
        r, z = sorted(U)
        if j == 6:
            return det(
                mul(di(A[r]), di(A[z])), cp(mul(diff(A[i], A[r]), diff(A[i], A[z])))
            )
        assert z == 6
        u, w = diff(A[i], L), diff(A[j], L)
        d = D * dot(u, w) + dot(W, cp(diff(diff(M, u), w)))
        h = D * det(u, w) + det(W, cp(diff(u, w)))
        c, e = diff(A[i], A[r]), diff(A[j], A[r])
        return d * det(c, e) + h * dot(c, e)

    R = {frozenset(z): rad(z) for z in sub(range(7), 3)}

    def f(U, V):
        if len(U & V) == 2:
            return quad(U & V, U ^ V)
        n1, d1 = R[U]
        n2, d2 = R[V]
        return n1 * d2 - n2 * d1

    return f


class C:
    def __init__(self, v):
        self.q = v if isinstance(v, list) else [v]

    def __add__(a, b):
        if not isinstance(b, C):
            b = C(b)
        from itertools import zip_longest

        return C([x + y for x, y in zip_longest(a.q, b.q, fillvalue=0)])

    __radd__ = __add__

    def __mul__(a, b):
        if not isinstance(b, C):
            return C([z * b for z in a.q])
        q = [0] * (len(a.q) + len(b.q) - 1)
        for i, u in enumerate(a.q):
            for j, v in enumerate(b.q):
                q[i + j] += u * v
        return C(q)

    __rmul__ = __mul__

    def __neg__(a):
        return C([-v for v in a.q])

    def __sub__(a, b):
        return a + (-b)

    def __pow__(a, n):
        assert n == 2
        return a * a


Ring = fmpz_mpoly_ctx.get(("h", "b", "a", "c", "d", "e", "f", "g", "x", "y"))
h, b, a, c, d, e, f, g, x, y = Ring.gens()
one = h**0
zero = h * 0


@lru_cache(None)
def recordsym(central, J, degenerate=False):
    wild = (one, zero)
    u, v, w = (a, c), (d, e), (f, g)
    if central:
        A = [wild, scale(wild, -1), scale(u, h), scale(v, h), scale(w, h)]
    else:
        A = [scale(u, h), scale(u, -h), wild, scale(v, h), scale(w, h)]
    xx = (x, y) if not degenerate else (1 + x, y)
    A.append(xx)
    L = A[J[0]]
    q = diff(A[J[1]], L)
    E = int(central or 2 not in J[:2])
    V = tuple(z // h**E for z in q)
    M = add(q, scale(rot(V), b))
    W = [[b * r, b * c + h**E * r, h**E * c] for r, c in zip(rot(V), V)]
    D = [one, zero, one]
    eq = makefun(A, W, D, M, J)
    data = {}
    for T in sub(range(5), 3):
        R = {}
        for U, V in sub([frozenset(z) for z in sub(T + (5, 6), 3)], 2):
            if not {5, 6} <= U | V:
                continue
            k = mark(U, V, (7, 8, 9), J)
            if not k:
                continue
            D, hi, lo = k
            z = eq(U, V).q
            assert not any(z[D - lo + 1 :])
            z = z[: D - lo + 1]
            for _ in range(hi):
                m = []
                for q in z[:0:-1]:
                    v = q - (b * m[-1] if m else zero)
                    assert not v % (h**E)
                    m.append(v // (h**E))
                assert z[0] == b * m[-1]
                z = m[::-1]
            key = tuple(sorted((tuple(sorted(U)), tuple(sorted(V)))))

            def order(q):
                if not q:
                    return 10000
                if degenerate:
                    m = 10000
                    orderq = 0
                    while q:
                        r = q % (x * x + y * y)
                        if r:
                            m = min(m, min(z[0] for z in r.monoms()) + 2 * orderq)
                        q = q // (x * x + y * y)
                        orderq += 1
                    return m
                return min(z[0] for z in q.monoms())

            R[key] = [order(a) for a in z]
        data[T] = R
    return data


def records(B, I, J, a, b, x=23):
    A, W, D, M = geometry(B, I, J, a, b, x)
    f = makefun(A, W, D, M, J)
    data = {}
    for T in sub(range(5), 3):
        R = {}
        for U, V in sub([frozenset(z) for z in sub(T + (5, 6), 3)], 2):
            if not {5, 6} <= U | V:
                continue
            k = mark(U, V, I, J)
            if not k:
                continue
            d, hi, lo = k
            z = f(U, V).q
            assert all(val(r) >= 9 for r in z[d - lo + 1 :]), (U, V, z)
            z = z[: d - lo + 1]
            for l in range(hi):
                u = []
                bi = invpoly(b[1])
                e = b[0]
                for i, r in enumerate(z):
                    q = ((r - (u[-1] * X**e if u else 0)) * bi).truncate(9)
                    u.append(q)
                assert val(u[-1]) >= 9, (U, V, u[-1])
                z = u[:-1]
            key = tuple(sorted((tuple(sorted(U)), tuple(sorted(V)))))
            R[key] = [(i, v, q[v]) for i, q in enumerate(z) if (v := val(q)) < 9]
        data[T] = R
    return data


def roots(R):
    out = set()
    for f in R.values():
        if not f:
            return None
        for (i, w, a), (j, t, b) in sub(f, 2):
            g = Fr(w - t, j - i)
            if all(u - w + (k - i) * g >= 0 for k, u, c in f):
                out.add(g)
    return out


def combo(M):
    def go(rem, chosen):
        if not rem:
            return chosen
        r = min(rem, key=lambda r: len(M[r]))
        for u, v in M[r]:
            z = (set(u) | set(v)) - {5, 6}
            if len(z) == 3:
                yieldv = go(rem - {r}, chosen + [(r, u, v)])
                if yieldv:
                    return yieldv
            else:
                cut = {T for T in M if z <= set(T)}
                if not cut <= rem:
                    continue
                if all((u, v) in M[T] for T in cut):
                    a = go(rem - cut, chosen + [("m", u, v)])
                    if a:
                        return a
                if (set(u) ^ set(v)) == {5, 6}:  # permit H5 with X,Y as observers
                    for T in cut:
                        pairs = list(sub(T, 2))
                        E = set(pairs)
                        y = {
                            w
                            for w in M
                            if set(w) & set(T) and len(set(w) & set(T)) >= 2
                        }
                        if y <= rem and all(
                            (e + (5,), e + (6,)) in M[w]
                            for w in y
                            for e in pairs
                            if set(e) <= set(w)
                        ):
                            a = go(rem - y, chosen + [("h", T)])
                            if a:
                                return a
        return None

    return go(set(M), [])


def first(f, l):
    if not f:
        return P([])
    m = min(w + i * l for i, w, a in f)
    z = P([])
    for i, w, a in f:
        if w + i * l == m:
            z += P.gen() ** i * a
    return z.right_shift(val(z)) if not z.is_zero() else z


def checks(data, U, verbose=False):
    bound = {}
    for T, R in data.items():
        S = {}
        for key, f in R.items():
            B = {i: (w, a) for i, w, a in f}
            z = []
            for i, v in enumerate(U[T][key]):
                w, c = B.get(i, (9999, F(0)))
                assert w >= v or (v >= 9 and w >= 9), (T, key, w, v)
                if v < 10000:
                    assert v < 9
                    z.append((i, int(v), c if v == w else F(0)))
            S[key] = z
        bound[T] = S
    L = set()
    for R in bound.values():
        for f in R.values():
            L |= roots({None: f}) or set()
    q = sorted(L)
    L |= {q[0] - 1, q[-1] + 1} | {(i + j) / 2 for i, j in zip(q, q[1:])}
    ans = []
    for l in sorted(L):
        rows = {}
        g = P([])
        for T, R in bound.items():
            rows[T] = {k: first(f, l) for k, f in R.items()}
            q = prod(rows[T].values())
            if not q.is_zero():
                g = g.gcd(q)
            if g.degree() == 0:
                break
        if g.degree() == 0:
            continue
        assert not g.is_zero(), "unresolved identically zero row products"
        for q, multiplicity in g.factor()[1]:
            A = {
                T: {k for k, f in R.items() if (f % q).is_zero()}
                for T, R in rows.items()
            }
            if combo(A):
                if verbose:
                    print(l, q, list(map(len, A.values())))
                ans.append(A)
    return ans


def restrict(A):
    for T, R in A.items():
        if 2 in T:
            continue
        for u, v in R:
            if not (T in (u, v) and {5, 6} <= set(u + v)):
                return False
    return True


def permute(j, I, J):
    # Renumber the escaping singleton as 2, and normalize the second chord.
    central = j == 0
    old = j + 1
    t = {i: i for i in [0, 1, 5, 6]}
    if central:
        t.update(zip(J, (2, 3, 4)))
    else:
        assert J[1] != old
        t[old] = 2
        t.update(zip([i for i in J if i != old], (3, 4)))

    def move(term):
        return tuple(t[i] for i in term)

    return t, move(I), move(J)


def run(j, infinity):
    B, S = setup(j, infinity)
    totals = [0, 0, 0]
    for m, n in sub(range(6), 2):
        if lab[m][1] == lab[n][1]:
            continue
        if j and lab[n][1] == j + 1:
            m, n = n, m
        pm, I, J = permute(j, lab[m], lab[n])
        degenerate = bool(j and I[1] == 2)
        A = [None] * 5
        for i, r in enumerate(B):
            A[pm[i]] = r
        U = recordsym(j == 0, J, degenerate)
        for i, k in product([-1, 1], repeat=2):
            a, beta = (S[m][0], S[m][1] * i), (S[n][0], S[n][1] * k)
            R = records(A, I, J, a, beta)
            survivors = checks(R, U)
            totals[0] += 1
            if survivors:
                if not (degenerate and all(map(restrict, survivors))):
                    print(
                        "remaining", j, infinity, I, J, i, k, len(survivors), flush=True
                    )
                    for M in survivors:
                        print(" mask", list(map(len, M.values())), flush=True)
                    raise AssertionError("unresolved pair")
                totals[1] += 1
                totals[2] += len(survivors)
    assert totals[0] == 48
    assert totals == ([48, 32, 64] if j else [48, 0, 0])
    print(j, "infinity" if infinity else "zero", *totals, flush=True)


if __name__ == "__main__":
    for j in range(4):
        for infinity in [False, True]:
            run(j, infinity)
