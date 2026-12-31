"""
Rational directions in the plane, Erdos 827. Python >= 3.10, standard library.
Run without -O. See the accompanying proof for the exhaustiveness argument.
The four families below encode Table 3 of Poonen & Rubinstein, Theorem 4.
https://math.mit.edu/~poonen/papers/ngon.pdf
"""

from math import lcm, isqrt
from functools import lru_cache
from itertools import count

if not __debug__:
    raise RuntimeError("Run without -O")
from itertools import permutations, product, combinations
from math import gcd
from collections import Counter, defaultdict
from fractions import Fraction as F


def sub(a, b):
    return tuple(x - y for x, y in zip(a, b))


def add(a, b):
    return tuple(x + y for x, y in zip(a, b))


def chart(ux):
    # constant column denominators 6; remaining coefficients integer
    assert tuple(map(sum, zip(*ux))) == (6,) + (0,) * (len(ux[0]) - 1)
    U, V, W, X, Y, Z = ux
    g = [U, X, V, Y, W, Z]
    phi = [(0,) * len(U)]
    for a in g[:-1]:
        phi.append(add(phi[-1], a))
    # vertices labels A B C D, D is meeting point
    for i, j, k in product(range(0, 4, 3), range(1, 5, 3), range(2, 6, 3)):
        p = (i, j, k)
        t = {}
        for a, b in combinations(range(4), 2):
            t[a, b] = t[b, a] = add(phi[p[a]], phi[p[b] if b < 3 else (p[a] + 3) % 6])
        for a, b, c, d in permutations(range(4)):
            q = [sub(t[e], t[a, b]) for e in [(a, c), (b, c), (a, d), (b, d), (c, d)]]
            yield tuple(
                tuple(v % 6 if j == 0 else v for j, v in enumerate(row)) for row in q
            )


def get2():
    tri = [(0, 1, 0), (0, 0, 1), (3, -1, -1)]
    return {r for l in permutations(tri) for r in chart(tri + list(l))}


def get1():
    out = set()
    for row in [
        (1, 0, 0, 1, 2, -2, 2, 1, 0, 1, 1, -1),
        (1, 0, 3, -3, 0, 1, 1, -1, 0, 2, 1, 1),
        (1, 0, 1, -2, 0, 2, 1, -2, 0, 1, 3, 1),
        (2, -4, 0, 1, 2, 1, 1, -2, 0, 3, 1, 1),
    ]:
        r = list(zip(row[::2], row[1::2]))
        for u in permutations(r[:3]):
            for v in permutations(r[3:]):
                out.update(chart(u + v))
    return out


def line(a, b, r, s):
    d = gcd(a, b)
    if d == 0:
        return (0, 0, r % 6, s % 6)
    v, w = b // d, -a // d
    if v < 0 or v == 0 and w < 0:
        v, w = -v, -w
    return (v, w, (v * r + w * s) % 6)


def det(C):
    (a, x, y), (b, z, w) = C[:2]
    return x * w - y * z


def lin2(C):
    (a, x, y), (b, z, w) = C[:2]
    return line(x, z, a, b) if x or z else line(y, w, a, b)


def lin1(C):
    (a, x), (b, z) = C[:2]
    return line(x, z, a, b)


def to_aff(C):
    (a, x, y), (b, z, w) = C[:2]
    D = det(C)
    if not D:
        return []
    r = []
    for c, g, h in C[2:]:
        u = F(g * w - h * z, D)
        v = F(h * x - g * y, D)
        r.append((u, v, (c - u * a - v * b) / 6))
    return {
        tuple((u, v, (t + u * k + v * j) % 1) for u, v, t in r)
        for j, k in product(range(abs(D)), repeat=2)
    }


C = get2()
D = get1()
S = set().union(*(to_aff(r) for r in C if det(r)))
iso = {(2, -1, 0), (1, -2, 0), (1, 1, 0)}


def linecoord(h):
    u, v, c = h
    for i, j in product(range(-4, 5), repeat=2):
        if u * i + v * j == 1:
            return ((F(i * c, 6), v), (F(j * c, 6), -u), (j, -i))


