"""Verify a nonzero Pasch-family eliminant on 192 starting conics.

All modular calculations use F_(1103^2). The characteristic-zero
specialization and the homogeneous resultant argument are in the proof note.
Run with python-flint 0.9.0, SymPy and assertions enabled.
"""

from itertools import combinations, product

from flint import fq_default_ctx, fq_default_poly_ctx

from Erdos827PaschDiagonalResultant import (
    PARAMETERS, PRIME, QUARTETS, SQUARED, check_specialization, cmul, det, dot, sub,
)


FIELD = fq_default_ctx(PRIME, 2, "v", fq_type="FQ_NMOD")
RING = fq_default_poly_ctx(FIELD)
T = RING.gen()
CORE = (0, 1, 2, 4)


def point(i, sign):
    t = sign*PARAMETERS[i]
    return FIELD(t), FIELD(pow(t, -1, PRIME))


def radius_squared(labels):
    a, b, c = (SQUARED[i] for i in labels)
    return FIELD((1+a*b)*(1+a*c)*(1+b*c)*pow(4*a*b*c, -1, PRIME))


def circles(four):
    for i, j in combinations(four, 2):
        rest = tuple(k for k in four if k not in (i, j))
        for s, r in product((1, -1), repeat=2):
            a, b = point(i, s), point(j, r)
            for k in (i, j):
                yield {i: s, j: r}, a, b, radius_squared((k, *rest))


def coedges(four):
    for labels in combinations(four, 3):
        for signs in product((1, -1), repeat=3):
            support = dict(zip(labels, signs))
            a, b, c = (point(i, s) for i, s in support.items())
            for apex, other1, other2 in ((a, b, c), (b, a, c), (c, a, b)):
                coefficient = cmul(sub(apex, other1), sub(apex, other2))
                yield support, apex, other1, other2, coefficient


def circle_centers(a, b, radius):
    dx, dy = sub(b, a)
    offset = (radius/dot((dx, dy), (dx, dy))-FIELD(1)/4).sqrt()
    for h in (offset, -offset):
        yield (a[0]+b[0])/2-dy*h, (a[1]+b[1])/2+dx*h


def circle_projection(a, center):
    z = 1+T*T
    delta = sub(a, center)
    tangent = 2*(delta[0]+delta[1]*T)
    return a[0]*z-tangent, a[1]*z-T*tangent, z


def coedge_projection(a, b, c, coefficient):
    direction = (1, T)
    z = det(coefficient, (1-T*T, 2*T))
    tangent = det(coefficient, cmul(direction, sub(a, b)))
    tangent += det(coefficient, cmul(direction, sub(a, c)))
    return a[0]*z-tangent, a[1]*z-T*tangent, z


def pullbacks(xyz, quartet_atoms, seed_circle):
    x, y, z = xyz
    circle_atoms, coedge_atoms = quartet_atoms
    for support, a, b, radius in circle_atoms:
        chord = sub(b, a)
        length = dot(chord, chord)
        xa, ya = x-a[0]*z, y-a[1]*z
        d = det(chord, (xa, ya))
        if seed_circle is None:
            xb, yb = x-b[0]*z, y-b[1]*z
            na, nb = xa*xa+ya*ya, xb*xb+yb*yb
            yield support, length*na*nb-4*radius*d*d*z*z, 8
        else:
            center, constant = seed_circle
            na = 2*dot(sub(center, a), (x, y))+(dot(a, a)-constant)*z
            nb = 2*dot(sub(center, b), (x, y))+(dot(b, b)-constant)*z
            yield support, length*na*nb-4*radius*d*d, 4
    for support, _, b, c, coefficient in coedge_atoms:
        value = det(coefficient, cmul((x-b[0]*z, y-b[1]*z), (x-c[0]*z, y-c[1]*z)))
        yield support, value, 4


def no_projective_common_root(xyz, quartet_atoms, seed_circle=None):
    gcd = None
    excludes_infinity = False
    for four, atoms in zip(QUARTETS, quartet_atoms):
        images = tuple(pullbacks(xyz, atoms, seed_circle))
        for label in four:
            for sign in (1, -1):
                selected = [(g, degree) for support, g, degree in images
                            if support.get(label, sign) == sign]
                assert len(selected) == 96
                if all(g.degree() == degree for g, degree in selected):
                    excludes_infinity = True
                if gcd is None or gcd.degree() > 0:
                    value = RING(1)
                    for g, _ in selected:
                        value *= g
                        if gcd is not None:
                            value %= gcd
                    if gcd is not None:
                        gcd = gcd.gcd(value)
                    elif value:
                        gcd = value
                if excludes_infinity and gcd is not None and gcd.degree() == 0:
                    return True
    return False


def verify():
    assert __debug__
    check_specialization()
    quartet_atoms = [(tuple(circles(four)), tuple(coedges(four))) for four in QUARTETS]
    assert all(len(c) == 48 and len(h) == 96 for c, h in quartet_atoms)
    coedge_count = circle_count = 0
    for support, a, b, c, coefficient in coedges(CORE):
        assert no_projective_common_root(coedge_projection(a, b, c, coefficient), quartet_atoms), support
        coedge_count += 1
    for support, a, b, radius in circles(CORE):
        for center in circle_centers(a, b, radius):
            constant = dot(center, center)-radius
            assert no_projective_common_root(
                circle_projection(a, center), quartet_atoms, (center, constant)
            ), support
            circle_count += 1
    assert (coedge_count, circle_count) == (96, 96)
    print("All 96 coedge and 96 circle branches have no projective common root modulo 1103.")


if __name__ == "__main__":
    verify()
