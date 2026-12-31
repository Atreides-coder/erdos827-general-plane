"""Construct and factor the old Pasch centre polynomial before adding X."""

from itertools import combinations

from flint import fmpz_mpoly_ctx, nmod_mpoly_ctx, nmod_poly


def centre_polynomial(rho, z, parity=1):
    numerators = []
    denominators = []
    for i in range(3):
        j, k = (k for k in range(3) if k != i)
        x = (rho[j]**2+1)*(rho[k]**2+1)*(rho[i]**2-1)
        y = parity*(rho[j]**2-1)*(rho[k]**2-1)*(rho[i]**2+1)
        numerators.append(-x*(z*z-1)-y*(z*z+1))
        denominators.append(4*z*rho[j]*rho[k]*(rho[i]**2-1))

    n = numerators
    d = denominators
    b = [n[i]**2+4*d[i]**2 for i in range(3)]
    q = [n[i]**2*b[(i+1) % 3]*b[(i+2) % 3] for i in range(3)]
    w = 4*(z*z-1)*(d[0]*d[1]*d[2]//z)-n[0]*n[1]*n[2]
    cross = n[0]*n[1]*n[2]*b[0]*b[1]*b[2]
    norm = w**4-2*sum(q)*w*w-8*cross*w+sum(x*x for x in q)
    norm -= 2*sum(x*y for x, y in combinations(q, 2))
    monomial = z**6 * rho[0]**4 * rho[1]**4 * rho[2]**4
    poly, remainder = divmod(norm, monomial)
    assert not remainder
    return poly


def verify():
    ring = fmpz_mpoly_ctx.get(("r1", "r2", "r3", "z"))
    r1, r2, r3, z = ring.gens()
    poly = centre_polynomial((r1, r2, r3), z)
    assert poly.degrees() == (16, 16, 16, 12)
    assert len(poly.to_dict()) == 3679
    assert all(all(e % 2 == 0 for e in monomial) for monomial in poly.to_dict())
    _, factors = poly.factor()
    assert len(factors) == 1 and factors[0][1] == 1

    prime = 10007
    small = nmod_mpoly_ctx.get(("r3", "z"), prime)
    r, z = small.gens()
    residue = centre_polynomial((small.constant(2), small.constant(3), r), z)
    assert residue.degrees() == (16, 12)
    _, factors = residue.factor()
    assert len(factors) == 1 and factors[0][1] == 1
    terms = residue.to_dict()
    edges = (
        [terms.get((0, j), 0) for j in range(13)],
        [terms.get((16, j), 0) for j in range(13)],
        [terms.get((i, 0), 0) for i in range(17)],
        [terms.get((i, 12), 0) for i in range(17)],
    )
    for coeff in edges:
        assert coeff[0] and coeff[-1]
        edge = nmod_poly(coeff, prime)
        assert edge.gcd(edge.derivative()).degree() == 0
    line = residue.subs({"r3": 1})
    assert line == 1173*z*z*(z*z+1)**4
    print("The old Pasch centre factor is irreducible of degree 12 in Z.")
    print("It remains irreducible with the first two gaps 2, 3 modulo 10007.")
    print("The four projective edges have 12, 12, 16, 16 simple roots and no corner roots.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    verify()
