"""Generic two-mark pentads with arbitrary further collisions, Erdos 827."""

from Erdos827DoubleFive import center
from Erdos827GenericFive import (
    PP,
    add,
    bad,
    c,
    cc,
    cross,
    diff,
    infinity,
    initial,
    norm,
    p,
    projection,
    rr,
    sub,
    window,
)
from Erdos827MixedFive import divided, fiber, field, testg
from Erdos827TwoMarks import base, tangents

if not __debug__:
    raise SystemExit("Enable assertions")


def merge(B, d, x):
    F, P = field(d)
    A = [tuple(map(F, a)) for a in B]
    D = P.gen(), P([1])

    def cn(u):
        return P([u[0]]), P([u[1]])

    def det(a, b):
        return a[0] * b[1] - a[1] * b[0]

    def dot(a, b):
        return a[0] * b[0] + a[1] * b[1]

    def grad(a, b):
        # numerator derivative modulo squared denominator
        u, v = diff(cn(x), cn(a)), diff(cn(x), cn(b))
        return (dot(u, D) * norm(v) + dot(v, D) * norm(u)) * det(u, v) - norm(u) * norm(
            v
        ) * det(diff(cn(b), cn(a)), D)

    def frac(t):
        a, b, h = t
        return (
            P([norm(diff(a, b)) * norm(diff(a, h)) * norm(diff(b, h))]),
            P([cross(a, b, h) ** 2]),
        )

    G = P([])
    free = True
    assert all(not cross(*pair, x).is_zero() for pair in sub(A, 2))
    assert all(not norm(diff(a, x)).is_zero() for a in A)
    for T in sub(A, 3):
        if bad((*T, x), False):
            continue
        H = P([1])
        degree = 0
        U = [frac(t) for t in sub((*T, x), 3)]
        for a, b in sub(T, 2):
            H *= grad(a, b)
            degree += 1
        for a in T:
            v = diff(cn(x), cn(a))
            u, w = norm(v) ** 2 * norm(D), det(v, D) ** 2
            for j, (s0, t0) in enumerate(U):
                factor = u * t0 - w * s0
                degree += 2
                if j >= 4:
                    assert not factor % norm(D)
                    factor = factor // norm(D)
                H *= factor
            U.append((u, w))
        free = free and H.degree() < degree
        G = G.gcd(H)
    return G.degree(), free


def exclude(rows, d, x, orders):
    F, P = field(d)
    xx, yy = x[0] - c * x[1], x[1]

    def ev(h):
        return sum((int(z) * xx**u * yy**v for (u, v), z in h.to_dict().items()), F(0))

    G = P([])
    for row, order in zip(rows, orders, strict=True):
        T = P([1])
        n = 0
        for f in row:
            if ev(f).is_zero():
                n += 1
                T *= P([ev(f.derivative(1)), ev(f.derivative(0))])
        assert n == T.degree() == order
        G = G.gcd(T)
    assert G.degree() == 0


def run(k):
    B = base(k)
    V, rows = divided(B)
    assert len(V) == 3 and all(B[3] in u and B[4] in u for u in V)
    assert all(norm(diff(a, b)) % p for a, b in sub(B, 2))
    assert all(cross(*U) % p for U in sub(B, 3))
    assert all(cc(a, b, g)((x - c * y) % p, y % p) for a, b, g, (x, y) in sub(B, 4))
    assert len({rr(*u) for u in sub(B, 3)}) == 8
    orig = [window(v) for v in V]
    for row in orig:
        assert all(f.total_degree() == f.degrees()[1] for f in row)
        assert sum(f.total_degree() for f in row) == 114
        assert (
            sum(
                f.total_degree() == 2
                and bool(initial(f, 2) % PP([(1 + c * c) % p, 2 * c, 1], p))
                for f in row
            )
            == 12
        )
    infinity(orig)
    for a in B:
        tangents(orig, a, [33 if a in v else 2 + (k == "CC1") for v in V])
    ban = B[:]
    for u, w in sub(list(sub(range(5), 3)), 2):
        if len(set(u + w)) == 5 and rr(*(B[i] for i in u)) == rr(*(B[i] for i in w)):
            a = B[next(iter(set(u) & set(w)))]
            g = diff(add(center(*(B[i] for i in u)), center(*(B[i] for i in w))), a)
            tangents(orig, g, [4 if a in v else 3 for v in V])
            ban.append(g)
    if k == "CC1":
        for i, j, q in [(0, 1, B[4]), (1, 0, B[3])]:
            y = add(q, diff(B[j], B[i]))
            tangents(
                orig, y, [2 if B[2] not in v else 3 if B[i] in v else 4 for v in V]
            )
            ban.append(y)
    exc = {tuple(map(field(1)[0], x)) for x in ban}
    assert len(exc) == 5 + 3 * (k == "CC1")
    assert all(f.total_degree() == f.degrees()[1] for row in rows for f in row)
    G = projection(rows)
    L = fiber(rows, G)
    L[1] = [v for v in L[1] if v[1] not in exc]
    circle_count = 0
    count = 0
    O = center(*B[:3])
    R = rr(*B[:3])
    orders = [3 if R in {rr(*t) for t in sub(v, 3)} else 1 for v in V]
    for d in L:
        out = []
        F, _ = field(d)
        for i, x, m in L[d]:
            if all(norm(diff(x, tuple(map(F, a)))).is_zero() for a in B[3:]):
                exclude(orig, d, x, [4] * 3)
                count += d
                continue
            if 4 * norm(diff(x, tuple(map(F, O)))) == F(R):
                a, b = [tuple(map(F, v)) for v in B[3:]]
                if (
                    norm(diff(a, b)) * norm(diff(a, x)) * norm(diff(b, x))
                    == F(R) * cross(a, b, x) ** 2
                ):
                    assert not cross(a, b, x).is_zero()
                    exclude(orig, d, x, orders)
                    circle_count += d
                    continue
            if m > 1 and merge(B, d, x) == (0, False):
                m = 1
            out.append((i, x, m))
        L[d] = out
    assert count == 2 and circle_count == 4
    print(k, G.degree(), [(d, m) for d in L for i, x, m in L[d] if m > 1], flush=True)
    testg(B, L)


if __name__ == "__main__":
    for k in ("CC1", "CH0", "CH1", "HH1"):
        run(k)
