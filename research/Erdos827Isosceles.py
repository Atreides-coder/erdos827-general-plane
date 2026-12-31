"""All isosceles common triangles. Run after the right-triangle exclusion."""

from pathlib import Path
import re
import Erdos827RightSections as m
import Erdos827RightCheck as r
from flint import fmpq_poly as Q, fmpz_poly as Z
from collections import defaultdict, Counter
from tempfile import TemporaryDirectory

P, l, s = m.P, m.l, m.s


def sweep(base):
    for n in [2, 7, 3, 4, 6, 9, 5, 10]:
        table, N, v = P[n]

        G = l.base(n, N, v)[0]
        _, b = s.equations(N, v, False, 5)
        for T in l.reps(table):
            for i in T:
                j, k = sorted(set(T) - {i})
                name = f"{n}{i}{j}{k}"
                a, z = l.fraction(v, i, j, k)
                c, d = l.fraction(v, j, i, k)
                code = f"""LIB "elim.lib";option(redSB);ring r=0,(w,x0,x1,x2,x3),dp;
ideal B={b};ideal A={G};
ideal H=std(A+ideal(({a})*({d})^2-({z})*({c})^2));int t;poly q;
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
    assert len(list((base / "units").iterdir())) == 204
    print(
        "isosceles sections",
        204,
        "empty",
        sum(p.read_text().strip() == "0" for p in (base / "units").iterdir()),
        flush=True,
    )


def groups(base):
    D = defaultdict(list)
    for a in sorted((base / "units").iterdir()):
        text = a.read_text().strip()
        if text == "0":
            continue
        d, k, items = text.splitlines()
        n, t = m.nameid(a.name)
        f, *L = items.split(",")
        f = m.ev(f, u=Z([0, 1]))
        assert len(L) == 5 and L[-1] == ("w+1" if m.P[n][1] == 2 else "w-1")
        assert f
        if a.name not in ["2034", "7014"]:
            assert int(d) == f.degree()
            for i, row in enumerate(L[:-1]):
                assert re.fullmatch(
                    "(?:[0-9]+[*])?x" + str(3 - i) + "[+-][0-9u+*^-]+", row
                )
        else:
            assert f == Z([1, 0, 1])
        for g, e in f.factor()[1]:
            assert e == 1
            D[tuple(map(int, g))].append((a.name, int(d), f.degree(), e, L))
    return D


def one(v, k, sgn):
    n, T = m.nameid(v[0])
    F = Q(list(k))
    u = Q([0, 1])
    X = []
    if sgn < 0:
        u = u.xgcd(F)[1]
    for i, row in enumerate(v[-1][:-1]):

        def ev(z):
            return m.ev(row, u=u, **{"x" + str(3 - i): Q([z])})

        X.append(-ev(0) / (ev(1) - ev(0))[0] % F)
    return r.old(n, T, sgn, X[::-1], F)


def verify(base):
    D = groups(base)
    print("factor multiplicities", Counter(len(v) for v in D.values()))
    assert len(D) == 173 and all(len(v) <= 2 for v in D.values())
    for k, v in D.items():
        if k == (1, 0, 1):
            assert {i[0] for i in v} == {"2034", "7014"}
            continue
        if len(v) == 1:
            continue
        a = one(v[0], k, 1)
        b = one(v[1], k, 1)
        assert a[:3] == b[:3]
        assert a[3:] == b[3:] or a[3:] == b[3:][::-1]
        print(k, [i[0] for i in v], "same unordered completion")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("assertions required")
    with TemporaryDirectory() as tmp:
        base = Path(tmp)
        (base / "units").mkdir()
        sweep(base)
        verify(base)
