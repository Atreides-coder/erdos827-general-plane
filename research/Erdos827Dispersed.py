"""Generate the clauses and checkable RUP traces for the seven-slot bounds.
Verify saved traces without any SAT packages: sh Erdos827Dispersed.sh
Regenerate with python-sat: pass --solve DIRECTORY to this program.
"""

from itertools import combinations as choose, permutations
from pathlib import Path
import argparse

V = range(7)
T = list(choose(V, 3))
W = list(choose(V, 5))


def packing(n, domain=T):
    if n == 0:
        yield ()
        return
    for j, t in enumerate(domain):
        if len(domain) - j < n:
            break
        for rest in packing(
            n - 1, [u for u in domain[j + 1 :] if len(set(t) & set(u)) < 2]
        ):
            yield (t,) + rest


fanos = list(packing(7))
assert len(fanos) == 30
cases = [(f"single{k}", k, (), k + 2) for k in (2, 3, 4)]
cases.append(("sixteen", 6, (), 6))
for marks in ("", "0123", "0126", "0123-0124", "0123-0126", "0126-0136"):
    cases.append(
        (
            "leaves" + (marks or "0"),
            6,
            tuple(set(map(int, w)) for w in marks.split("-") if w),
            None,
        )
    )


def formula(k, marks, cap):
    active = range(k)
    ids = {}
    clauses = []

    def var(*args):
        return ids.setdefault(args, len(ids) + 1)

    def add(*lits):
        clauses.append(lits)

    def trans(a, b, c):
        add(-a, -b, c)
        add(-a, -c, b)
        add(-b, -c, a)

    def G(x, u, v):
        return var("dir", x, min(u, v), max(u, v))

    def S(x, y):
        return var("center", min(x, y), max(x, y))

    def E(a, b):
        return var("equal", min(a, b), max(a, b))

    def forbidden(a, b):
        U = set(a + b)
        return len(U) == 4 and U not in marks

    # The direction classes around each substituted label.
    for x in active:
        q = [a for a in V if a != x]
        for a, b, c in choose(q, 3):
            trans(G(x, a, b), G(x, b, c), G(x, c, a))
        if not marks or any(x in D for D in marks):
            add(*(-G(x, q[0], a) for a in q[1:]))
    for x, y in choose(active, 2):
        for U in choose(V, 4):
            if set(U) in marks:
                continue
            neg = []
            for i in (x, y):
                q = [a for a in U if a != i]
                neg.extend(-G(i, q[0], a) for a in q[1:])
            add(*neg, S(x, y))
            add(*neg, G(x, y, next(a for a in U if a not in (x, y))))
        for z in V:
            if z in (x, y):
                continue
            add(-S(x, y), -G(x, y, z), G(y, x, z))
            add(-S(x, y), -G(y, x, z), G(x, y, z))
    for x, y, z in choose(active, 3):
        trans(S(x, y), S(x, z), S(y, z))

    # If the seven lines are collinear triples after squaring, all
    # seven images lie on one line. No color hypothesis is used here.
    if cap is None:
        for f in fanos:
            for L in f:
                x, y, z = L
                if z >= k:
                    continue
                neg = [-S(x, y), -S(x, z), -G(x, y, z)]
                for U in f:
                    if U == L:
                        continue
                    (i,) = set(U) & set(L)
                    u, v = sorted(set(U) - set(L))
                    neg.append(-G(i, u, v))
                for u in V:
                    if u not in L:
                        add(*neg, G(x, y, u))

    for a, b in choose(T, 2):
        if forbidden(a, b):
            add(-E(a, b))
    for a, b, c in choose(T, 3):
        if sum(forbidden(t, u) for t, u in choose((a, b, c), 2)) < 2:
            trans(E(a, b), E(b, c), E(a, c))
    if cap is not None:
        assert not marks
        for cls in packing(cap + 1):
            add(*(-E(cls[0], t) for t in cls[1:]))

    missing = []
    for w in W:
        opts = []
        if cap is None or k == 6:
            missing.append(var("miss", w))
            opts.append(missing[-1])
        if not any(D <= set(w) for D in marks):
            for a, b in choose(choose(w, 3), 2):
                if len(set(a + b)) != 5:
                    continue
                v = var("select", a, b)
                opts.append(v)
                add(-v, E(a, b))
                for t in (a, b):
                    roles = [
                        x
                        for x in t
                        if x < k and (cap is not None or not (x in a and x in b))
                    ]
                    for x in roles:
                        add(-v, G(x, *(u for u in t if u != x)))
                    if cap is None and len(roles) == 2:
                        add(-v, S(*roles))
        add(*opts)
    if missing and cap == 6:
        # After permuting the six active positions, the complements of the
        # five possibly unused windows are one of these five-edge graphs.
        unused = set(choose(list(choose(V, 2)), 5))
        flags = []
        while unused:
            edges = min(unused)
            flag = var("orbit", edges)
            flags.append(flag)
            for bit, w in zip(missing, W):
                if tuple(sorted(set(V) - set(w))) not in edges:
                    add(-flag, -bit)
            for seq in permutations(range(6)):
                perm = seq + (6,)
                unused.discard(
                    tuple(sorted(tuple(sorted((perm[a], perm[b]))) for a, b in edges))
                )
        add(*flags)
    elif missing:
        # Prefix counter. If >=j of the first i bits are set, count(i,j) holds.
        def count(i, j):
            return var("prefix", i, j)

        for i, bit in enumerate(missing, 1):
            add(-bit, count(i, 1))
            for j in range(1, min(i, 7)):
                add(-count(i - 1, j), count(i, j))
                if j < 6:
                    add(-bit, -count(i - 1, j), count(i, j + 1))
        add(-count(len(missing), 6))
    return len(ids), clauses


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("folder", type=Path)
    parser.add_argument("--solve", action="store_true")
    args = parser.parse_args()
    args.folder.mkdir(exist_ok=True)
    for name, k, M, cap in cases:
        n, F = formula(k, M, cap)
        with open(args.folder / (name + ".cnf"), "w") as out:
            print("p cnf", n, len(F), file=out)
            for clause in F:
                print(*clause, 0, file=out)
        print(name, n, len(F), end=" ", flush=True)
        if args.solve:
            from pysat.solvers import Solver

            with Solver(name="g4", with_proof=True, bootstrap_with=F) as s:
                if s.solve():
                    raise RuntimeError("SAT " + name)
                proof = [line for line in s.get_proof() if not line.startswith("d")]
                assert proof[-1] == "0"
                with open(args.folder / (name + ".rup"), "w") as out:
                    print(*proof, sep="\n", file=out)
                print("RUP", len(proof), flush=True)
        else:
            print("CNF")


if __name__ == "__main__":
    main()
