# Circumcenter-reflection dual cycles: exact rank-independent exclusions

Let a real general-position point set have no three collinear and no four concyclic. Fix R>0. Construct the dual graph of triangles of circumradius R, joining two distinct triangles precisely when they share a chord ab. The circumcircles are distinct by general position. Their centers C_i,C_j lie on the perpendicular bisector of ab and are mirror images across the line ab. Consequently `C_i + C_j = P_a + P_b` (constant vectors in the plane). This identity holds for every dual edge, regardless of the rank or algebraicity of the coordinates.

For a dual cycle T_0,...,T_(k-1), write S_i = P_a+P_b for the chord shared by T_i and T_(i+1 mod k). Alternating the edge identities gives:

* k even: `Σ_i (-1)^i S_i = 0`.
* k odd: `Σ_i (-1)^i S_i = 2 C_0`.

For even k, any nonzero alternating affine relation supported on at most three sites contradicts distinctness/no-three-collinear (the coefficients sum to zero). For odd k, if the alternating sum is `2 P_a` for an actual vertex of T_0, then C_0=P_a, contradicting R>0. The choice of starting triangle in an odd cycle may be rotated. Multiple cycles can also be combined to obtain new affine equalities; the direct cycle obstructions above do not require combining cycles.

Two small explicit forbidden radius classes (letters/numbers denote distinct sites):

1. `012,013,034,234,124` cyclically. Shared chords `01,03,34,24,12` give alternating sum `2 P_1`, so C_012=P_1, impossible.
2. `012,013,035,345,245,024` cyclically. Shared chords `01,03,35,45,24,02` give alternating sum `P_1-P_0`, impossible for distinct points.

The exact affine-reflection screening explored connected edge-cap-respecting sets on five and six vertices with up to six triangles, excluding incomplete tetrahedral-closure sets from reported contradictions. It found 12 labeled five-triangle forbidden classes on five sites and 432 on six sites (72 five-triangle and 360 six-triangle); each was independently checked by a direct alternating-cycle witness. Up to relabeling on their used sites the 432 correspond to the two small patterns above. A separate simple-cycle scan through length 11 retained examples not containing a shorter direct-cycle obstruction or incomplete tetrahedral closure. Sixteen representative length/site/support categories independently verified, including eight- and ten-cycles forcing collinearity, nine- and eleven-cycles with a circumcenter at its own vertex. The category counts are directed normalized sequence counts, not an isomorphism-complete catalog of all classes.

Application to the 125 existing sampled angular rank-73 equality-class partitions: the new test rejects 62 additional pairwise class merges in 60 samples (three distinct labeled triangle unions), even after excluding ordinary edge-cap violations, incomplete tetrahedral closure, and existing fixed-apex four-cycle cases. Every rejection follows from the direct real geometric obstruction; no char2 assumption. The individual sampled angular lattice memberships and cycle witnesses are independently checked. These are local eliminations, not original conjecture or rank-wide closure.
On seven available sites the same scan found 252 five-triangle and 2,520 six-triangle labeled forbidden classes, also all checked by direct-cycle witnesses; these counts equal the placements of the five- and six-site patterns, respectively. No additional new isomorphism type is inferred from these counts.
