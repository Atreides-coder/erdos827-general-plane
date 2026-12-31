"""Symbolic six-point identities. --rows adds a rational regression."""
from collections import Counter
from functools import lru_cache
from fractions import Fraction
from itertools import combinations, permutations, product
from math import prod
import sys

if not __debug__:
    raise SystemExit("Run without -O.")

SIX = tuple(range(6))
TRIPLES = list(combinations(SIX, 3))


def sign(t):
    return (-1)**sum(a > b for a, b in combinations(t, 2))


def key(*t):
    return tuple(sorted(t))


def coefficient_terms(t):
    """Twice the signed affine determinant, in q variables."""
    u = tuple(i for i in SIX if i not in t)
    for a, b in product(permutations(t), permutations(u)):
        yield sign(a+b), key(a[0], b[1], b[2]), key(a[1], b[0], b[2])


def terms_of_L(p):
    old = tuple(i for i in SIX if i != p)
    for d, e in combinations(old, 2):
        for a, b, c in permutations(i for i in old if i not in (d, e)):
            yield (sign((a,b,c,d,e)), key(p,d,e), key(b,c,e), key(a,c,d))


def polynomial_identities():
    # H = sum_T q_T g_T, F = H/3.
    H = Counter()
    coeff = {}
    for t in TRIPLES:
        coeff[t] = Counter()
        for s, u, v in coefficient_terms(t):
            H[key(t,u,v)] += s
            coeff[t][key(u,v)] += s
    assert len(H) == 120 and set(H.values()) == {-6, 6}
    for m in H:
        assert all(len(set(t) & set(u)) == 1 for t,u in combinations(m,2))
    for t in TRIPLES:
        # F is linear in each entire star of a pair.
        d = {key(*(u for u in m if u != t)): h//3 for m,h in H.items() if t in m}
        assert d == dict(coeff[t])
    for p in SIX:
        # Sum of q_T g_T over T through p minus 2F is 2(-1)^p L.q_p.
        R = Counter({m: -2*h//3 for m,h in H.items()})
        for t in TRIPLES:
            if p in t:
                for s, u, v in coefficient_terms(t):
                    R[key(t,u,v)] += s
        for s, t,u,v in terms_of_L(p):
            R[key(t,u,v)] -= 2*(-1)**p*s
        assert not any(R.values())
    print("cubic monomials, formal partials, five-face contractions:", len(H), 20, 6)
    return H


def orient(E):
    return (-1)**sum(a>b for a,b in E), tuple(sorted(key(a,b) for a,b in E))


@lru_cache(None)
def reduce_poles(E):
    # Each edge (i,j) means 1/(z_i-z_j), i<j.
    # For i<k<j, s_ij*s_kj = s_ik*(s_kj-s_ij).
    for (i,j),(k,l) in combinations(E,2):
        if j != l or i == k:
            continue
        assert i < k < j
        rest = list(E)
        rest.remove((i,j))
        rest.remove((k,l))
        out = Counter()
        for factor, t in [(-1,(i,j)),(1,(k,l))]:
            new = tuple(sorted(rest + [t,(i,k)]))
            for m,c in reduce_poles(new).items():
                out[m] += factor*c
        return {m:c for m,c in out.items() if c}
    return {E:1}


def universal_identity():
    # s_ij=1/(z_i-z_j), t_ij=1/(w_i-w_j) with z,w independent.
    # q_abc=sum_{permutations of a,b,c} s_ab*t_ac.
    # Verify sum_i g_01i*(s_0i-s_1i)=0, all other pairs by relabelling.
    res = Counter()
    raw = 0
    for i in range(2,6):
        for s,t,u in coefficient_terms((0,1,i)):
            for (a,b,c),(d,e,f) in product(permutations(t), permutations(u)):
                sy,y = orient([(a,c), (d,f)])
                for k in [0,1]:
                    raw += 1
                    sx,x = orient([(a,b),(d,e),(k,i)])
                    for z,bx in reduce_poles(x).items():
                        for w,by in reduce_poles(y).items():
                            res[z,w] += s*sy*sx*bx*by*(1-2*k)
    assert not any(res.values())
    print("reciprocal-edge terms, reduced keys, nonzero:", raw, len(res), 0)


def gradient(w, q, t):
    """Independent determinant evaluation on actual labels."""
    u = tuple(i for i in w if i not in t)
    rows = [[q[key(a, *(j for j in u if j != b))] for b in u] for a in t]
    x, y = [[i-j for i,j in zip(r, rows[2])] for r in rows[:2]]
    return 2*sign(t+u)*((x[0]-x[2])*(y[1]-y[2])-(x[1]-x[2])*(y[0]-y[2]))


def rank_lower(rows, n, bound):
    # Reduction gives a lower bound over Q. 1000003 is prime.
    p = 1000003
    assert all(p % i for i in range(2, 1001))
    basis = {}
    for row in rows:
        v = [x % p for x in row]
        for j in range(n):
            if not v[j]:
                continue
            if j not in basis:
                inv = pow(v[j], -1, p)
                basis[j] = [(x*inv) % p for x in v]
                break
            c = v[j]
            v = [(x-c*y) % p for x,y in zip(v, basis[j])]
        if len(basis) == bound:
            return bound
    return len(basis)


def regression(H):
    # Arithmetic control only. The symbolic proof above uses no coordinates.
    from Erdos827LiftedRows import A, det
    from math import lcm
    V = tuple(range(13))
    E = list(combinations(V, 2))
    index = {e: i for i,e in enumerate(E)}
    D = {e: sum((a-b)**2 for a,b in zip(A[e[0]],A[e[1]])) for e in E}
    lift = [(1, x, y, x*x+y*y) for x,y in A]
    assert all(det([lift[i] for i in w]) for w in combinations(V,4))
    q0 = {t: Fraction(4*det([lift[i][:3] for i in t])**2,
                      prod(D[e] for e in combinations(t,2))) for t in combinations(V,3)}
    assert min(q0.values()) > 0
    scale = lcm(*(x.denominator for x in q0.values()))
    q = {t: int(x*scale) for t,x in q0.items()}
    mult = lcm(*D.values())
    z = [[(A[i][k]-A[j][k])*(mult//D[i,j]) for i,j in E] for k in [0,1]]
    block = {e: [] for e in E}
    all_rows = []
    count = 0
    for w in combinations(V, 6):
        subs = list(combinations(w, 3))
        g = {t: gradient(w, q, t) for t in subs}
        assert sum(q[t]*g[t] for t in subs) == 0
        if not count:
            for t in TRIPLES:
                assert g[t] == sum(h*q[u]*q[v] for h,u,v in coefficient_terms(t))
            assert not sum(h*prod(q[t] for t in m) for m,h in H.items())
        count += 1
        for a,b in combinations(w, 2):
            row = [0]*len(E)
            block[a,b].append([g.get(key(a,b,i), 0) for i in V if i not in (a,b)])
            for i in w:
                if i in (a,b):
                    continue
                c = g[key(a,b,i)]
                for j,sgn in [(a,1),(b,-1)]:
                    row[index[key(j,i)]] = sgn*c*(1 if j<i else -1)
            for u in z:
                assert sum(c*x for c,x in zip(row,u) if c) == 0
            all_rows.append(row)
    ranks = Counter(rank_lower(block[e], 11, 9) for e in E)
    r = rank_lower(all_rows, len(E), 76)
    assert ranks == {9:78} and r == 76
    print("rational GP control: cubics, reciprocal rows:", count, len(all_rows))
    print("block rank and multiplicity, full rank:", sorted(ranks.items()), r)


if __name__ == "__main__":
    H = polynomial_identities()
    universal_identity()
    if "--rows" in sys.argv:
        regression(H)

