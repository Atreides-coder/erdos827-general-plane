if __name__ == "__main__" and "_h5_checked" not in globals():
    from Erdos827H5Check import run as run_isolated

    run_isolated("Limit")

from itertools import combinations as sub, product
import sys
from collections import Counter
from Erdos827GenericFive import PP, p, norm, det, diff, dot, add, prod, mul
from Erdos827MixedFive import field
from Erdos827H5Circles import lab


def rot(u):
    return -u[1], u[0]


def scale(u, k):
    return u[0] * k, u[1] * k


def make(var, r):
    if r.is_zero():
        raise ZeroDivisionError("zero hyperbola parameter")
    z = [r * 0 + t for t in [7, 13, 18, 31]]
    z[var] = r
    a, b, c, d = z
    return [(t, 1 / t) for t in [a, -a, b, c, d]]


def circle(B, line):
    a, b, c = line
    i, j, k = [B[h] for h in line]
    v = diff(j, i)
    x, y, z = [B[h][0] ** 2 for h in (0, a, c)]
    if (x * y * z).is_zero():
        raise ZeroDivisionError("undefined radius")
    r = (1 + x * y) * (1 + x * z) * (1 + y * z) / (x * y * z)
    W = norm(v)
    if W.is_zero():
        return None
    l = r / W - 1
    assert l.is_square()
    d = l.sqrt()
    return [d] if d.is_zero() else [d, -d]


def position(B, line, a, s):
    i, j, k = [B[h] for h in line]
    v = diff(j, i)
    if (1 + s * s).is_zero():
        raise ZeroDivisionError("isotropic direction")
    return add(i, scale((1, s), dot(add(v, scale(rot(v), a)), (1, s)) / (1 + s * s)))


def test(B, I, J, a, b, F, P, x=23, detail=False):
    # first point on I via slope, second on J via moving line whose two endpoints are 0,infty.
    X = position(B, I, a, F(x))
    A = [*B, X]
    l, m, n = J
    L = B[l]
    v = diff(B[m], L)
    M = add(v, scale(rot(v), b))
    W = [P([u, z]) for u, z in zip(v, diff(rot(v), scale(v, b)))]
    D = P([1, -2 * b, b * b + 1])

    def co(u):
        return P([u])

    def cp(v):
        return tuple(map(co, v))

    def di(u):
        return diff(W, scale(cp(diff(u, L)), D))

    def size(u):
        return D * norm(diff(u, L)) + dot(W, cp(diff(M, scale(diff(u, L), 2))))

    def rad(T):
        i, j, k = sorted(T)
        x, y = A[i], A[j]
        if k != 6:
            z = A[k]
            return co(norm(diff(x, y)) * norm(diff(x, z)) * norm(diff(y, z))), co(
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
    g = P([])
    infty = True
    info = []
    for T in sub(range(5), 3):
        row = P([1])
        inf = False
        for U, V in sub([frozenset(z) for z in sub(T + (5, 6), 3)], 2):
            if not {5, 6} <= U | V:
                continue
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

            d, hi, lo = degree(6, l, m)
            D1, H1, L1 = degree(5, *I[:2])
            if d == lo + hi or D1 == H1 + L1:
                continue
            if full:
                n1, d1 = R[U]
                n2, d2 = R[V]
                f = n1 * d2 - n2 * d1
            else:
                f = quad(E, U ^ V)
            assert f.degree() <= d - hi and all(f[z].is_zero() for z in range(lo))
            if f.is_zero():
                row = P([])
                inf = True
                break
            f = f.right_shift(lo)
            if f.degree() < d - hi - lo:
                inf = True
            row *= f
        if not row.is_zero():
            g = g.gcd(row)
            infty &= inf
            if g.degree() == 0 and not infty:
                return None
        info.append((T, row.degree(), inf))
    if detail:
        print(
            "  hits",
            info,
            "G",
            g.degree(),
            infty,
            g.roots()[:2] if g.degree() > 0 else None,
        )
    return g.degree(), infty


def candidates(line):
    l = line.split()
    ty, var = map(int, l[:2])
    Q = PP([int(k) for k in l[13:]], p)
    assert Q.degree() == int(l[10])
    return ty, var, Q


def go(line):
    ty, var, G = candidates(line)
    I = lab[0]
    J = lab[ty]
    left = []
    ctr = Counter()
    for f, _ in G.factor()[1]:
        F, P = field(2 * f.degree())
        roots = P([int(k) for k in f]).roots()
        assert len(roots) == f.degree()
        r = roots[0][0]
        B = make(var, r)
        for a, b in product(circle(B, I), circle(B, J)):
            ctr["pairs"] += 1
            for u, v, i, j in [(I, J, a, b), (J, I, b, a)]:
                h = test(B, u, v, i, j, F, P, detail="detail" in sys.argv)
                if not h:
                    break
            else:
                assert (prod([B[i][0] for i in (0, 2, 3, 4)]) ** 2 - 1).is_zero()
                left.append((str(f), h))
    assert len(left) == 8
    print(ty, var, G.degree(), ctr["pairs"], len(left), flush=True)
    return ty, var


if __name__ == "__main__":
    with open(sys.argv[1] if len(sys.argv) > 1 else "Erdos827H5Pencil.txt") as fp:
        assert [go(line) for line in fp] == list(product(range(1, 5), range(4)))
