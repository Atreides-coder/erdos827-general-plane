# Bipartition of maximum-radius triangle dual graph, and edge-mark constraints
2026-12-31, after the odd-n link forest / two-disk / reciprocity lemmas. Exact paper proof, no computational prerequisite. Applies at every coordinate transcendence rank.

Let S be n>=5 Euclidean planar GP points (no three collinear/no four concyclic), R their globally largest circumradius, and G the graph of radius-R triangles, adjacency by shared edge. Earlier results established: all maximum triangles are strictly obtuse; every shared chord has two distinct radius-R circumcenters mirrored in the chord; if a shared side is longest in either triangle it is longest in BOTH (previous archive's Section 6). Recall for any X not on the two circles or chord, r_ABX<R iff X lies in exactly one open radius-R circumdisk through AB, and >R iff it lies in both or neither.

## Exact interior count identity

For T in G let I(T) be the number of points of S strictly inside its circumdisk, not counting its three boundary vertices (0<=I<=n-3).

Take a dual edge T=ABC, T'=ABD. For any outsider X not A,B,C,D, its radius r_ABX is strictly less than R: equality would put X on one of the two circumcircles, making four concyclic. It is inside exactly one of the two open disks. There are n-4 such outsiders.

For the third vertices C,D: a point on the minor arc AB of its own circle lies strictly in the other disk; a point on the major arc lies strictly outside the other disk (centers mirror about AB). This follows also by comparing circle squared distances, whose difference is proportional to signed distance from line AB. Since all T are strictly obtuse, C is on the minor arc iff AB is its longest side (angle ACB obtuse). Reciprocity implies C and D are either BOTH inside the other's disk (shared longest side) or BOTH outside (shared short side). Mark the dual edge b=1 in the former case, b=0 in the latter.

Therefore
   I(T)+I(T') = n-4+2 b(T,T').

When n is odd this sum is odd on every dual edge. Color each face by parity of I(T). **The entire maximum-radius dual graph is bipartite for odd n, including n=13.** This is stronger than merely no odd dual cycles on proper supports; it eliminates all odd dual cycles regardless of support size. It applies to every hypothetical counterexample and even to arbitrary GP sets of odd size. No assertion of complete conjecture.

## Heights, marks, and topology

The long-side edges b=1 form a matching, and every face has at most two short-side edges, so the short-edge subgraph has maximum degree two. On an even dual cycle, subtract alternating interior-count identities: its marked edges occur equally often in the two alternating edge classes. Equivalently, orient bipartition U,V and give U-faces height I, V-faces height n-4-I. Short edges join equal heights and long edges join U at height exactly 2 greater than V. In particular no long edge has endpoints joined by a path consisting only of short edges. This gives exact integer constraints on all possible max-color dual graphs. (The chosen bipartition can be reversed componentwise.)

Moreover C,D lie on opposite sides of AB: when both minor arcs they lie on opposite sides of the mirrored centers, when both major arcs likewise. Orient every face counterclockwise in the actual plane. Orientations induced on every shared edge are opposite. Thus the split 2-manifold of the preceding archive is orientable. At odd n it has no interior split vertices and nonempty boundary. For cycle rank r=1 it must be an annulus, NOT a Mobius band. For r=2 it has chi=-1 hence either genus zero with 3 boundary components or genus one with 1 boundary component. The abstract split surface need not embed globally; nonadjacent triangles might overlap. Do not conflate this rank with coordinate trdeg.

Every maximum triangle ABC also has no fourth input point in its (open) triangular interior. If obtuse at C, longest AB, the whole triangle lies in the original circumdisk and the reflected disk through AB (A,B boundary, C strictly inside reflected disk), and its open interior is strictly inside both by strict convexity. X in the open triangle would make r_ABX>R. This is an empty Euclidean triangle assertion, not an empty circumdisk claim or a proof of pairwise disjoint interiors.

## Per-vertex prescribed-bit rule (all components, not just a cycle)

For each input X, let G_X be the induced subgraph on radius-R triangles not containing X. The bit i_X(T) indicates whether X is strictly inside T's circumdisk. On edges of G_X, bits differ (as above). If edge T,T' has X in T but not T', then X is the third vertex of T opposite their shared chord; hence i_X(T')=b(T,T'). Thus every component of G_X must admit a proper 2-coloring respecting all prescribed bits dictated by long-side edge marks.

On an induced dual cycle of length k, a consecutive gap of g faces not containing X between two faces containing X has bounding edge marks b_left,b_right satisfying b_left XOR b_right=(g-1) mod 2. This gives an easy independent necessary parity check alongside the previous alternating-affine center equations. It is weaker than proving realizability.

Exploratory exact normalized cycle scan included in this archive (not needed for the proof): enumerate induced dual face cycles (first two triplets normalized 012,013, further vertices numbered in first-occurrence order; may include duplicates under residual relabeling) of lengths 3--10, excluding common-apex cycles, odd cycles with outsider, direct even affine dependence on <=3 vertices, inconsistent prescribed-bit/matching marks. Counts respectively length6: 2 common-apex, 12 affine, 4 new side-parity exclusions, 14 remaining; length8: 2 common-apex, 88 affine, 284 side-parity exclusions, 2 remaining; length10: 2 common-apex, 730 affine, 7304 side-parity exclusions, 412 remaining. Odd cycles already forbidden independently by parity theorem. These are counts of normalized sequences, not isomorphism classes, and surviving assignments are abstract, NOT real max configurations.

## Next
Use the new bipartite + long-edge/height constraints to screen radius-class candidates from concrete geometries; the strongest remaining question is whether max class has any dual cycles at all or whether empty triangles are globally nonoverlapping. Do not assume those stronger conclusions. Pure mixed classes have no dual edges, hence the theorem alone does not eliminate the remaining pure-mixed high-class cap14 profiles. No stop gate reached.
