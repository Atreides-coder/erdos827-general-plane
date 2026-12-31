"""Cyclic old residues. All operations are exact. Keep assertions enabled."""

if __name__ == "__main__" and "_h5_checked" not in globals():
    from Erdos827H5Check import run as run_isolated

    run_isolated("Cyclic")

from Erdos827H5Limit import (
    field,
    make,
    lab,
    circle,
    position,
    norm,
    diff,
    add,
    mul,
    det,
    dot,
    scale,
    rot,
    prod,
    sub,
    product,
)

F, P = field(1)


def central(B, I, a):
    i, j, k = I
    v = diff(B[j], B[i])
    return (
        norm(diff(B[k], B[i])) - dot(diff(B[k], B[i]), add(v, scale(rot(v), a)))
    ).is_zero()


def asgn(var=0, sg=1):
    q = [7, 13, 18, 31]
    assert 0 < prod(q) < 1000003
    r = F(sg * q[var]) / prod(q)
    B = make(var, r)
    return B, [(I, a, central(B, I, a)) for I in lab for a in circle(B, I)]


def swap(z):
    return tuple(sorted(tuple(sorted(11 - i if i >= 5 else i for i in u)) for u in z))


def hit(S, P):
    h = P([])
    inf = True
    for T, D in S.items():
        w = P([1])
        e = False
        for v, (f, d) in D.items():
            w *= f
            e |= f.degree() < d
        h = h.gcd(w)
        inf &= e
    if h.degree() == 0 and not inf:
        return []
    assert not h.is_zero()
    return ([None] if inf else []) + [q for q, m in h.factor()[1]]


def valid(f, d, u):
    return f.degree() < d if u is None else (f % u).is_zero()


class Dual:
    def __init__(self, v=0, w=0):
        self.u, self.d = (
            (v, w) if isinstance(v, (int, type(F(0)), type(P([1])))) else (v.u, v.d)
        )

    def __neg__(self):
        return Dual(-self.u, -self.d)

    def __add__(self, v):
        v = Dual(v)
        return Dual(self.u + v.u, self.d + v.d)

    def __radd__(self, v):
        return self + v

    def __sub__(self, v):
        return self + -v

    def __rsub__(self, v):
        return -self + v

    def __mul__(self, v):
        v = Dual(v)
        return Dual(self.u * v.u, self.d * v.u + self.u * v.d)

    def __rmul__(self, v):
        return self * v

    def __truediv__(self, v):
        v = Dual(v)
        if v.u.is_zero() if hasattr(v.u, "is_zero") else v.u == 0:
            raise ZeroDivisionError("non-invertible dual denominator")
        return Dual(self.u / v.u, (self.d * v.u - self.u * v.d) / (v.u * v.u))

    def __rtruediv__(self, v):
        return Dual(v) / self

    def __pow__(self, k):
        assert k == 2
        return self * self


def DP(v):
    return Dual(P([Dual(a).u for a in v]), P([Dual(a).d for a in v]))


def direction(B, I, a):
    i, j, k = I
    v = diff(B[i], B[j])
    x, y, z = [B[w][0] ** 2 for w in (0, i, k)]
    l = (1 + x * y) * (1 + y * z) * (1 + x * z) / (x * y * z) / norm(v) - 1
    assert l.u == a * a
    if a.is_zero():
        raise ZeroDivisionError("diameter")
    return Dual(a, l.d / (2 * a))


def dual(U, var):
    return [
        (
            Dual(
                x,
                F(int(j == var + 1 or var == 0 and j == 0))
                if j != 1
                else F(-int(var == 0)),
            ),
            1
            / Dual(
                x,
                F(int(j == var + 1 or var == 0 and j == 0))
                if j != 1
                else F(-int(var == 0)),
            ),
        )
        for j, (x, y) in enumerate(U)
    ]


def first(B, I, J, a, b, F, P, blocks, x=23):
    # first point on I via slope, second on J via moving line whose two endpoints are 0,infty.
    a, b = direction(B, I, a), direction(B, J, b)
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
    ret = {}
    for T in sub(range(5), 3):
        row = {}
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
            if f.u.is_zero():
                # Divide only if the zeroth term vanishes over the MOVING divisor.
                if all(any(H <= C for C in blocks) for H in (U, V)) and (
                    full or not any(U | V <= C for C in blocks)
                ):
                    f = f.d
                else:
                    f = f.u
            else:
                f = f.u
            assert f.degree() <= d - hi and all(f[z].is_zero() for z in range(lo))
            row[tuple(sorted((tuple(sorted(U)), tuple(sorted(V)))))] = (
                f.right_shift(lo),
                d - hi - lo,
            )
        ret[T] = row
    return ret


