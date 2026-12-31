"""Right shared triangle. Recompute all sections over Q using Singular."""

import re
from collections import defaultdict
from flint import fmpz_poly as Z, nmod_poly as M
import Erdos827TriangleLink as l, Erdos827SixOverlap as s
from pathlib import Path

P = dict(enumerate(l.data()))


def sweep():
    for n in [2, 7, 3, 4, 6, 9, 5, 10]:
        table, N, v = P[n]

        G = (base / f"base{n}").read_text().strip()
        _, b = s.equations(N, v, False, 5)
        for T in l.reps(table):
            for i in T:
                j, k = sorted(set(T) - {i})
                if (n, i, j, k) in [(2, 0, 3, 4), (7, 0, 1, 4)]:
                    continue
                name = f"{n}{i}{j}{k}"
                a, z = l.fraction(v, i, j, k)
                c, d = l.fraction(v, j, i, k)
                code = f"""LIB "elim.lib";option(redSB);ring r=0,(w,x0,x1,x2,x3),dp;
ideal B={b};ideal A={G};
ideal H=std(A+ideal(({a})+({z})));int t;poly q;
for(t=1;t<=size(B);t++){{
 if(H[1]==1){{break;}}
 q=reduce(B[t],H);
 if(q==0){{H=ideal(1);break;}}
 if(deg(q)>0 && vdim(std(H+ideal(q)))!=0){{H=std(sat(H,ideal(q)));}}
}}
int D=vdim(std(H));D;
if(D>0){{
 ring l=0,(w,x0,x1,x2,x3,u),dp;
 ideal I=std(imap(r,H)+ideal(({c})-u*({d})));
 ring m=0,(w,x0,x1,x2,x3,u),lp;
 ideal J=fglm(l,I);
 size(J);string(J);
}}
"""

                out = l.run(code)
                (base / "units" / name).write_text(out)

                assert int(out.splitlines()[0]) >= 0
    assert len(list((base / "units").iterdir())) == 202
    print(
        "right sections",
        202,
        "empty",
        sum(p.read_text().strip() == "0" for p in (base / "units").iterdir()),
        flush=True,
    )


def create():
    global base
    import tempfile

    base = Path(tempfile.mkdtemp(prefix="right827-"))
    (base / "units").mkdir()
    print(base, flush=True)
    for n in [2, 7, 3, 4, 6, 9, 5, 10]:
        table, N, v = P[n]
        G = l.base(n, N, v)[0]
        (base / f"base{n}").write_text(G)
        if n not in [2, 7]:
            continue
        code = l.graph(G, v, (0, 3, 4) if n == 2 else (0, 1, 4))
        out = l.run(code + l.RIGHT).splitlines()
        assert out[:3] == ["5", "6", "t+1"] and out[7:] == ["w+1"]
        rows = out[3:7]
        assert l.run(
            code + "ideal L=" + ",".join(rows) + "; reduce(L,h);"
        ).splitlines() == [f"_[{i}]=0" for i in range(1, 5)]
        (base / f"ff{n}").write_text("\n".join(rows))
    sweep()


def ev(s, **args):
    assert re.fullmatch("[0-9ux()+*^-]+", s)
    return eval(s.replace("^", "**"), dict(__builtins__={}, **args))


def nameid(name):
    return int(name[:-3]), tuple(map(int, name[-3:]))


def inputs():
    allp = defaultdict(list)
    for a in sorted((base / "units").iterdir()):
        text = a.read_text().strip()
        if text == "0":
            continue
        d, k, items = text.splitlines()
        n, t = nameid(a.name)
        f, *L = items.split(",")
        assert len(L) == 5 and L[-1] == "w" + ("-1" if P[n][1] == 1 else "+1")
        f = ev(f, u=Z([0, 1]))
        if f.degree() != int(d):
            assert (a.name, tuple(map(int, f))) in [
                ("3314", (1, -6, -49, -148, -49, -6, 1)),
                ("7301", (1, 0, -10, 0, 1)),
            ]
            continue
        for i, row in enumerate(L[:-1]):
            assert re.fullmatch("(?:[0-9]+[*])?x" + str(3 - i) + "[+-][0-9u+*^-]+", row)
        for g, m in f.factor()[1]:
            assert m == 1
            for sign in (1, -1):
                G = g(Z([0, sign]))
                if G.leading_coefficient() < 0:
                    G = -G
                allp[tuple(map(int, G))].append((a.name, sign, L[:-1]))
    return allp


def prep(n, T, sign, args, F):
    p = F.modulus()
    def inv(a):
        g, b, _ = a.xgcd(F)
        assert g == 1
        return b

    def z(i, j):
        b, e = P[n][2][l.pair(i, j)]
        h = M([(-1) ** b], p)
        for k, v in zip(e, args):
            h = h * pow(v if k >= 0 else inv(v), abs(k), F) % F
        return h

    def rel(i, j):
        return z(i, j) * inv(z(a, b)) % F

    a, b, c = T
    if sign < 0:
        b, c = c, b
    pts = [(M([], p), M([], p)), (M([1], p), M([1], p))]
    for d in [c] + sorted(set(range(5)) - set(T)):
        t, v = rel(a, d), rel(b, d)
        y = (1 - v) * inv(t - v) % F
        pts.append((t * y % F, y))
    return pts


def solve(name, sign, L, u, F):
    p = F.modulus()
    n, T = nameid(name)
    X = []
    for i, row in enumerate(L):

        def val(v):
            return ev(row, u=u * sign, **{"x" + str(3 - i): v})

        a = val(M([], p))
        d = val(M([1], p)) - a
        g, t, _ = d.xgcd(F)
        assert g == 1
        X.append(-t * a % F)
    X = X[::-1]
    return prep(n, T, sign, X, F)


def gen(name, sign, L, u):
    p = u.modulus()
    n, T = nameid(name)
    X = M([0, 1], p)
    F = ev(L[0], u=sign * u, x3=X)
    assert F.degree() > 0
    A = [X]
    for j, row in enumerate(L[1:]):
        assert re.findall("x[012]", row) == ["x" + str(2 - j)] and not re.search(
            r"x[012]\^", row
        )

        def val(v):
            return ev(row, u=u * sign, x3=X, **{"x" + str(2 - j): v})

        a = val(M([], p))
        d = val(M([1], p)) - a
        g, t, _ = d.xgcd(F)
        assert g == 1
        A.append(-t * a % F)
    return F, prep(n, T, sign, A[::-1], F)
