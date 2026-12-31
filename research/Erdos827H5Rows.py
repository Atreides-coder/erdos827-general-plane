"""A necessary polynomial identity for rank-three H5 cores in a rank-four set.
Verify non-identity on the four-parameter ambient space, not on a rank-three locus.
Run normally and with --second. Python-flint 0.9.0.
"""

from Erdos827H5Circles import PP, build, data, lab, p, prod

if not __debug__:
    raise SystemExit("Enable assertions")


def probe(B, x, y):
    V, rows, q, _, _, _, _, _ = build(B, x, y)

    def read(T, d):
        u = [0] * (max(g.degrees()[1] for g in V[T]) + 1)

        def poly(g):
            v = u.copy()
            for (i, j), w in g.to_dict().items():
                v[j] += int(w) * pow(d, i, p)
            return PP(v, p)

        return prod(poly(g) for g in V[T])

    def row(W):
        T = tuple(sorted(q.index(k) for k in W))
        for f, (P, Q, g) in zip(V[T], rows[T], strict=True):
            P, Q = set(P), set(Q)
            for w, pair in [(5, (2, 3)), (6, lab[y // 2][:2])]:
                init = g.degrees()[w - 5]
                for start in pair:
                    e = q.index(start)
                    init -= (
                        int(e in P | Q and (w in P & Q or e in P & Q))
                        if len(P | Q) == 4
                        else 2 * sum({w, e} <= r for r in [P, Q])
                    )
                assert f.degrees()[w - 5] == init
        return T, tuple(sum(g.degrees()[j] for g in V[T]) for j in (0, 1))

    I, a = row([0, 1, 2])
    J, b = row([2, 3, 4])
    assert a == (98, 126 if y // 2 == 3 else 98) and b == (70, 70)
    for i in range(3):
        u = read(I, i)
        v = read(J, i)
        assert u.degree() == a[1] and v.degree() == b[1] and u.gcd(v).degree() == 0


if __name__ == "__main__":
    B = data()
    for i in (0, 1):
        for j in range(2, 10):
            probe(B, i, j)
    print(p, "16 circle assignments, 3 values each, 48 nonzero resultants")
