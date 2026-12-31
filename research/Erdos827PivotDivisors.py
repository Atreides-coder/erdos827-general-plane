"""Exact eliminants for two common-vertex double comparisons.
Python 3.10+, python-flint 0.9.0. Run with assertions enabled.
"""
from functools import lru_cache
from itertools import permutations

from flint import fmpz_mpoly_ctx, fmpz_poly, nmod_poly

if not __debug__:
    raise SystemExit("Enable assertions")

R = fmpz_mpoly_ctx.get(("x", "K", "L", "y", "z", "r"))
x, K, L, y, z, r = R.gens()
one = R.constant(1)
p = 1000003
# K, L, y, z, common rescaled squared radius (for the crossed test), x, q.
samples = {
    ("same", 1): (3, 2, 820492, 4, None, 533893, 466110),
    ("same", -1): (3, 2, 356369, 1, None, 34135, 965868),
    ("cross", 1): (3, 2, 436124, 2, 788455, 612746, 939591),
    ("cross", -1): (3, 2, 799167, 1, 196928, 381462, 779119),
}


# In the original chart these names stand for t, k, l, U, V, r.
def complex_quartic(sgn):
    t, k, l, u, v = x, K, L, y, z
    a, b, c = k*l*u*v-1, k*u-1, l*v-1
    A, B, C = k*l-u*v, (k-u)*v, (l-v)*u  # all conjugates scaled by U*V
    m = sgn*l
    e = (b-c)*t + c*k - b*m
    f = B-C+(C*k-B*m)*t
    g = B*c*(1-m*t)*(t-k)-C*b*(1-k*t)*(t-m)
    D = (1-k*m)*t*g+A*(1-k*t)*(1-m*t)*t*e-a*(t-k)*(t-m)*f
    assert not D % (k*l)
    return D // (k*l)


def real_quartic(a, b, u, v):
    return (2*a*b*(a*u-b*v)*x**4
            - (a*a*b*b*(u*u-v*v)+a*a*(u*u-1)-b*b*(v*v-1))*x**3
            + 2*(b*u-a*v)*(a*b*u*v+1)*x*x
            + (a*a*u*u*(v*v-1)-b*b*v*v*(u*u-1)-u*u+v*v)*x
            + 2*u*v*(a*u-b*v))


@lru_cache(None)
def F(sgn=1):
    a = real_quartic(K, L, y, z)
    if sgn == 1:
        return a
    assert sgn == -1
    # L^2 z^2 F(K,1/L,y,-1/z).
    return R.from_dict({(i, j, 2-h, m, 2-n, 0): c*(-1)**n
                        for (i, j, h, m, n, _), c in a.terms()})


def chart_check():
    """Expand the degree-(4,2,2,2,2) homogenized Cayley substitution."""
    real, imag = R.constant(0), R.constant(0)
    for (i, j, h, m, n, _), coeff in complex_quartic(1).terms():
        base = int(coeff)*(K+1)**j*(K-1)**(2-j)*(L+1)**h*(L-1)**(2-h)
        a, b = base, R.constant(0)
        for u, power, deg in [(x, i, 4), (y, m, 2), (z, n, 2)]:
            for j in range(deg):
                v = u if j < power else -u
                a, b = a-b*v, b+a*v
        real, imag = real+a, imag+b
    assert not real and imag == 64*F()
    # At Ky=Lz the only possible nonzero x is z/K, where e vanishes.
    # Clear exactly the denominators of F(K,L,Lz/K,z).
    val = sum(int(b)*x**i*K**(j+2-m)*L**(h+m)*z**(n+m)
              for (i, j, h, m, n, _), b in F().terms())
    assert val == x*(K*K-L*L)*(K*x-z)**2*(L*L*z*z+1)
    # Cleared numerator of e=(ku-lv)t+kl(v-u)-k+l
    # for u=(1+iy)/(1-iy), v=(1+iz)/(1-iz), t=(1+ix)/(1-ix).
    # Kx=z, y=Lx make this zero. Check it by complex arithmetic over Z[x,K,L].
    def lin(*factors):
        a, b = one, R.constant(0)
        for v in factors:
            a, b = a-v*b, b+v*a
        return a, b
    for j in (0, 1):
        a, b = K*x, L*x
        assert not ((K+1)*(L-1)*lin(b, -a, x)[j]
                    -(L+1)*(K-1)*lin(a, -b, x)[j]
                    +(K+1)*(L+1)*(lin(a, -b, -x)[j]-lin(b, -a, -x)[j])
                    +2*(K-L)*lin(-a, -b, -x)[j])


def univariate(a, idx=0):
    assert all(not n for j, n in enumerate(a.degrees()) if j != idx)
    z0 = [0]*(a.degrees()[idx]+1)
    for exps, v in a.terms():
        z0[exps[idx]] = int(v)
    return fmpz_poly(z0)


