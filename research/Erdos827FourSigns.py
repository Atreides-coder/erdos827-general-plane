"""Four complete antipodal pairs on xy=1 at rank four.
Run in the Erdos827 working directory with PYTHONPATH=. and --second optionally.
"""

from itertools import combinations as sub
from itertools import product

from Erdos827GenericFive import (
    PP,
    c,
    cc,
    cross,
    diff,
    infinity,
    initial,
    norm,
    p,
    projection,
    rr,
    second,
    window,
)
from Erdos827MixedFive import fiber, field
from Erdos827TwoMarks import tangents

if not __debug__:
    raise SystemExit("Enable assertions")


def H(t):
    return (t % p, pow(t, -1, p))


def hyperbola_candidates(params):
    # The polynomial for 4R(i,j,t)^2 times t^2. i,j are signed, not squared.
    def poly(i, j):
        m = i * i * j * j
        return PP([1, 0, i * i + j * j, 0, m], p) * ((1 + m) * pow(m, -1, p) % p)

    R = PP([1], p)
    for u, v in sub(params, 2):
        rest = [t for t in params if t not in (u, v)]
        for i in (u, v):
            R *= poly(u, v) - PP([0, 0, rr(H(i), H(rest[0]), H(rest[1]))], p)
        if u == params[0]:
            R *= poly(u, v) - poly(*rest)
    assert R.degree() == 60 and R[0] and R.gcd(R.derivative()).degree() == 0
    assert all(R(k % p) for t in params for k in (t, -t))
    return R


def no_six(params, R):
    # Use one sign per magnitude, in the quadratic extension for squared parameters.
    F, Q = field(2)
    S = [F(u * u) for u in params]
    X = Q.gen()
    W = [Q([x]) for x in S] + [X]

    def num(t):
        a, b, d = t
        return (1 + a * b) * (1 + a * d) * (1 + b * d)

    def den(t):
        a, b, d = t
        return a * b * d

    roots = []
    for t, u in sub(list(sub(range(5), 3)), 2):
        if len(set(t + u)) != 5:
            continue
        A, B = [W[i] for i in t], [W[i] for i in u]
        G = num(A) * den(B) - num(B) * den(A)
        if 4 in t and 4 in u:
            assert not G % X
            G = G // X
        assert G.degree() == 2
        J = G.roots()
        assert len(J) == 2
        roots.extend(q for q, m in J)
    assert len(roots) == 30 and len(set(roots + S + [F(0)])) == 35
    assert all(not R[2 * i + 1] for i in range(30))
    poly = Q([int(R[2 * i]) for i in range(31)])
    assert all(poly(r).is_zero() for r in roots)
    for r, s in sub(roots, 2):
        assert any(
            len({num(u) / den(u) for u in sub([*t, r, s], 3)}) == 10 for t in sub(S, 3)
        )
    print("Squared magnitudes: 30 candidates, all 435 pairs excluded.")


def check():
    params = (29, 53, 83, 103) if second else (7, 13, 18, 31)
    C = [H(k) for z in params for k in (z, -z)]
    assert all(norm(diff(a, b)) % p for a, b in sub(C, 2))
    assert all(cross(*u) % p for u in sub(C, 3))
    assert all(cc(a, b, h)((x - c * y) % p, y % p) for a, b, h, (x, y) in sub(C, 4))
    V = list(product(*[(H(t), H(-t)) for t in params]))
    rows = [window(v) for v in V]
    for v, row in zip(V, rows, strict=True):
        assert len({rr(*u) for u in sub(v, 3)}) == 4
        assert all(f.total_degree() == f.degrees()[1] for f in row)
        assert sum(f.total_degree() for f in row) == 114
        assert (
            sum(
                f.total_degree() == 2
                and bool(initial(f, 2) % PP([(1 + c * c) % p, 2 * c, 1], p))
                for f in row
            )
            == 12
        )
    infinity(rows)
    for a in C:
        tangents(rows, a, [33 if a in v else 3 for v in V])
    G = projection(rows)
    assert G.degree() == 132
    L = fiber(rows, G)
    anchors = {tuple(map(field(1)[0], x)) for x in C}
    assert {x for _, x, _ in L[1] if x in anchors} == anchors
    total = 0
    for d in L:
        F, _ = field(d)
        for _, (x, y), m in L[d]:
            if d == 1 and (x, y) in anchors:
                assert m == 9
            else:
                assert m == 1 and x * y == F(1)
                total += d
    assert total == 60
    R = hyperbola_candidates(params)
    no_six(params, R)
    print(
        "p",
        p,
        "projection",
        G.degree(),
        "only anchor multiplicities 9; residual",
        total,
        "simple points on H; pure polynomial",
        R.degree(),
    )


if __name__ == "__main__":
    check()