def words(h=None):
    if h:
        (x, v), (y, u), (r, s) = linecoord(h)
        a, b = (x % 1, v), (y % 1, u)
        L = set()
        for f in S:
            for k, j in product(range(2), repeat=2):
                L.add(
                    tuple(
                        ((c + g * (x + k) + w * (y + j)) % 1, g * v + w * u)
                        for g, w, c in f
                    )
                )
        for col in D:
            if lin1(col) != h:
                continue
            (q, i), (p, j) = col[:2]
            m = r * i + s * j
            k = F(r * q + s * p, 6)
            assert m
            for z in range(abs(m)):
                L.add(
                    tuple(
                        ((F(l, 6) + F(w, m) * (z - k)) % 1, F(w, m)) for l, w in col[2:]
                    )
                )
    else:
        a, b = (0, 1, 0), (0, 0, 1)
        L = set(tuple((c, u, v) for u, v, c in f) for f in S)
    return a, b, L


# Affine charts along the 30 non-isosceles lines.
def orbit(h):
    a, b, c = h
    return min(
        (x, y, min(c, 6 - c))
        for t in [1, -1]
        for x, y, z in permutations([t * a, t * b, (-a - b) * t])
        if x > 0 or (x == 0 and y > 0)
    )


H = sorted(set(orbit(h) for h in set(map(lin1, D)) - iso))


def form(a):
    c, x = a
    assert (c * 12) % 1 == 0 and (x * 2) % 1 == 0
    return (int(c * 12) % 12, int(x * 2))


def minus(a, b):
    return ((a[0] - b[0]) % 12, a[1] - b[1])


def comb(x, a, y, b):
    return ((x * a[0] + y * b[0]) % 12, x * a[1] + y * b[1])


def check(a, b, d, e):
    # first two forms give slopes AD, BD and next two slopes AE,BE
    if not any(t[1] for t in (a, b, d, e)):
        return True
    if any(comb(x, a, y, b) == (0, 0) for x, y, z in iso):
        return True
    return (d, e) in masks(a, b)


@lru_cache(None)
def masks(a, b):
    allowed = set()
    for f in S:
        for k, j in product(range(2), repeat=2):
            val = tuple(
                (
                    (u * (a[0] + 12 * k) + v * (b[0] + 12 * j) + 12 * w) % 12,
                    u * a[1] + v * b[1],
                )
                for u, v, w in f[:2]
            )
            allowed.add(val)
    for line in lines:
        u, v, c = line
        if comb(u, a, v, b) != (2 * c, 0):
            continue
        for q in lines[line]:
            (p, r), (l, s) = q[:2]
            tt, k, t = (a, r, p) if r else (b, s, l)
            for j in range(abs(k)):
                x = F(tt[0] - 2 * t + 12 * j, k)
                y = F(tt[1], k)
                w = tuple(((2 * m + n * x) % 12, n * y) for m, n in q[:4])
                if w[:2] == (a, b):
                    allowed.add(w[2:])
    return allowed


lines = defaultdict(set)
for q in D:
    lines[lin1(q)].add(q[:4])


def graph(h):
    a, b, L = words(h)
    L = sorted(tuple(map(form, q)) for q in L)
    a, b = form(a), form(b)
    print("h", h, len(L), "max coef", max(abs(x[1]) for f in L for x in f))
    G = [set() for i in L]
    for i, j in combinations(range(len(L)), 2):
        P, Q = L[i], L[j]
        if any(x == y for x, y in zip(P, Q)):
            continue
        if any(
            minus(P[x], P[y]) == minus(Q[x], Q[y]) for x, y in combinations(range(3), 2)
        ):
            continue
        ok = True
        for x, y, h0 in [(0, 1, (0, 0)), (0, 2, a), (1, 2, b)]:
            if not all(
                check(
                    minus(p[x], h0), minus(p[y], h0), minus(q[x], h0), minus(q[y], h0)
                )
                for p, q in ((P, Q), (Q, P))
            ):
                ok = False
                break
        if ok:
            G[i].add(j)
            G[j].add(i)
    return L, G


def maxclique(G):
    best = []

    def f(l, sol):
        nonlocal best
        if len(sol) > len(best):
            best = sol
        while len(l) + len(sol) > len(best):
            p = l.pop()
            f(l & G[p], sol + [p])

    f(set(range(len(G))), [])
    return best


