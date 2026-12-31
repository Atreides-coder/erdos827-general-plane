# Circumcenter path reflection: additional real-geometry no-four-concyclic obstruction

For distinct equal-radius GP triangles sharing a chord ab, their centers satisfy `C_i+C_j=P_a+P_b`. Along a path of m such shared-chord transitions from triangle T_0 to T_m, with S_i=P_a+P_b for the i-th chord (zero-based),

`C_m = (-1)^m C_0 + Σ_{i=0}^{m-1} (-1)^{m-1-i} S_i`.

If the alternating chord sum equals `P_b - (-1)^m P_a` for any vertex a of T_0 and a site b outside T_m, then

`C_m - P_b = (-1)^m (C_0 - P_a)`.

The norm on the right is the common circumradius, so the left implies that b lies on the circle of T_m. This contradicts no four concyclic. The conclusion uses no modular reduction, algebraic coordinates hypothesis, or coordinate rank assumption. The path need not be a cycle and may be a tree of triangle-adjacencies; the preceding dual-cycle condition alone cannot see this obstruction.

Example: equal-radius triangles `025,125,123,134,034,046` form a path with shared chords `25,12,13,34,04`. For these five transitions the alternating sum is `(P2+P5)−(P1+P2)+(P1+P3)−(P3+P4)+(P0+P4)=P0+P5`. Thus `C_046 − P5 = −(C_025 − P0)`, and the four distinct sites 0,4,5,6 are concyclic. This six-triangle pattern on seven sites is impossible. The exact connected-class orbit census (edge cap and tetrahedron closure, up to six triangles on seven sites) finds this pattern, orbit size 5040; the five/six-site scans found no new path incidence obstruction after prior affine-cycle exclusions.

The result was found by a more general Gram linear algebra representation: choose a free root center for each connected equal-radius triangle component, express remaining centers by affine reflection, and impose the linear equations in Gram entries `|C_T−P_a|²=R_class²`. The forbidden pattern's decisive equation is in fact an identity of affine center differences, so no PSD or numerical solver is needed. The direct path proof subsumes this discovery and permits exact coefficient verification. Gram scripts and exploratory local orbit outputs are included for reproducibility; they are not claimed to prove global exclusion.

Application to 125 sampled angular-rank73 radius partitions: among proposed pairwise class merges with a shared chord, after skipping edge-cap/tetrahedral/fixed-apex four-cycle and prior affine-cycle obstructions, 960 further class merges are impossible (29 distinct labeled unions). Each has an independently verified explicit path and exact initial RH class membership. Combined with the previous 62 dual-cycle exclusions, all 1,022 pruned merges occur as candidates for uncovered five-sets, eliminating 6,415 occurrences of candidate triangle-pair collisions. The strongest simple edge-cap-only uncovered five-set screen drops from 24–27 to 23–26 alternatives; no empty cover found. This is a reusable real-geometry obstruction, not the unrestricted theorem or a full proof for the samples.
