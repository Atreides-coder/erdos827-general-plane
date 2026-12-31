"""Common four-set of two fully marked pentads, no radius of multiplicity >=4.

Independent of 13-point counts. Needs Singular and Python 3.10+.
Use --alternate to reverse the chosen order of shared vertices and change
the pivot used for every direction determinant.
"""

import argparse
import subprocess
from collections import Counter, defaultdict
from itertools import combinations, permutations, product
from pathlib import Path

import Erdos827SixOverlap as so


def tables():
    # The marked pentads omit 0 and 1. Choose the very same witness on
    # their common four-set. Additional witnesses need not be recorded.
    options = list(so.five_options(False))
    assert len(options) == 924

    def extend(i, t):
        B = sorted(set(range(6)) - {i})
        return {
            so.pair(i, j): so.pair(B[a], B[b]) for j, (a, b) in zip(B, t, strict=True)
        }

    H = [p for p in permutations(range(6)) if max(p[:2]) < 2]
    H0 = [p for p in H if p[0] == 0]

    def orbit(table, group):
        return min(
            tuple(
                sorted(
                    (so.pair(p[i], p[j]), so.pair(p[a], p[b]))
                    for (i, j), (a, b) in table.items()
                )
            )
            for p in group
        )

    by_side = defaultdict(list)
    for t in options:
        y = extend(1, t)
        by_side[y[0, 1]].append(y)
    seen = set()
    for v in options:
        x = extend(0, v)
        if orbit(x, H0) != tuple(sorted(x.items())):
            continue
        for y in by_side[x[0, 1]]:
            assert len(x | y) == 9
            if so.possible(x | y, 6):
                seen.add(orbit(x | y, H))
    return sorted(seen)


def rows(n, V, alt):
    # Generate polynomials in the Laurent parameters after dropping the
    # private-private direction. Each determinant uses just one pentad.
    k = len(V[0, 1][1])
    w = {1: "w-1", 2: "w+1", 4: "w^2+1"}[n]

    def z(i, j):
        return V[so.pair(i, j)]

    def mul(*terms):
        out = (0, (0,) * k)
        for term in terms:
            out = so.mul(n, out, term)
        return out

    def expression(terms):
        lo = tuple(map(min, zip(*(b for sign, (a, b) in terms))))
        return "".join(
            sign
            + "w^"
            + str(a)
            + "".join(f"*x{i}^{c - d}" for i, (c, d) in enumerate(zip(b, lo)) if c > d)
            for sign, (a, b) in terms
        ).lstrip("+")

    def diff(a, b):
        return expression([("+", a), ("-", b)])

    eq, neq = set(), {f"x{i}" for i in range(k)}
    for a in range(4):
        neq.add(diff(z(a, 4), z(a, 5)))
    for a, b in combinations(range(4), 2):
        neq.add(diff(mul(z(a, 4), z(b, 5)), mul(z(a, 5), z(b, 4))))
    for j in (4, 5):
        nodes = [0, 1, 2, 3, j]
        for i in nodes:
            for a, b in combinations(sorted(set(nodes) - {i}), 2):
                neq.add(diff(z(i, a), z(i, b)))
        for a, b, c, d in combinations(nodes, 4):
            if alt:
                a, c, d = d, a, c
            pairs = [
                mul(z(a, b), z(c, d)),
                mul(z(a, c), z(b, d)),
                mul(z(a, d), z(b, c)),
            ]
            neq.update(diff(x, y) for x, y in combinations(pairs, 2))
            terms = []
            for u, v in ((c, d), (d, c)):
                factors = [(z(a, u), z(u, v)), (z(a, b), z(b, u)), (z(a, v), z(b, v))]
                for bits in product((0, 1), repeat=3):
                    terms.append(
                        (
                            "+" if (sum(bits) + (u == d)) % 2 == 0 else "-",
                            mul(*(f[i] for f, i in zip(factors, bits))),
                        )
                    )
            eq.add(expression(terms))
    return ",".join([w] + sorted(eq)), ",".join(sorted(neq, key=lambda a: (len(a), a)))