# Finite exceptional orders and one-sided modular obstructions.
spor = (30, 42, 60, 84, 90, 120, 210)
small = {d for k in spor for d in range(1, k + 1) if k % d == 0}
M = [
    i
    for i in range(1, 10081)
    if i // gcd(i, 12) <= 288 or any(i // gcd(i, lcm(j, 12)) <= 24 for j in spor)
]


def scalene(i, j, n):
    return all(x % n for x in [i, j, i - j, i + j, 2 * i - j, 2 * j - i])


@lru_cache(None)
def units(n):
    return [i for i in range(n) if gcd(n, i) == 1]


def sporbases():
    for n in sorted(small):
        done = set()
        for a in range(1, n):
            for b in range(1, n):
                if (a, b) in done or gcd(a, b, n) > 1 or not scalene(a, b, n):
                    continue
                for i, j, k in permutations((0, a, b)):
                    done.update(
                        (((j - i) * t) % n, ((k - i) * t) % n) for t in units(n)
                    )
                yield a, b, n


def genbases():
    for a, b, n in sporbases():
        yield a, b, n, None
    for h in H:
        ((ac, x), (bc, y), _) = linecoord(h)
        for m in M:
            n0 = lcm(12, m)
            done = set()
            for i in range(1, m + 1):
                if gcd(m, i) > 1 or i % gcd(m, 12) in done:
                    continue
                done.add(i % gcd(m, 12))
                a = (int(ac * n0) + 2 * x * i * (n0 // m)) % n0
                b = (int(bc * n0) + 2 * y * i * (n0 // m)) % n0
                k = gcd(n0, a, b)
                if n0 // k not in small and scalene(a, b, n0):
                    yield a // k, b // k, n0 // k, h


def prime(p):
    return p >= 2 and all(p % i for i in range(2, isqrt(p) + 1))


@lru_cache(8)
def field(n):
    for j in count(100000000 // n + 1):
        p = j * n + 1
        if prime(p):
            break
    div = [i for i in range(2, n + 1) if n % i == 0 and prime(i)]
    for r in count(2):
        z = pow(r, j, p)
        if all(pow(z, n // k, p) != 1 for k in div):
            break
    V = [1]
    for k in range(1, n):
        V.append(z * V[-1] % p)
    roots = {v: i for i, v in enumerate(V)}
    assert len(roots) == n and V[-1] * z % p == 1
    inv = [0] + [pow(1 - u, -1, p) for u in V[1:]]

    def point(a, b):
        w = (1 - V[-b]) * inv[a - b] % p
        return V[a] * w % p, w

    return p, V, roots, point


def extra(a, b, n, mod, fieldvalues):
    p, V, roots, point = fieldvalues
    x, y = point(a, b)
    for k in spor:
        if k % n:
            continue
        r = mod // k
        for d in range(r, mod, r):
            if d == a:
                continue
            for e in range(r, mod, r):
                if e == b or e == d or (d - e - a + b) % mod == 0:
                    continue
                u, v = point(d, e)
                if v == y:
                    if u == x:
                        raise ValueError("bad reduction of two different labels")
                    continue
                f = roots.get((x - u) * pow(y - v, -1, p) % p)
                if f is not None and f % r == 0 and f not in (a, b, d, e):
                    yield d, e, f


forms = {
    h: tuple(tuple(map(form, p)) for p in words(h)[2]) for h in lines if h not in iso
}
cfs = {h: linecoord(h)[2] for h in forms}
baseforms = [tuple((int(2 * g), int(2 * w), int(2 * c)) for g, w, c in f) for f in S]


def candidates(a, b, n, h):
    mod = lcm(12, 2 * n, *(j for j in spor if j % n == 0))
    p, V, roots, point = F0 = field(mod)
    a *= mod // n
    b *= mod // n
    sol = set()
    if n in small:
        sol.update(extra(a, b, n, mod, F0))
        sol.update(
            tuple((x * a + y * b + c * mod) // 2 % mod for x, y, c in f)
            for f in baseforms
        )
    for u, v, c in [h] if n > 210 and h else forms:
        if (a * u + b * v - c * (mod // 6)) % mod:
            continue
        t, j = cfs[u, v, c]
        s = (a * t + b * j) // 2
        for f in forms[u, v, c]:
            sol.add(tuple((q * (mod // 12) + z * s) % mod for q, z in f))
    sol = [
        (i, j, k)
        for i, j, k in sol
        if i not in (0, a)
        and j not in (0, b)
        and i != j
        and k not in (i, j, a, b)
        and (i - j - a + b) % mod
    ]
    return a, b, sol, mod, F0


def finitegraph(a, b, sol, n, F0):
    p, V, roots, point = F0
    pts = [point(i, j) for i, j, k in sol]
    G = [set() for f in sol]
    for i, j in combinations(range(len(sol)), 2):
        f, g = sol[i], sol[j]
        if f[0] == g[0] or f[1] == g[1] or f[2] == g[2]:
            continue
        if (
            (f[0] - g[0] - f[1] + g[1]) % n == 0
            or (f[0] - g[0] - f[2] + g[2]) % n == 0
            or (f[1] - g[1] - f[2] + g[2]) % n == 0
        ):
            continue
        x, y = pts[i]
        u, v = pts[j]
        if y == v:
            if x != u:
                continue
        else:
            t = roots.get((x - u) * pow(y - v, -1, p) % p)
            if t is None or t in f or t in g:
                continue
        G[i].add(j)
        G[j].add(i)
    return G


# No scalene triangle in any special chart.
def apply(x, y, f):
    return tuple(
        (u * x[0] + v * y[0] + w * 2, u * x[1] + v * y[1], u * x[2] + v * y[2])
        for u, v, w in f
    )


def cond(q):
    a, b, d, e = q
    # A triple (c,u,v) represents twice a direction c+4*u*r+4*v*s.
    opt = []
    for x, y, z in iso:
        opt.append([tuple(x * g + y * h for g, h in zip(a, b))])
    for f in S:
        eqs = [sub(x, y) for x, y in zip(apply(a, b, f[:2]), [d, e])]
        # we are free to choose integer lifts a,b, encoded by four options in S
        opt.append(eqs)
    ans = set()
    for E in opt:
        L = set()
        for tup in E:
            c, u, v = tup
            assert all((x * 2) % 1 == 0 for x in (c, u, v))
            c, u, v = int(c * 2) % 4, int(2 * u), int(2 * v)
            if not u and not v:
                if c:
                    break
                continue
            if u < 0 or (not u and v < 0):
                u, v, c = -u, -v, (-c) % 4
            L.add((u, v, c))
        else:
            ans.add(tuple(sorted(L)))
    if () in ans:
        return ((),)
    return sorted(ans)


def pc():
    L = sorted([apply((0, 4, 0), (0, 0, 4), f) for f in S])
    # a0=8r, b0=8s. cond multiplies the residual by 2 once more,
    # so each test is c+4*u*r+4*v*s = 0 mod 4.
    for i, j in combinations(range(len(L)), 2):
        f, g = L[i], L[j]
        if any(x == y for x, y in zip(f, g)):
            continue
        if any(
            sub(f[x], g[x])[1:] == sub(f[y], g[y])[1:]
            and (f[x][0] - g[x][0] - f[y][0] + g[y][0]) % 2 == 0
            for x, y in combinations(range(3), 2)
        ):
            continue
        tests = []
        for x, y, h0 in [(0, 1, (0, 0, 0)), (0, 2, (0, 4, 0)), (1, 2, (0, 0, 4))]:
            for p, q in ((f, g), (g, f)):
                tests.append(cond([sub(t[b], h0) for t in (p, q) for b in (x, y)]))
        yield i, j, tests


def fallback():
    E = {(i, j): t for i, j, t in pc()}
    N = 0
    total = 0
    sols = set()
    for Q in combinations(range(12), 4):
        if not all(e in E for e in combinations(Q, 2)):
            continue
        tests = [t for e in combinations(Q, 2) for t in E[e] if () not in t]
        if any(not t for t in tests):
            continue
        N += 1

        def hit(t, r, s):
            return any(all((r * u + s * v + c) % 4 == 0 for u, v, c in op) for op in t)

        def base(t):
            lines = set()
            for op in t:
                u, v, c = op[0]
                d = gcd(u, v)
                for k in range(d):
                    lines.add((u // d, v // d, F(4 * k - c, 4 * d) % 1))
            return lines

        assert tests
        circles = min(map(base, tests), key=len)
        for a, b, z in circles:
            i, j = next(
                (i, j)
                for i in range(-50, 51)
                for j in range(-50, 51)
                if i * a + j * b == 1
            )

            def narrow(row):
                ans = set()
                for op in row:
                    opts = []
                    for u, v, c in op:
                        q = u * b - v * a
                        h = (u * i + v * j) * z + F(c, 4)
                        if q:
                            opts.append((abs(q), q, h))
                        elif h % 1:
                            break
                    else:
                        if not opts:
                            return None
                        L, q, h = min(opts)
                        ans.add((q, h % 1))
                return ans

            if (a, b, 0) in iso and (8 * z) % 1 == 0:
                continue
            rows = (narrow(t) for t in tests)
            pairs = min(
                (p for p in rows if p is not None),
                key=lambda p: sum(abs(q) for q, h in p),
            )
            for q, h in pairs:
                for k in range(abs(q)):
                    t = (k - h) / q
                    r = (i * z + b * t) % 1
                    s = (j * z - a * t) % 1
                    total += 1
                    if any(
                        (8 * x) % 1 == 0
                        for x in (r, s, r - s, r + s, 2 * r - s, 2 * s - r)
                    ):
                        continue
                    if all(hit(row, 4 * r, 4 * s) for row in tests):
                        sols.add((r, s))
    print("fallback choices, trials, survivors", N, total, len(sols))
    assert N == 34
    return sols


representatives = Counter()


def canonical(T, n):
    d = gcd(n, *(x for row in T for x in row))
    n //= d
    V = list(range(7))

    def act(i, j, u):
        m = T[i][j] // d
        w = lambda a, b: u * (T[a][b] // d - m) % n
        order = [i, j] + sorted(
            (h for h in V if h not in [i, j]), key=lambda h: w(i, h)
        )
        return tuple(w(a, b) for a, b in combinations(order, 2))

    return n, min(act(i, j, u) for i, j in permutations(V, 2) for u in units(n))


def refine(a, b, sol, n, F0, G):
    p, V, roots, point = F0
    pts = [(0, 0), (1, 1), point(a, b)] + [point(i, j) for i, j, k in sol]
    E = {}
    for i, j in combinations(range(len(pts)), 2):
        x, y = pts[i]
        u, v = pts[j]
        assert x != u or y != v
        if y == v:
            continue
        t = roots.get((x - u) * pow(y - v, -1, p) % p)
        if t is not None:
            E[i, j] = E[j, i] = t

    def gp(group):
        for i in group:
            L = [E[i, j] for j in group if i != j]
            if len(L) != len(set(L)):
                return False
        return all(
            (E[i, j] + E[k, l] - E[i, k] - E[j, l]) % n != 0
            for i, j, k, l in combinations(group, 4)
        )

    def groups(part, can):
        if len(part) >= 4:
            yield part
        while can and len(part) + len(can) >= 4:
            x = can.pop()
            if gp([0, 1, 2] + part + [x + 3]):
                yield from groups(part + [x + 3], can & G[x])

    def RR(i, j, k):
        x, y = pts[i]
        u, v = pts[j]
        t = V[E[i, k] - E[j, k]]
        return -(x - u) * (y - v) * t * pow((t - 1) ** 2, -1, p) % p

    for Q in groups([], set(range(len(sol)))):
        grp = [0, 1, 2] + Q
        good = sum(
            len({RR(*T) for T in combinations(W, 3)}) == 10
            for W in combinations(grp, 5)
        )
        assert len(grp) == 7
        if not good:
            representatives[
                canonical([[E[i, j] if i != j else 0 for j in grp] for i in grp], n)
            ] += 1
        yield len(grp), good


def verify():
    representatives.clear()
    C = Counter()
    R = Counter()
    for idx, (a, b, n, h) in enumerate(genbases()):
        pack = candidates(a, b, n, h)
        x, y, sol, mod, (p, V, roots, point) = pack
        # sanity: all three rays actually concur
        z, w = point(x, y)
        for i, j, k in sol:
            u, v = point(i, j)
            assert (z - u - V[k] * (w - v)) % p == 0
        G = finitegraph(*pack)
        m = len(maxclique(G))
        C[m] += 1
        if m >= 4:
            counts = Counter(refine(*pack, G))
            R += counts
            print((a, b, n), len(sol), m, counts, flush=True)
    print(sorted(C.items()), sorted(R.items()))
    assert sum(C.values()) == 12201 and R[7, 0] == 117
    assert len(representatives) == 5
    for (n, arr), m in sorted(representatives.items()):
        assert n == 30
        print(m, n, arr, exact(arr))


def exact(arr):
    # Independent cyclotomic check on the five final matrices.
    # Represent Z[zeta_30] in the power basis 0,...,7.
    def reduce(p):
        p = list(p)
        for k in range(len(p) - 1, 7, -1):
            for t, c in [(0, 1), (1, 1), (3, -1), (4, -1), (5, -1), (7, 1)]:
                p[k - 8 + t] -= p[k] * c
        return tuple(p[:8])

    def mul(x, y):
        p = [0] * 15
        for i, u in enumerate(x):
            for j, v in enumerate(y):
                p[i + j] += u * v
        return reduce(p)

    def prod(*f):
        val = one
        for t in f:
            val = mul(val, t)
        return val

    roots = [reduce([int(i == j) for i in range(30)]) for j in range(30)]
    zero = (0,) * 8
    one = roots[0]
    assert len(set(roots)) == 30 and mul(roots[29], roots[1]) == one
    E = dict(zip(combinations(range(7), 2), arr))

    def h(i, j):
        return roots[E[min(i, j), max(i, j)]]

    # points are projective (z, zbar, denominator).
    pts = [(zero, zero, one), (one, one, one)]
    for k in range(2, 7):
        u, v = h(0, k), h(1, k)
        w = sub(v, one)
        assert u != v
        pts.append((mul(u, w), w, sub(v, u)))

    def diff(i, j, t):
        return sub(mul(pts[i][t], pts[j][2]), mul(pts[j][t], pts[i][2]))

    for i, j in E:
        assert diff(i, j, 1) != zero and diff(i, j, 0) == mul(h(i, j), diff(i, j, 1))
    for i in range(7):
        assert len({h(i, j) for j in range(7) if j != i}) == 6
    for i, j, k, l in combinations(range(7), 4):
        assert mul(h(i, j), h(k, l)) != mul(h(i, k), h(j, l))

    def radius(i, j, k):
        a, b = h(i, k), h(j, k)
        num = prod(diff(i, j, 0), diff(i, j, 1), a, b)
        g = prod(sub(a, b), pts[i][2], pts[j][2])
        assert g != zero
        return num, mul(g, g)  # minus R^2

    radii = {T: radius(*T) for T in combinations(range(7), 3)}

    def good(W):
        return all(
            mul(a, d) != mul(b, c)
            for (a, b), (c, d) in combinations(
                (radii[t] for t in combinations(W, 3)), 2
            )
        )

    assert not any(good(W) for W in combinations(range(7), 5))
    return sum(good(W) for W in combinations(range(7), 4))


def run():
    assert len(C) == 648 and len(D) == 5760 and len(S) == 12
    assert set(lin2(c) for c in C if not det(c)) == iso
    assert all((2 * x) % 1 == 0 for f in S for W in f for x in W)
    assert max(abs(u) + abs(v) for f in S for u, v, c in f[:2]) <= 3
    assert all((c[0][1], c[1][1]) != (0, 0) for c in D)
    assert max(abs(t) for c in D for k, t in c) <= 6
    assert max(abs(a * y - b * x) for a, b, c in lines for x, y, z in lines) <= 15
    assert len(forms) == 30 and len(H) == 5
    assert max(abs(q[1]) for h in forms for r in forms[h] for q in r) <= 16
    assert max(abs(q[1]) for h in forms for q in map(form, words(h)[:2])) <= 8
    assert len(M) == 1018 and 24 * max(lcm(12, j) for j in spor) <= 10080
    print(
        "charts, affine maps, lines, orbits, exceptional orders",
        len(C),
        len(D),
        len(S),
        len(forms),
        len(H),
        len(M),
    )
    assert not fallback()
    for h in H:
        L, G = graph(h)
        size = len(maxclique(G))
        assert size <= 3
        print("clique bound", size)
    verify()


if __name__ == "__main__":
    run()