def slope(B, X, P):
    d = P.gen()

    def V(k):
        if k == 5 or k == 6:
            return X
        return B[k]

    def vec(a, b):
        return diff(V(a), V(b))

    def n(a, b):
        if {a, b} == {5, 6}:
            return d * d + 1
        return P([norm(vec(a, b))])

    one = P([1])

    def dif(a, b):
        if {a, b} == {5, 6}:
            return (one, d)
        return tuple(P([v]) for v in vec(a, b))

    def rad(T):
        i, j, k = sorted(T)
        area = det(dif(k, j), dif(k, i))
        return n(i, j) * n(j, k) * n(i, k), area**2

    def quad(E, U):
        i, j = sorted(E)
        r, z = sorted(U)

        def V(h):
            return mul(dif(h, r), dif(h, z))

        if i == 5 and j == 6:
            return det(V(5), mul((one, d), add(dif(5, r), dif(5, z))))
        return det(V(i), V(j))

    S = {}
    for T in sub(range(5), 3):
        row = {}
        for U, V0 in sub(sub(T + (5, 6), 3), 2):
            X1, X2 = set(U), set(V0)
            if not ({5, 6} <= X1 or {5, 6} <= X2):
                continue
            if len(X1 | X2) == 5:
                u, v = rad(U)
                w, z = rad(V0)
                g = u * z - v * w
                h = 2
            else:
                g = quad(X1 & X2, X1 ^ X2)
                h = 1
            row[U, V0] = g, h
        S[T] = row
    return S


def cert(B, I, J, a, b, c, e, sg, var):
    p = 0 if sg == 1 else 1
    C = [{p, 2, 3, 4}] + [{1 - p, i, j} for i, j in sub([2, 3, 4], 2)]
    for k, line, cen in [(5, I, c), (6, J, e)]:
        for H in C:
            if (p in H) == cen and set(line[:2]) <= H:
                H.add(k)
    S = first(dual(B, var), I, J, a, b, F, DP, C)
    X = position(B, I, a, F(23))
    l, m, n = J
    L = B[l]
    v = diff(B[m], L)
    A = diff(X, L)
    r = det(v, A)
    D = dot(v, A) + b * r
    root = None
    if norm(A) == dot(A, add(v, scale(rot(v), b))):
        if D.is_zero():
            raise ArithmeticError("special chart at infinity")
        t = r / D
        U = add(v, scale(diff(rot(v), scale(v, b)), t))
        K = 1 - 2 * b * t + (b * b + 1) * t * t
        assert not K.is_zero() and U == scale(A, K)
        root = P([-t, 1])
    out = []
    for u in hit(S, P):
        mask = {T: [k for k, w in row.items() if valid(*w, u)] for T, row in S.items()}
        if root is not None and u is not None and u == root:
            dirs = slope(B, X, P)
            ds = {T: {k: dirs[T].get(k, (P([]), 0)) for k in mask[T]} for T in S}
            for d in hit(ds, P):
                out.append(
                    {
                        T: [k for k, w in row.items() if valid(*w, d)]
                        for T, row in ds.items()
                    }
                )
        else:
            out.append(mask)
    return out


def combo(M):
    # Disjoint edges or triangle plus at most one disjoint edge.
    edges = {}
    for T, A in M.items():
        for w in A:
            e = frozenset(set(w[0] + w[1]) - {5, 6})
            if len(e) == 2 and all(w in M[Z] for Z in M if e <= set(Z)):
                edges.setdefault(e, set()).add(w)
    need = {T for T, A in M.items() if not any(len(set(u + v)) == 5 for u, v in A)}

    def ok(E):
        return all(any(e <= set(T) for e in E) for T in need)

    if ok([]):
        return True
    for e in edges:
        if ok([e]):
            return True
        for f in edges:
            if e.isdisjoint(f) and ok([e, f]):
                return True
    for T in M:
        E = [frozenset(e) for e in sub(T, 2)]
        if all(((*sorted(e), 5), (*sorted(e), 6)) in edges.get(e, set()) for e in E):
            if ok(E + [f for f in edges if f.isdisjoint(T)]):
                return True
    return False


def main(var, sg):
    B, L = asgn(var, sg)
    assert len(L) == 12
    pairs = 0
    left = []
    for (I, a, c), (J, b, e) in sub(L, 2):
        if I[1] == J[1]:
            continue
        pairs += 1
        A = cert(B, I, J, a, b, c, e, sg, var)
        if not A:
            continue
        D = cert(B, J, I, b, a, e, c, sg, var)
        for S, Z in product(A, D):
            M = {T: [k for k in S[T] if swap(k) in Z[T]] for T in S}
            if all(M.values()) and combo(M):
                left.append((I, J, int(c), int(e)))
                break
    assert pairs == 48
    assert not left, left
    print(var, sg, pairs, len(left), flush=True)


if __name__ == "__main__":
    for var, sg in product(range(4), [1, -1]):
        main(var, sg)