def systems(alt):
    cases = tables()
    assert len(cases) == 676
    # Put the two private points last, so the fixed direction is shared.
    p = (4, 5, 3, 2, 1, 0) if alt else (4, 5, 0, 1, 2, 3)
    count = 0
    for T in cases:
        t = {so.pair(p[i], p[j]): so.pair(p[a], p[b]) for (i, j), (a, b) in T}
        if alt:
            t = dict(reversed(list(t.items())))
        for n, V in so.branches(t, 6):
            count += 1
            if so.forbidden(n, V, 6):
                continue
            _, v = V.pop((4, 5))
            j = next(i for i, t in enumerate(v) if t)
            assert abs(v[j]) == 1 and all(not x[j] for _, x in V.values())
            V = so.shorten({ij: (b, a[:j] + a[j + 1 :]) for ij, (b, a) in V.items()})
            yield n, V
    assert count == 1652
    print("label orbits", len(cases), "phase branches", count, flush=True)


HEADER = """
option(redSB);
ring r=0,(w,PARAMS),dp;
ideal A,B;
proc verify827(ideal a,ideal b,int no){
  ideal z=std(ideal(a[1]));
  ideal f=ideal(a[1]);int i,j,k; list F; poly q,y,o;
  for(i=2;i<=size(a);i++){
    q=reduce(a[i],z);
    if(q==0){continue;}
    F=factorize(q);
    for(j=2;j<=size(F[1]);j++){
      y=F[1][j];
      for(k=1;k<=size(b);k++){
        if(reduce(reduce(b[k],z),std(ideal(y)))==0){break;}
      }
      if(k<=size(b)){
        o=q/(y^F[2][j]);
        if(o*y^F[2][j]!=q){"bad division";}
        q=o;
      }
    }
    f=f,q;
  }
  f=std(f);
  for(i=1;i<=size(b);i++){
    if(f[1]==1){break;}
    y=reduce(b[i],f);
    if(y==0){f=ideal(1);break;}
    if(deg(y)>0){f=std(quotient(f,ideal(y)));}
  }
  if(f[1]==1){"proved "+string(no);}
  else{
    if(no!=665 && no!=677){"unexpected "+string(no);}
    setring r;
    ideal lastbasis=f;
    export(lastbasis);
  }
}
"""


def main(alt):
    jobs = defaultdict(list)
    stat = Counter()
    for i, (n, V) in enumerate(systems(alt)):
        d = len(V[0, 1][1])
        stat[n, d] += 1
        a, b = rows(n, V, alt)
        jobs[d].append((i, f"A={a};B={b};verify827(A,B,{i});"))
    print("survivors", stat, flush=True)
    assert stat == {(2, 4): 486, (1, 4): 228, (4, 4): 20, (1, 5): 2}
    for d in sorted(jobs, reverse=True):
        header = HEADER.replace("PARAMS", ",".join(f"x{j}" for j in range(d)))
        if d == 5:
            assert [i for i, _ in jobs[d]] == [665, 677]
            if alt:
                continue
            for i, row in jobs[d]:
                text = (
                    header
                    + row
                    + """
ring l=0,(w,x0,x1,x2,x3,x4),lp;
ideal sol=fglm(r,lastbasis);
string(sol);
quit;
"""
                )
                log = subprocess.check_output(
                    ["Singular", "-q"], input=text, text=True, stderr=subprocess.STDOUT
                ).splitlines()
                assert (
                    len(log) == 1
                    and log[0]
                    == Path(__file__)
                    .with_name(f"Erdos827Double{i}.txt")
                    .read_text()
                    .strip()
                ), log[:1]
                print("verified residual basis", i, flush=True)
            continue
        for i in range(0, len(jobs[d]), 40):
            batch = jobs[d][i : i + 40]
            text = header + "\n".join(row for _, row in batch) + "\nquit;\n"
            log = subprocess.check_output(
                ["Singular", "-q"], input=text, text=True, stderr=subprocess.STDOUT
            ).splitlines()
            bad = [x for x in log if not x.startswith("proved ")]
            print(d, i, len(batch), bad[:12], flush=True)
            assert log == [f"proved {j}" for j, _ in batch], bad[:12]
    print(
        "Verified 734 exclusions."
        if alt
        else "Verified 734 exclusions and two residual bases."
    )


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O")
    parser = argparse.ArgumentParser()
    parser.add_argument("--alternate", action="store_true")
    main(parser.parse_args().alternate)
