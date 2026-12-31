"""Exact checks for Erdos827-零标记五点的双碰撞.md. Python 3.10+ stdlib.
Run without -O. No search, decimal arithmetic, or non-standard packages.
"""
from collections import Counter
from itertools import combinations
from math import isqrt


# Sparse Z[t,a,A,c,C,k,l]. Each exponent is given one byte, with t low.
# No input to a multiplication exceeds degree 6 per variable in each column,
# and the determinant multiplies at most seven such columns.
class Poly(dict):
    def __add__(self, q):
        if isinstance(q, int):
            q = {0: q}
        r = self.copy()
        for e, x in q.items():
            r[e] = r.get(e, 0) + x
            if not r[e]:
                del r[e]
        return Poly(r)

    __radd__ = __add__

    def __neg__(self):
        return Poly({e: -x for e, x in self.items()})

    def __sub__(self, q):
        return self + -q

    def __rsub__(self, q):
        return -self + q

    def __mul__(self, q):
        if isinstance(q, int):
            q = {0: q}
        out = Counter()
        for i, x in self.items():
            for j, y in q.items():
                out[i+j] += x*y
        return Poly({e: x for e, x in out.items() if x})

    __rmul__ = __mul__


def cyclic_identity():
    t, a, A, c, C, k, l = [Poly({1 << (8*j): 1}) for j in range(7)]
    e = (1-c)*t + c*k-l
    f = (1-C) + (C*k-l)*t
    g = c*(1-l*t)*(t-k) - C*(1-k*t)*(t-l)
    D = (1-k*l)*t*g + A*(1-k*t)*(1-l*t)*t*e - a*(t-k)*(t-l)*f
    v = t*t-1
    cols = [t*g*g, t*e*g*v, f*g*v, e*f*v*v, D, t*D, t*t*D]
    M = [[Poly() for _ in range(7)] for _ in cols]
    for i, col in enumerate(cols):
        for encoded, coeff in col.items():
            assert all((encoded >> (8*j)) & 255 <= 6 for j in range(7))
            M[i][encoded & 255][encoded >> 8] = coeff
    assert M[4][4] == Poly({e >> 8: x for e, x in (A*k*l*(1-c)).items()})
    # Laplace expansion by successively adding one polynomial.
    partial = {0: Poly({0: 1})}
    sizes = []
    for row in M:
        new = {}
        for mask, u in partial.items():
            for j, w in enumerate(row):
                if mask >> j & 1 or not w:
                    continue
                m = mask | 1 << j
                sign = (-1)**((mask >> (j+1)).bit_count())
                new[m] = new.get(m, Poly()) + sign*u*w
        partial = new
        sizes.append(max(len(x) for x in new.values()))
    assert partial == {127: Poly()}
    print('Universal 7x7 determinant over Z, largest supports by order', sizes)


F = (-16, 760, 14691, 65420, 72544, -24140, -36599, 1200, 64)
P = tuple(x*45 + y*49 for x, y in zip((56, 105, 112, 105, 56), (48, 105, -24, 105, -72)))
H = tuple(x*49 for x in (-104, -198, 120, 402, -16))


def product(f, g):
    r = [0]*(len(f)+len(g)-1)
    for i, x in enumerate(f):
        for j, y in enumerate(g):
            r[i+j] += x*y
    return r


def at(a, x):
    h = 0
    for v in reversed(a):
        h = h*x+v
    return h


def irreducible():
    # F is irreducible mod 53, hence over Q (its leading coefficient is a unit).
    p = 53

    def rem(f, g):
        r = list(f)
        while len(r) >= len(g):
            c = r[-1]*pow(g[-1], -1, p)
            for j in range(1, len(g)+1):
                r[-j] = (r[-j]-c*g[-j]) % p
            assert r.pop() == 0
        while r and not r[-1]:
            r.pop()
        return r

    u = [0, 1]
    for j in range(1, 9):
        v = [1]
        for _ in range(p):
            v = rem(product(v, u), F)
        u = v
        if j == 4:
            h = v[:]
            h[1] = (h[1]-1) % p
            g = F
            while h:
                g, h = h, rem(g, h)
            assert len(g) == 1
    assert u == [0, 1]