def boundary():
    # Check generic rank three on each omitted coordinate divisor.
    a, b = complex_quartic(1), complex_quartic(-1)
    for j in range(1, 5):
        for s in (1, -1):
            t = [None, 2, 3, 5, 7]
            t[j] = s
            data = dict(enumerate(t[1:], start=1))
            k, l, u, v = t[1:]
            assert not a.subs({j: s, 0: s})
            assert not b.subs({j: s, 0: s if j in (1, 3) else -s})
            def quotient(M, root):
                q, rem = divmod(M.subs(data), x-root)
                assert not rem and q.degrees()[0] == 3
                return q

            D = quotient(a, s)
            A = D.resultant(r*(x*x-1)**2+(l*v-1)*(l-v)*u*x*(x-k)*(1-k*x), 0)
            assert A.degrees()[5] == 3
            for eps in (1, -1):
                E = quotient(a if eps == 1 else b, s if j in (1, 3) else eps*s)
                rev = R.from_dict({(3-i, 0, 0, 0, 0, 0): c for (i, *_), c in E.terms()})
                assert rev.degrees()[0] == 3 and D.resultant(rev, 0)
                B = E.resultant(r*(x*x-1)**2+(k*u-1)*(k-u)*v*x*(x-eps*l)*(1-eps*l*x), 0)
                assert B.degrees()[5] == 3 and A.resultant(B, 5)
    print("Boundary divisors checked in both signs and both radius tests")


def slot_equation(j, sgn):
    if not j:
        return (1+z*z)*r*x*x-(1+L*L*z*z)*(1+K*K*x*x)*(1+x*x)
    m = 1+L*L*x*x if sgn == 1 else L*L+x*x
    return (1+y*y)*r*x*x-(1+K*K*y*y)*m*(1+x*x)


@lru_cache(None)
def rad(j, sgn):
    f = F(sgn).resultant(slot_equation(j, sgn), 0)
    h = L*L*(1+y*y) if j else K*K*(1+z*z)
    q, rem = divmod(f, h)
    assert not rem and q.degrees()[5] == 4
    return q


def coeffs(a):
    out = [{} for _ in range(5)]
    for exps, v in a.terms():
        out[exps[-1]][exps[:5]+(0,)] = v
    return list(map(R.from_dict, out))


def bezout(A, B):
    u, v = coeffs(A), coeffs(B)
    M = [[R.constant(0) for _ in range(4)] for _ in range(4)]
    for i in range(5):
        for j in range(i):
            q = u[i]*v[j]-u[j]*v[i]
            for h in range(i-j):
                M[i-1-h][j+h] += q
    return M


def ord_at(f, q):
    assert f
    h = 0
    while True:
        f, rem = divmod(f, q)
        if rem:
            return h
        h += 1


def known(sgn):
    fac = [(y, 2), (z, 2), (1+K*K*y*y, 8), (1+L*L*z*z, 8)]
    for s in (1, -1):
        fac.append(((K*L-s)**2*(y-s*z)**2+(K-s*L)**2*(1+s*y*z)**2, 1))
    if sgn == 1:
        fac.extend([(K-L, 4), (K+L, 4), (K*y-L*z, 12)])
    return fac


def cleared_at(a, num, den):
    return sum(c*num**j*den**(4-j) for j, c in enumerate(coeffs(a)))


def cross_bound(A, B, sgn):
    M = bezout(A, B)
    orders = list(permutations(range(4)))
    md = max(sum(M[i][j].total_degree() for i, j in enumerate(h)) for h in orders)
    assert md == (256 if sgn == 1 else 294)
    fac = known(sgn)
    for f, n in fac:
        V = [[ord_at(m, f) for m in row] for row in M]
        assert min(sum(V[i][j] for i, j in enumerate(h)) for h in orders) >= n
    for s in (1, -1):
        for i, q, v in ((1, L, z), (2, K, y)):
            num = (1+q*q*v*v)*(1+v*v)
            assert all(not cleared_at(P.subs({i: s}), num, v*v) for P in (A, B))
            fac.append(((K if i == 1 else L)-s, 1))
        if sgn == 1:
            # At z=+-y, each w-number agrees for the two simple roots +-y.
            f = F().compose(x, K, L, y, s*y, r)
            for eps in (1, -1):
                assert not f.compose(eps*y, K, L, y, z, r)
                assert f.derivative(0).compose(eps*y, K, L, y, z, r)
            assert f.degrees()[0] == 4 and f.subs({0: 0})
            fac.append((z-s*y, 4))
    assert all(a.gcd(b).is_constant() for i, (a, _) in enumerate(fac) for b, _ in fac[:i])
    return md, fac


