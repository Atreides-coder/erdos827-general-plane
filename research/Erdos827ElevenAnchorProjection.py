"""Erdos #827: the dimension bound for eleven anchors on a rectangular hyperbola.

Run with the other project scripts in this directory, assertions enabled,
Python 3.11+, SymPy and python-flint 0.9.0:
    python Erdos827ElevenAnchorProjection.py

Normalize H to xy=1. Suppose B is an all-bad eleven-point subset of H.
The eleven-point classification gives five complete antipodal pairs and
one singleton. Denote their six positive squared moduli by x_0,...,x_5.
If B admits an off-H extension X in general position that is still
all-bad, these six parameters vary in a semialgebraic set of dimension
at most two. In particular this applies to eleven on H and two off H.
For fixed B each off-H point comes from a finite table, so including
both points preserves the dimension bound. It does not prove emptiness.

Pasch part (finite-field check below).
For each possible singleton label s use ONLY the five complete pairs.
The five quartets of these pairs supply 5*4*2 = 40 necessary signed slices.
The original four-pair theorem forces X onto one of 96 coedge or 96 circle
branches of any chosen four-pair core. The code checks at the certified
IVT specialization that no branch has a common projective root of all
40 products. This proves, by the same formal-resultant, sign-product and
real sum-of-squares argument as the 120-slice proof, that a necessary
equation for each s is not identically zero on the connected analytic
three-parameter Pasch chart. Relabeling and interchanging the plane
coordinates cover both parities. All window and seed hypotheses involve
only the existing paired points. The missing antipode is never added.

Non-Pasch part (adaptation of the binary and ternary projection proofs).
(1) All six five-label conditions hold since triangle scores on H are
independent of the chosen signs. Four distinct squared moduli cannot
have product 1: one can choose available signs with signed parameter
product +1, which would give four concyclic points. This justifies the
same witness classification and binary order pruning.
(2) In the binary matrix argument, multiply each projection minor by
a*b*c**2 - 1. If c and 1/(a*b*c) coincide the added factor vanishes;
otherwise the boundary evaluations remain distinct. Four real positive
anchors still give finite fibres. The four-projection conclusion follows.
(3) The complementary ternary-class proof uses positive distinct moduli
and remains valid. In the 197 remaining ternary systems multiply each
minor by the product of x_i**2*x_j*x_k - 1 over the three choices of i
in the base triple. This includes all projections where the symbolic
boundary points may merge, without imposing new GP assumptions.
For the fibre proof, write p_i=x_j*x_k, S(x)=x+1/x. If the two monic
quadratic discriminants D_i(R),D_j(R) agree, their centres give
S(x_i)=S(x_j), hence x_i*x_j=1. Equality of squared half-widths gives
S(p_i)=S(p_j). Since p_i!=p_j, p_i*p_j=1; then x_k=1. This new
exceptional base locus has dimension at most one. On it the fibre has
dimension at most one (three quadratic choices at each R). In all other
cases the existing independent-square-class or three-endpoint argument
applies unchanged. Thus the non-Pasch result uses only the eleven old
points, and requires no off-H extension.

Dependencies of the proof: the eleven-point classification, four-pair
standard-witness and single-sign lemmas, Pasch projection and symmetry
proofs, complementary/197 ternary and 395 binary certificates in
Erdos827-直角双曲线十三点定理.md. The script below checks the new modular
portion; it does not recompute those older theorems.
"""

from itertools import combinations
from unittest.mock import patch

import Erdos827PaschFamilyProjection as projection


def check_all_five_pair_projections():
    projection.check_specialization()
    for singleton in range(6):
        paired = tuple(label for label in range(6) if label != singleton)
        quartets = tuple(combinations(paired, 4))
        core = quartets[0]
        assert len(quartets) == 5 and singleton not in paired
        atoms = [(tuple(projection.circles(q)), tuple(projection.coedges(q))) for q in quartets]
        assert all(len(circles) == 48 and len(coedges) == 96 for circles, coedges in atoms)
        n_coedges = n_circles = 0

        # The prior checker zips QUARTETS with its atom lists. Set both to
        # precisely these five quartets while checking this singleton.
        with patch.object(projection, "QUARTETS", quartets):
            for support, a, b, c, coeff in projection.coedges(core):
                projected = projection.coedge_projection(a, b, c, coeff)
                assert projection.no_projective_common_root(projected, atoms), (singleton, support)
                n_coedges += 1

            for support, a, b, radius in projection.circles(core):
                for center in projection.circle_centers(a, b, radius):
                    constant = projection.dot(center, center) - radius
                    projected = projection.circle_projection(a, center)
                    assert projection.no_projective_common_root(
                        projected, atoms, (center, constant)
                    ), (singleton, support)
                    n_circles += 1

        assert (n_coedges, n_circles) == (96, 96)
        print(f"Singleton {singleton}, core {core}: 96 coedge and 96 circle branches verified.")
    print("All 1,152 branch checks passed using only the five complete pairs.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    check_all_five_pair_projections()