def example():
    # These integers in order, divided by 100, isolate all eight real roots.
    t = (-4000, -200, -100, -40, -15, 0, 100, 300, 2000)
    signs = [at([v*100**(8-j) for j, v in enumerate(F)], x) for x in t]
    assert all(a*b < 0 for a, b in zip(signs, signs[1:]))
    num = [49*x-45*y for x, y in zip(product(P, P), product(H, H))]
    assert all(v*F[-1] == num[-1]*u for u, v in zip(F, num)) and num[-1]
    irreducible()
    print('F irreducible mod 53, all 8 roots real. Cleared norm multiplier', num[0]//F[0])
    # One split reduction for *nonvanishing* on the entire set of algebraic roots.
    p = 65789
    assert all(p % j for j in range(2, isqrt(p)+1))
    roots = [4387, 6715, 9979, 16152, 25875, 36585, 37063, 44145]
    assert len(set(roots)) == 8 and all(at(F, s) % p == 0 for s in roots)
    i = next(j for j in range(p) if (j*j+1) % p == 0)

    def div(x, y):
        return x*pow(y, -1, p) % p

    W = [(6, 0), (7, 7), (-3, 3), (0, 0)]
    k = div(5, 3)
    groups = {}
    for s in roots:
        l = div(-at(P, s), at(H, s))
        assert (l*l*49-45) % p == 0 and (1-k*l) % p
        groups.setdefault(l, []).append(len(W))
        t = div(1+i*s, 1-i*s)
        u = div(1, t)
        b, c, B, C = 7+7*i, -3+3*i, 7-7*i, -3-3*i
        q = div(b*t*(t-l), t*t-1)
        w = div(c*t*(t-k), t*t-1)
        Q = div(B*u*(u-l), u*u-1)
        V = div(C*u*(u-k), u*u-1)
        z = div(w-q, Q-V)
        x = (q+Q*z) % p
        y = div(x, z)
        W.append((div(x+y, 2), div(x-y, 2*i)))
    assert sorted(map(len, groups.values())) == [4, 4]

    def dist(a, b):
        return sum((x-y)**2 for x, y in zip(W[a], W[b])) % p

    def det(a, b, c):
        (x, y), (s, t), (u, v) = W[a], W[b], W[c]
        return ((s-x)*(v-y)-(t-y)*(u-x)) % p

    T = range(12)
    assert all(dist(*e) for e in combinations(T, 2))
    assert all(det(*e) for e in combinations(T, 3))
    cyc = []
    for a, b, c, d in combinations(T, 4):
        if (det(a, b, c)*dist(a, d)+det(a, c, d)*dist(a, b)-det(a, b, d)*dist(a, c)) % p == 0:
            cyc.append((a, b, c, d))
    assert cyc == sorted(map(tuple, groups.values()))
    R = {(a, b, c): div(dist(a, b)*dist(b, c)*dist(c, a), det(a, b, c)**2)
         for a, b, c in combinations(T, 3)}
    n = 0
    for S in combinations(T, 5):
        if any(set(h).issubset(S) for h in cyc):
            continue
        values = {R[h] for h in combinations(S, 3)}
        if S[:4] == (0, 1, 2, 3):
            j = S[4]
            assert R[0, 1, j] == R[2, 3, j] and R[0, 2, j] == R[1, 3, j]
            assert len(values) == 8
            n += 1
        else:
            assert len(values) == 10
    assert n == 8
    print('Split reduction mod', p, 'groups', cyc, 'target pentads', n)
    print('Choosing any 3+3 leaves 10 GP points with 6 target pentads and 246 good pentads.')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run without -O')
    cyclic_identity()
    example()
