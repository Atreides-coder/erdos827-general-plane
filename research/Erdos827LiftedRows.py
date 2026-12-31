"""Arithmetic regression for the lifted five-point strict inequality.
All computations use integers or exact fractions. This is not an exhaustion of inputs.
"""
from fractions import Fraction as F
from itertools import combinations as choose, permutations
from math import prod

if not __debug__:
    raise SystemExit("run without -O")

V = range(13)
# The first four points are orthocentric. The remaining points are a GP control.
A = [(0, 0), (8, 0), (2, 4), (2, 3), (-14, 37), (-11, 16), (12, 17),
     (21, -9), (32, -7), (43, 18), (-9, -15), (33, 23), (-21, 32)]


def det(rows):
    if len(rows) == 1:
        return rows[0][0]
    return sum((-1)**k*x*det([r[:k]+r[k+1:] for r in rows[1:]])
               for k, x in enumerate(rows[0]))


def key(*a):
    return tuple(sorted(a))


def check():
    lift = [(1, x, y, x*x+y*y) for x, y in A]
    D = {(i, j): sum((a-b)**2 for a, b in zip(A[i], A[j])) for i in V for j in V}
    q = {}
    for t in choose(V, 3):
        delta = det([lift[i][:3] for i in t])
        assert delta, t
        q[t] = F(4*delta**2, prod(D[e] for e in choose(t, 2)))
    assert {q[t] for t in choose(range(4), 3)} == {F(4,65)}
    minors = {u: det([lift[i] for i in u]) for u in choose(V, 4)}
    assert all(minors.values()), [k for k in minors if not minors[k]]
    tested = good = 0
    for t in choose(V, 5):
        good += len({q[j] for j in choose(t, 3)}) == 10
        s = {a: (-1)**k*minors[t[:k]+t[k+1:]] for k, a in enumerate(t)}
        assert all(sum(s[i]*lift[i][d] for i in t) == 0 for d in range(4))
        c = {(i,j): s[i]*s[j]*D[i,j] for i in t for j in t}
        U = [i for i in t if s[i] > 0]
        J = [i for i in t if s[i] < 0]
        if len(U) == 3:
            U, J = J, U
        a, b = U
        i, j, k = J
        lo = max(0, -c[a,i]-c[i,k], c[i,j]+c[a,j])
        hi = min(c[i,j], -c[a,i], c[i,j]+c[j,k]+c[a,j])
        assert lo < hi
        v = {(i,j): F(lo+hi, 2)}
        v[i,k] = -c[a,i]-v[i,j]
        v[j,i] = c[i,j]-v[i,j]
        v[j,k] = -c[a,j]-v[j,i]
        v[k,i] = c[i,k]-v[i,k]
        v[k,j] = c[j,k]-v[j,k]
        assert min(v.values()) > 0
        for p in V:
            if p in t:
                continue
            def h(i, j):
                return q[key(p, i, j)]
            left = sum(v[u,w]*(h(a,u)+h(b,w)-h(a,b)-h(u,w))
                       for u,w in permutations(J,2))
            right = -sum(c[u,w]*h(u,w) for u,w in choose(t,2))
            assert left == right and left > 0
            tested += 1
    assert tested == 10296
    print("rational GP control, five-sets, good, bad:", tested//8, good, tested//8-good)
    print("lifted positive-weight sign and identity checks:", tested)


if __name__ == "__main__":
    check()
