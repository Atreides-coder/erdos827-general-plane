"""Function fields for moving pentads 4, 5, 9, 10. See Erdos827FinalLink."""

from functools import reduce

import Erdos827QuadraticLink as q  # noqa: F401
from Erdos827QuadraticLink import P, T, Z, comb, mod, r  # noqa: F401


def inv(n, G, k, j):
    a, b = ["1" + "".join(f"*x{i}" for i, x in enumerate(k) if x == h) for h in (1, -1)]
    code = f"""option(redSB);LIB "elim.lib";
 ring r=0,(w,x0,x1,x2,x3,t,u),dp;
 ideal G={G};ideal h=std(G+ideal({a}-u*{b},t-x{j}));
 int i;poly q;
 for(i=2;i<=5;i++){{
 q=var(i);if(dim(std(h+ideal(q)))>=1){{h=std(sat(h,ideal(q)));}}
 }}
 ring s=0,(w,x0,x1,x2,x3,t,u),(dp(5),dp(2));
 ideal H=std(imap(r,h));int j;intvec wt=1,1,1,1,1,0,0;
 for(j=1;j<=size(H);j++){{if(deg(H[j],wt)<=1){{string(H[j]);}}}}
 """
    return r.link.run(code).splitlines()


# The first block Gröbner equation is in t,U alone. The next
# triangular rows recover all torus variables over the primitive projection.
spec = {
    4: ((0, 0, 1, -1), 2),
    5: ((0, 1, 0, 0), 2),
    9: ((0, 0, 0, 1), 1),
    10: ((0, 0, 0, 1), 0),
}


def setup(n, G):
    global F0, f, pts, D, X, lines
    k, j = spec[n]
    lines = inv(n, G, k, j)
    F0 = r.parse(lines[0])
    D = int(F0.degrees()[0])
    assert lines[-1] == "w-1"
    assert len(F0.factor()[1]) == 1 and F0.factor()[1][0][1] == 1
    f = [
        Z([int(F0[i, j]) for j in range(1 + int(F0.degrees()[1]))])
        for i in range(D + 1)
    ]
    a, b = F0.degrees()
    assert (a, b) == {9: (6, 8), 4: (7, 8), 5: (10, 10), 10: (16, 16)}[n]
    flip = F0.context().from_dict(
        {(a - i, b - j): v for (i, j), v in F0.to_dict().items()}
    )
    assert flip in (F0, -F0)
    pts, X = points(n, lines)


zero = Z([])
one = Z([1])


def mul(x, y):
    a = [zero] * (2 * D - 1)
    for i, b in enumerate(x):
        if b:
            for j, c in enumerate(y):
                if c:
                    a[i + j] += b * c
    d = one
    for k in range(2 * D - 2, D - 1, -1):
        if a[k]:
            d *= f[D]
            for j in range(k):
                a[j] = a[j] * f[D] - (a[k] * f[j - k + D] if j >= k - D else zero)
    return a[:D], d


class L:
    def __init__(self, row, d=one):
        if not isinstance(row, (list, tuple)):
            row = [Z(row)] + [zero] * (D - 1)
        assert d
        g = reduce(Z.gcd, row, d)
        self.a = tuple(x // g for x in row)
        self.d = d // g

    def __add__(self, y):
        if not isinstance(y, L):
            y = L(y)
        return L([x * y.d + z * self.d for x, z in zip(self.a, y.a)], self.d * y.d)

    __radd__ = __add__

    def __neg__(self):
        return L([-x for x in self.a], self.d)

    def __sub__(self, y):
        return self + -y

    def __rsub__(self, y):
        return -self + y

    def __mul__(self, y):
        if not isinstance(y, L):
            y = L(y)
        a, d = mul(self.a, y.a)
        return L(a, d * self.d * y.d)

    __rmul__ = __mul__

    def inverse(self):
        rows = [
            mul(self.a, [one if j == i else zero for j in range(D)]) for i in range(D)
        ]
        M = [x for x, d in rows]
        B = [list(x) + [one if j == 0 else zero] for j, x in enumerate(zip(*M))]
        old = one
        for i in range(D - 1):
            if not B[i][i]:
                k = next(k for k in range(i + 1, D) if B[k][i])
                B[k], B[i] = B[i], B[k]
            for j in range(i + 1, D):
                for k in range(i + 1, D + 1):
                    B[j][k] = (B[j][k] * B[i][i] - B[i][k] * B[j][i]) // old
            old = B[i][i]
        v = [zero] * D
        den = B[-1][-2]
        for i in reversed(range(D)):
            v[i] = (den * B[i][-1] - sum(B[i][j] * v[j] for j in range(i + 1, D))) // B[
                i
            ][i]
        res = L([x * d * self.d for x, (_, d) in zip(v, rows)], den)
        assert not self * res - 1
        return res

    def __truediv__(self, y):
        if not isinstance(y, L):
            y = L(y)
        return self * y.inverse()

    def __rtruediv__(self, y):
        return self.inverse() * y

    def __pow__(self, n):
        if n < 0:
            return self.inverse() ** (-n)
        if n == 0:
            return L(1)
        if n == 1:
            return self
        h = self ** (n // 2)
        return h * h * (self if n % 2 else 1)

    def __bool__(self):
        return any(self.a)


def points(n, lines):
    t = L([zero, one] + [zero] * (D - 2))
    u = L(T)
    X = [L(0)] * 4

    def ev(s):
        return eval(
            s.replace("^", "**"),
            dict(t=t, u=u, __builtins__={}, **{f"x{i}": k for i, k in enumerate(X)}),
        )

    for i in range(3, -1, -1):
        row = min(
            (
                s
                for s in lines
                if f"x{i}" in s
                and "w" not in s
                and not any(f"x{j}" in s for j in range(i))
            ),
            key=len,
        )
        c0 = ev(row)
        X[i] = L(1)
        X[i] = -c0 / (ev(row) - c0)
    assert all(not ev(s) for s in lines[:-1])
    z = {}
    for (i, j), (b, e) in r.D[n][2].items():
        v = L((-1) ** b)
        for a, k in zip(X, e):
            v = v * a**k
        z[i, j] = z[j, i] = v
    assert not (X[spec[n][1]] - t)
    U = L(1)
    for x, k in zip(X, spec[n][0]):
        if k:
            U = U * x**k
    assert not U - u
    if n == 10:
        w = z[0, 1].inverse()
        z = {ij: v * w for ij, v in z.items()}
    pts = [(L(0), L(0)), (L(1), L(1))]
    for i in range(2, 5):
        v = (1 - z[1, i]) / (z[0, i] - z[1, i])
        pts.append((v * z[0, i], v))
    for i, j in comb(range(5), 2):
        assert not ((pts[i][0] - pts[j][0]) - (pts[i][1] - pts[j][1]) * z[i, j])
    return pts, X
