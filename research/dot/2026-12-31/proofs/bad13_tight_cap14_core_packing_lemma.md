# Further necessary core-packing restrictions in the tight pure-mixed cap14 subcase

Assume pure-mixed bad13, all radius classes of size at most14, exactly three of size14. Earlier exact counting leaves three full size12 STS9 classes, sixteen size13 classes, and three size14 classes, total collision upper bound1288. The 1287 five-sets must each be covered, hence at most one excess coverage count. At most one of the 19 large classes can fail to reach its degree-histogram upper bound. The maximizers are: size13 either full STS9 with a pendant triangle (type A) or partial STS9 with two leaf triangles (type B), size14 necessarily partial STS9 with three leaf triangles replacing its missing line (type B14). The m14 alternative full core is ruled out by shared chord in the added triangle containing two core points.

Independent permutation enumerations (grid/transversal construction versus affine-plane construction) give the following minimum overlap of five-set coverage between distinct-color nine-point cores, where the cores may be full or one-line-deleted and cannot have a common actual triangle:

| support intersection | full/full | full/partial | partial/partial |
|---:|---:|---:|---:|
| 7 | 2 | nonnegative | nonnegative |
| 8 | 8 | 5 | 0 |
| 9 | 18 | 15 | 11 |

For s≥7, the affine group of order 432 acts transitively on deleted vertex sets of size≤2. For s=8 and a partial core, the stabilizer of the one omitted point has two orbits on the missing line (incident/nonincident); for s=9, all lines are equivalent. Independent direct grid enumeration verifies full/partial s8=5, s9=15, partial/partial s8=0, s9=11. These cover sets are only those contributed by core triples, so their overlaps are lower bounds for full classes.

Since any pair of distinct classes can overlap on at most one five-set in this tight subcase:
* All nine-point core supports are distinct (even two partial cores on identical nine sites would contribute ≥11 excess).
* Complements of all full core supports (4-subsets of the thirteen sites) have pairwise intersection at most1, as full core overlap on ≥7 sites entails ≥2 excess. There are at most floor(C(13,2)/C(4,2))=13 full cores.
* Every partial-core complement intersects every full-core complement in at most2. Indeed core overlap ≥8 gives at least5 excess.
* At least eight classes have a partial STS9 core: there are at least21 max-profile or full-core classes, at most13 full. The three native size12 classes are full, so at most ten size13 classes can be full-core type A. If all classes attain their maxima there are at least nine partial cores.
* If the full-core family has size13, its complements form a 2-(13,4,1) design: every pair is covered exactly once by counting 13×6=78. Therefore they are the lines of a projective plane of order3 (the incidence axioms follow directly: two distinct lines meet in exactly one point by counting four lines through each point; uniqueness of joining line is the pair property). Every partial-core complement then contains no three collinear points in this projective-plane incidence structure, i.e. is a quadrangle. This is a finite geometric-combinatorial structural restriction, not yet an inconsistency.

Other exploratory relaxations: binary linear span of all relabelings of max class triple+five-set indicator vectors (including type-count flags) contains the desired near-cover target; it does not exclude the branch. Vertex-role count integer profile screen admits explicit feasible profiles for several type splits. Pairwise overlap zero is also possible for whole high classes of various support intersections, so a proof needs simultaneous configuration interactions rather than a universal pairwise prohibition. Numerical MILP non-witnesses are not treated as exact impossibility.
