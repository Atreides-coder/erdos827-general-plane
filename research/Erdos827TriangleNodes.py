"""Self-intersections of the 66 nonconstant triangle projections.
Use after Erdos827TriangleLink.py. Exact rational and finite-field checks.
"""

from pathlib import Path
from collections import Counter
from functools import lru_cache
import Erdos827RightSections as m
import Erdos827RightCheck as r
from flint import fmpq_poly as Q, fmpz_poly as Z, nmod_poly as M, fmpz

F = dict(
    x.split()
    for x in Path(__file__)
    .with_name("Erdos827TriangleImages.txt")
    .read_text()
    .splitlines()
)


def readable(k):
    """Sturm test for a unit root, after u + 1/u substitution."""
    if k != k[::-1]:
        return False
    assert len(k) % 2 == 1
    a = Q([0, 1])
    b = Q([2])
    c = Q([k[len(k) // 2]])
    for d in k[len(k) // 2 + 1 :]:
        c += a * d
        a, b = a * Q([0, 1]) - b, a
    S = [c, c.derivative()]
    while S[-1].degree() > 0:
        S.append(-(S[-2] % S[-1]))

    def v(t):
        s = [y(t) > 0 for y in S if y(t)]
        return sum(x != y for x, y in zip(s, s[1:]))

    assert c(-2) and c(2) and S[-1]
    return v(-2) > v(2)


def proj(n):
    f = m.l.parse(F[n])

    def res(i):
        a = f.resultant(f.derivative(i), 0)
        return Z([int(a[0, j]) for j in range(int(a.degrees()[1]) + 1)])

    g = res(0).gcd(res(1))
    assert g
    return [
        (tuple(map(int, k)), e)
        for k, e in g.factor()[1]
        if k.degree() > 1 and readable(tuple(k))
    ]


@lru_cache(None)
def setup(name):
    n, T = m.nameid(name)
    _, N, v = m.P[n]
    a, b = m.s.equations(N, v, False, 5)
    i, j, k = T
    c, d = m.l.fraction(v, i, j, k)
    e, f = m.l.fraction(v, j, i, k)
    return a, b, c, d, e, f


def lift(name, t, u, p):
    """Modular fiber. Check the Jacobian of the 01 chart with u fixed."""
    a, b, c, d, e, f = setup(name)
    out = m.l.run(f"""option(redSB);LIB "elim.lib";
 ring r={p},(w,x0,x1,x2,x3),dp;
 ideal A={a};ideal B={b};poly T=({c})-{t}*({d});poly U=({e})-{u}*({f});
 ideal h=std(A+ideal(T,U));
 int j;poly q;
 for(j=1;j<=size(B);j++){{
 if(h[1]==1){{break;}}
 q=reduce(B[j],h);if(q==0){{h=ideal(1);break;}}
 if(deg(q)>0 && vdim(std(h+ideal(q)))!=0){{h=std(sat(h,ideal(q)));}}
 }}
 h=std(h);vdim(h);
 if(vdim(h)>0){{
 ideal I=A[1],A[2],A[3],A[4],U;
 vdim(std(h+ideal(det(jacob(I)))));
 ring m={p},(w,x0,x1,x2,x3),lp;ideal J=fglm(r,h);string(J);
 }}
 """)
    return out.splitlines()


def points(name, w, p, target_t, target_u):
    n, T = m.nameid(name)
    rows = w.split(",")
    assert len(rows) == 5
    (j,) = [j for j in range(4) if "^2" in rows[3 - j]]
    h = M([0, 1], p)
    f = m.ev(rows[3 - j], **{f"x{j}": h})
    assert f.degree() == 2
    roots = f.roots()
    if len(roots) != 2:
        return
    ans = []
    for x, _ in roots:
        x = M([int(x)], p)
        X = []
        for i, row in enumerate(rows[:4][::-1]):
            if i == j:
                X.append(x)
                continue

            def ev(t):
                return m.ev(row, **{f"x{i}": h * 0 + t, f"x{j}": x})

            assert ev(1) - ev(0) == 1
            X.append(-ev(0))
        assert rows[-1] == ("w+1" if m.P[n][1] == 2 else "w-1")
        # Re-evaluate the complete equations and inequations at both listed roots.
        a, b, c, d, e, fraction = setup(name)
        subs = {
            "w": M([1 if m.P[n][1] == 1 else -1], p),
            **{f"x{i}": z for i, z in enumerate(X)},
        }

        def value(row):
            import re

            assert re.fullmatch("[0-9wx+*^()-]+", row)
            return eval(row.replace("^", "**"), dict(__builtins__={}, **subs))

        assert not any(value(row) for row in a.split(","))
        assert all(value(row) for row in b.split(","))
        assert (
            value(c) == value(d) * target_t and value(e) == value(fraction) * target_u
        )
        ans.append([tuple(z[0] for z in q) for q in m.prep(n, T, 1, X, h)])
    assert ans[0][:3] == ans[1][:3]
    return ans[0] + ans[1][3:]


def solve(n, k, start=1000003):
    f = m.l.parse(F[n])
    d = int(f.degrees()[0])

    def ev(g, v, p):
        return M(
            [
                sum(
                    int(g[i, j]) * pow(int(v), j, p)
                    for j in range(int(g.degrees()[1]) + 1)
                )
                % p
                for i in range(d + 1)
            ],
            p,
        )

    for p in range(start, start + 10000, 2):
        if not fmpz(p).is_prime():
            continue
        for u, e in sorted(M(list(k), p).roots(), key=lambda x: int(x[0])):
            if e != 1:
                continue
            t = ev(f, u, p)
            if t.degree() != d:
                continue
            g = t.gcd(t.derivative()).gcd(ev(f.derivative(1), u, p))
            if not g.degree():
                return "empty", p, u
            if g.degree() != 1:
                continue
            a = -g[0]
            u = int(u)
            assert g(a) == 0
            if not t.derivative().derivative()(a):
                continue
            a = int(a)
            if (
                not a
                * u
                * (a - 1)
                * (u - 1)
                * (a - u)
                * (a + 1)
                * (u + 1)
                * (a + u)
                * (a - u * u)
                * (a * a - u)
                * (a * u - 1)
                % p
            ):
                continue
            q = lift(n, a, u, p)
            if q[:2] != ["2", "0"]:
                return "dim", q[:2]
            Z = points(n, q[2], p, a, u)
            if Z is None:
                continue
            ok = [all(W) for W in r.mix(Z)]
            if any(ok):
                return "win", p, a, u, ok.index(True)
            if any(r.geom(Z)):
                return "geom", p, r.geom(Z)
            return "cover", p, a, u, r.cover(Z, p, False)
    return "exception"


def field(K, f):
    K = Q(list(K))

    def trim(a):
        while a and not a[-1]:
            a.pop()
        return a

    def inv(a):
        g, b, c = a.xgcd(K)
        assert g == 1
        return b

    def gcd(a, b):
        while b:
            v = inv(b[-1])
            while len(a) >= len(b):
                c = a[-1] * v % K
                for j, q in enumerate(b):
                    a[j - len(b)] = (a[j - len(b)] - c * q) % K
                trim(a)
            a, b = b, a
        return a

    def L(f):
        d, e = map(int, f.degrees())
        return [Q([int(f[i, j]) for j in range(e + 1)]) % K for i in range(d + 1)]

    H = gcd(gcd(trim(L(f)), trim(L(f.derivative(0)))), trim(L(f.derivative(1))))
    assert len(H) == 2
    return -H[0] * inv(H[1]) % K


def string(v):
    return (
        "("
        + "+".join("(" + str(c) + ")*u^" + str(i) for i, c in enumerate(v) if c)
        + ")"
    )


def exact(n, k):
    t = field(k, m.l.parse(F[n]))
    a, b, c, d, e, f = setup(n)
    out = m.l.run(f"""option(redSB);LIB "elim.lib";
 ring r=(0,u),(w,x0,x1,x2,x3),dp;minpoly={string(k)};
 ideal A={a};ideal B={b};poly T=({c})-{string(t)}*({d});poly U=({e})-u*({f});
 ideal h=std(A+ideal(T,U));
 int j;poly q;
 for(j=1;j<=size(B);j++){{
 if(h[1]==1){{break;}}
 q=reduce(B[j],h);if(q==0){{h=ideal(1);break;}}
 if(deg(q)>0 && vdim(std(h+ideal(q)))!=0){{h=std(sat(h,ideal(q)));}}
 }}
 h=std(h);vdim(h);string(h);
 """)
    return out, t


def ratio(n, k, out):
    N, T = m.nameid(n)
    _, _, v = m.P[N]
    assert out.splitlines()[0] == "2"
    L = out.splitlines()[1]
    I = (
        (0, 1, 4)
        if n in ("3013", "3123", "9024", "9124")
        else ((0, 2, 3) if n == "6014" else (0, 1, 3))
    )
    i, j, a = I
    d = sorted(set(range(5)) - set(T))[a - 3]
    A, B = m.l.fraction(v, d, T[i], T[j])
    code = f"""ring r=(0,u),(w,x0,x1,x2,x3,y),lp;minpoly={string(k)};
 ideal h={L};
 ideal H=std(h+ideal(y*({B})-({A})));
 vdim(H);deg(reduce(y,H));
 """
    x = m.l.run(code)
    return I, x.splitlines()


@lru_cache(None)
def oriented():
    from itertools import permutations

    images = {
        m.l.transform(m.l.parse(f), p)
        for n, f in F.items()
        if n not in ("2034", "7014", "8024")
        for p in permutations(range(3))
    }
    assert len(images) == 393
    return images


def unique_image(n, p, t, u):
    own = m.l.transform(m.l.parse(F[n]), (0, 1, 2))
    power = [[pow(x, i, p) for i in range(128)] for x in (t, u)]
    return all(
        sum(power[0][i] * power[1][j] * c for i, j, c in h) % p
        for h in oriented()
        if h != own
    )


def separate(n, k, v):
    # A simple place of K. Here the singular value t=v(u) is already known.
    for p in range(1000003, 1010000, 2):
        if not fmpz(p).is_prime() or not int(v.denom()) % p:
            continue
        for u, d in sorted(M(list(k), p).roots(), key=lambda z: int(z[0])):
            if d != 1:
                continue
            t = int(M(list(map(int, v.numer())), p)(u) / int(v.denom()))
            if unique_image(n, p, t, int(u)):
                return p, t, int(u)
    raise AssertionError(n)


def main():
    stats = Counter()
    for n in F:
        if n in ("2034", "7014", "8024"):
            continue
        stats["projection"] += 1
        for k, e in proj(n):
            print(n, len(k) - 1, k[:2], end=" ", flush=True)
            if k == (1, 0, 1):
                v = field(k, m.l.parse(F[n]))
                assert v in [Q([1]), Q([0, 1])]
                print("degenerate t =", v)
                stats["degenerate"] += 1
            elif n in ("3013", "3123", "4013", "4134", "6014", "9024", "9124") or (
                n == "10012" and len(k) == 9
            ):
                base, v = exact(n, k)
                I, out = ratio(n, k, base)
                assert out == ["2", "0"]
                print("circle", I, *separate(n, k, v))
                stats["circle"] += 1
            else:
                cert = solve(n, k)
                assert cert[0] == "win", cert
                alt = solve(n, k, 1200001)
                for item in (cert, alt):
                    assert item[0] == "win" and unique_image(n, *item[1:4])
                print(*cert, *alt)
                stats["win"] += 1
    print(stats)
    assert stats == {"projection": 66, "degenerate": 4, "circle": 9, "win": 45}


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("assertions required")
    main()
