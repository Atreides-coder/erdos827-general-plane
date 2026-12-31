"""Generate the one-step witness switching obstruction on a 5-arm star."""

from itertools import combinations as C
from pathlib import Path
import argparse
from Erdos827Dispersed import fanos


class IDPool:
    def __init__(self):
        self.data = {}

    def id(self, label):
        return self.data.setdefault(label, len(self.data) + 1)


def make(m=5):
    p = IDPool()
    cls = []

    def add(*a):
        cls.append(a)

    def trans(a, b, c):
        add(-a, -b, c)
        add(-a, -c, b)
        add(-b, -c, a)

    def g(i, a, b):
        return p.id(("g", i % 7, min(a, b), max(a, b)))

    def s(i, j):
        return p.id(("s", min(i % 7, j % 7), max(i % 7, j % 7)))

    def e(a, b):
        return p.id(("e", min(a, b), max(a, b)))

    # All tables use the same midpoints and direction partitions.
    for i, j, k in C(range(6), 3):
        trans(s(i, j), s(i, k), s(j, k))
    for i in range(6):
        Q = [j for j in range(7 + m) if j % 7 != i]
        for a, b, c in C(Q, 3):
            trans(g(i, a, b), g(i, b, c), g(i, c, a))
    for x, y in C(range(6), 2):
        if x < m:
            add(-s(x, y), g(y, x, x + 7))
        if y < m:
            add(-s(x, y), g(x, y, y + 7))
        for u in range(7 + m):
            if u % 7 in (x, y):
                continue
            if y < m:
                add(-g(x, y, u), -g(y, x, u), -g(x, y + 7, u), s(x, y))
                add(-g(x, y, u), -g(y, x, u), -g(y, x + 7, u), s(x, y))
    seen = set()
    # Table 0 and the five tables with a single flipped label.
    for B in range(0, m + 1):
        V = sorted(i + 7 if i + 1 == B else i for i in range(7))
        T = list(C(V, 3))

        for ff in fanos:
            f = [tuple(a + 7 if a + 1 == B else a for a in t) for t in ff]
            for L in f:
                x, y, z = L
                if 6 in L:
                    continue
                neg = [-s(x, y), -s(x, z), -g(x, y, z)]
                for U in f:
                    if U == L:
                        continue
                    (i,) = set(U) & set(L)
                    u, v = sorted(set(U) - set(L))
                    neg.append(-g(i, u, v))
                add(*neg)
        for x in V:
            if x == 6:
                continue
            q = [a for a in V if a != x]
            add(*(-g(x, q[0], a) for a in q[1:]))
        for x, y in C([a for a in V if a != 6], 2):
            for U in C(V, 4):
                neg = []
                for i in (x, y):
                    q = [a for a in U if a != i]
                    neg.extend(-g(i, q[0], a) for a in q[1:])
                add(*neg, s(x, y))
                add(*neg, g(x, y, next(a for a in U if a not in (x, y))))
            for z in V:
                if z not in (x, y):
                    add(-s(x, y), -g(x, y, z), g(y, x, z))
                    add(-s(x, y), -g(y, x, z), g(x, y, z))
            for u, v in C([a for a in V if a not in (x, y)], 2):
                # If two images coincide, keep the possible antipodal pair.
                ap = p.id(("ap", x % 7, u, v))
                bp = p.id(("ap", y % 7, u, v))
                add(-s(x, y), -g(x, u, v), -g(y, u, v), g(x, y, u), ap)
                add(-s(x, y), -ap, bp)
                add(-s(x, y), ap, -bp)
                add(-ap, g(x, u, v))
                add(-bp, g(y, u, v))
                add(-ap, -g(x, y, u))
                add(-bp, -g(y, x, u))
                for a in (x, y):
                    for z in (u, v):
                        if z != 6:
                            add(-p.id(("ap", a % 7, u, v)), -s(z, a))
                for z in V:
                    if z not in (x, y, u, v):
                        add(-ap, -p.id(("ap", x % 7, min(u, z), max(u, z))))
                        add(-ap, -p.id(("ap", x % 7, min(v, z), max(v, z))))
        # A separate choice for each window and each active member.
        for a, b in C(T, 2):
            if len(set(a + b)) == 4:
                add(-e(a, b))
        for a, b, c in C(T, 3):
            if sum(len(set(x + y)) == 4 for x, y in C([a, b, c], 2)) < 2:
                trans(e(a, b), e(b, c), e(a, c))
        for w in C(V, 5):
            if w in seen:
                continue
            seen.add(w)
            for x in w:
                if x == 6:
                    continue
                opt = []
                for a, b in C(C(w, 3), 2):
                    if len(set(a + b)) != 5:
                        continue
                    v = p.id(("v", a, b, x))
                    add(-v, e(a, b))
                    opt.append(v)
                    for t in (a, b):
                        if x in t:
                            add(-v, g(x, *(u for u in t if u != x)))
                add(*opt)
        # Equality paths along three sides imply the fourth side.
        if B:
            x = B - 1
            for a, b in C(C(range(7), 3), 2):
                if x not in a + b:
                    continue

                def f(t):
                    return tuple(sorted(i + 7 if i == x else i for i in t))

                neg = [-g(x, *(j for j in t if j != x)) for t in [a, b] if x in t]
                add(*neg, -e(a, b), e(f(a), f(b)))
                add(*neg, e(a, b), -e(f(a), f(b)))
                for i in range(len(neg)):
                    add(-e(a, b), -e(f(a), f(b)), *neg[:i], *neg[i + 1 :], -neg[i])
    # Among the first five pairs, relabel equal midpoints in decreasing blocks.
    choices = []

    def parts(n, hi):
        if not n:
            yield []
            return
        for i in range(min(hi, n), 0, -1):
            for rest in parts(n - i, i):
                yield [i] + rest

    for part in parts(m, m):
        flag = p.id(("part", tuple(part)))
        choices.append(flag)
        order = [i for i, a in enumerate(part) for _ in range(a)]
        for x, y in C(range(m), 2):
            add(-flag, s(x, y) if order[x] == order[y] else -s(x, y))
    add(*choices)
    return cls, p


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("folder", type=Path)
    parser.add_argument("--solve", action="store_true")
    args = parser.parse_args()
    args.folder.mkdir(parents=True, exist_ok=True)
    cls, p = make()
    print("CNF", len(p.data), len(cls), flush=True)
    with open(args.folder / "change.cnf", "w") as out:
        print("p cnf", len(p.data), len(cls), file=out)
        for row in cls:
            print(*row, 0, file=out)
    if args.solve:
        from pysat.solvers import Solver

        with Solver(name="g4", bootstrap_with=cls, with_proof=True) as so:
            if so.solve():
                raise RuntimeError("SAT")
            with open(args.folder / "change.rup", "w") as out:
                for line in so.get_proof():
                    if not line.startswith("d"):
                        print(line, file=out)
            print("Conflicts", so.accum_stats()["conflicts"])


if __name__ == "__main__":
    main()