def restrict(a):
    return a.compose(x, 2*x+1, 3*x+7, 5*x+11, 13*x+17, r)


def prove_irred(f):
    # No degree d strictly between 0 and deg f is compatible with all residues.
    n = f.degree()
    poss = set(range(1, n))
    used = []
    for p0 in (101, 103, 107, 113, 131):
        v = nmod_poly(f.coeffs(), p0)
        if v.degree() != n:
            continue
        factors = v.factor()
        d = {0}
        product0 = nmod_poly([int(factors[0])], p0)
        for g, e in factors[1]:
            for _ in range(e):
                product0 *= g
                d |= {a + g.degree() for a in d}
        assert product0 == v
        if not poss <= d:
            used.append(p0)
        poss &= d
        if not poss:
            break
    assert not poss, sorted(poss)
    return used


def certificate(sgn):
    # Same slot. Exceptional factors and the square in the plus case.
    rev = F(sgn).compose(-x, K, L, y, z, r)
    g = F().resultant(rev, 0)
    f = K*y*(1+K*K*y*y)**2
    if sgn == 1:
        f *= L*z*((y*y-z*z)*(1+L*L*z*z)*(K*K-L*L)*(K*y-L*z))**2
    h, rem = divmod(g, f)
    assert not rem
    if sgn == 1:
        H = L*(K*K+1)*y*(z*z-1)-K*(L*L+1)*z*(y*y-1)
        h, rem = divmod(h, H*H)
        assert not rem and h.is_constant() and h
    else:
        H = h
    n = 6 if sgn == 1 else 42
    q = univariate(restrict(H))
    assert q.degree() == H.total_degree() == n
    print("Same", sgn, "degree", n, "degree sieve", prove_irred(q))
    # Crossed slots. No need to expand the full four-variable determinant.
    A, B = rad(0, 1), rad(1, sgn)
    md, fac = cross_bound(A, B, sgn)
    b = univariate(restrict(A).resultant(restrict(B), 5))
    assert b.degree() == md
    for f, e in fac:
        v = univariate(restrict(f))
        assert v.degree() == f.total_degree()
        b, rem = divmod(b, v**e)
        assert not rem
    n = 132 if sgn == 1 else 210
    assert b.degree() == n
    print("Cross", sgn, "degree", n, "degree sieve", prove_irred(b))
    return H, fac


def mod(a, idx=0):
    return nmod_poly(univariate(a, idx).coeffs(), p)


def check_samples(sgn, H, fac):
    for mode in ("same", "cross"):
        j, l, b, m, w, t, q = samples[mode, sgn]
        vals = {1: j, 2: l, 4: m}
        val = {**vals, 3: b}
        U, V = mod(F().subs(val)), mod(F(sgn).subs(val))
        assert U.degree() == V.degree() == 4
        assert U(t) == V(q) == 0
        assert all((a*a+1) % p for a in [t, q, b, m])
        if mode == "same":
            h = mod(H.subs(vals), 3)
            g = U.gcd(mod(F(sgn).compose(-x, K, L, y, z, r).subs(val)))
            assert sorted((int(a), e) for a, e in g.roots()) == (
                [(q, 1), (t, 1)] if sgn == 1 else [(t, 1)])
            assert g.degree() == (2 if sgn == 1 else 1)
            assert (t+q) % p == 0
        else:
            A, B = rad(0, 1), rad(1, sgn)
            assert all(not mod(f.subs(vals), 3)(b).is_zero() for f, _ in fac)
            h = mod(A.subs(vals).resultant(B.subs(vals), 5), 3)
            a, a1 = mod(A.subs(val), 5), mod(B.subs(val), 5)
            assert a.degree() == a1.degree() == 4
            assert a.gcd(a1).degree() == 1 and a(w) == a1(w) == 0
            for j, eps, P, u in [(0, 1, U, t), (1, sgn, V, q)]:
                g = P.gcd(mod(slot_equation(j, eps).subs({**val, 5: w})))
                assert g.degree() == 1 and g(u) == 0
        assert h(b) == 0 and h.derivative()(b) != 0
        print(mode, sgn, "root", b, "derivative", h.derivative()(b))


def real_six():
    a = fmpz_poly([-324, 1863, -5652, 17842, -15372, 1863, 2916])
    assert a(0) < 0 < a(1)
    f = F().subs({1: 3, 2: 2, 4: 1})
    g = F(-1).compose(-x, K, L, y, z, r).subs({1: 3, 2: 2, 4: 1})
    s = univariate(f.resultant(g, 0), 3)
    assert not s % a and s % (a*a)
    assert a(356369) % p == 0
    print("Real six-point example, degree sieve", prove_irred(a))


if __name__ == "__main__":
    real_six()
    chart_check()
    boundary()
    for sg in (1, -1):
        check_samples(sg, *certificate(sg))
