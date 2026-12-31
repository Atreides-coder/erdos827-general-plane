# Extremal-radius link forests and dual-cut inequalities (2026-12-31)

Scope: exact paper-only necessary conditions for unrestricted Euclidean GP point sets (no three collinear, no four concyclic), including coordinate trdeg 0/1/2. No claim to have proved Erdős 827 or exhausted any low-rank branch.

## 1. Chord realization at an apex

Fix Q and radius R. Translate Q to 0. For a point P with 0<|P|<2R let L_P be its perpendicular bisector with Q, and let C_P be its closed chord in the disk |x|<=R. For P,T distinct, the bisector lines intersect uniquely at circumcenter O of QPT (no three collinear). Consequently C_P and C_T cross transversely in their interiors iff r(QPT)<R; they share a boundary endpoint iff r(QPT)=R; otherwise they are disjoint. There are no coincident lines or three coincident endpoints: the latter would put Q and three other points on one circle, forbidden by GP. Every endpoint therefore belongs to at most two chords.

For maximum R and n>=4, all pair distances are strictly below 2R. They cannot exceed 2R by the extended sine rule. If a diameter pair has length 2R, every triangle through that pair has radius R and its circumcenter is their midpoint, making four points concyclic. Thus all n-1 chords exist and any two meet, either by interior crossing or shared endpoint.

## 2. Link cycles at maximum R are impossible for odd n

Define the link graph at Q on the other n-1 points by P~T iff r(QPT)=R. Its maximum degree is two because each of the two endpoints of C_P permits at most one other chord. In any cycle of length l, the l distinct chords form a cyclic sequence of segments whose consecutive segments meet at their endpoint. All l polygon vertices are distinct: any third chord sharing an endpoint violates GP. Nonconsecutive chords cross strictly because a cycle vertex already has degree two. No other chord can share any endpoint of a cycle chord.

If l is even, fix one edge e of that polygon. The other l-2 vertices alternate sides of the line through e, since successive edges joining them all cross e in their interiors. None is on the line (all vertices lie on a circle and e joins two distinct points). So exactly (l-2)/2 vertices lie on either open side. Each edge must join opposite vertices in the cyclic order of the l polygon vertices, distinct from the ordering of traversal. Each vertex has only one opposite partner, contradicting its two incident edges. Hence no even cycle.

If l is odd and an extra chord exists, it must cross every polygon edge in its interior. The extra chord's line passes through no polygon vertex; since its endpoints lie on the same circle, a line through a polygon vertex would make that vertex an endpoint shared with a cycle chord, forbidden. The signs of its linear equation at the polygon vertices would have to alternate along an odd cycle, impossible. Thus an odd cycle can occur only when it uses every one of the n-1 chords. In particular for odd n no link cycle is possible. For n=13 every maximum-radius link is a disjoint union of paths and isolated vertices.

The proof does not rely on a prior angular-adjacency lemma or on numerical geometry.

## 3. Odd link cycles force larger-radius triangles at any radius

If R is not maximal and a link cycle has odd length l, its chords still exist: any diameter pair on such a cycle would force that unique chord center to be shared by the two neighbors, violating GP. For any outsider X at the same apex Q, |QX|<2R gives a chord that cannot meet cycle endpoints (would violate degree two). Its line cannot cross all l edges of the odd cycle by parity. Thus at least one of the l triangles QXP has radius >R. If |QX|>=2R, the sine rule gives >=R on every such triangle. Equality would give an extra link edge at a cycle vertex, impossible; hence all l are >R. Consequently an odd link cycle requires at least n-1-l distinct larger-radius triangles at Q. For two disjoint odd link cycles of lengths l,m, each chord in either misses at least one in the other; at least max(l,m) distinct larger-radius cross-triples follow. This is a necessary condition even without a maximum assumption.

## 4. Topological splitting of a same-radius dual component

Each radius-R class triangle has three edges. No edge belongs to more than two triangles of this class, as there are at most two radius-R circumcenters through an edge, each allowing only one extra point. For a connected component in the triangle dual graph (adjacency = shared edge), glue abstract faces along their common edges, then split each input vertex according to connected components of its incident triangle link. Each split vertex has a path or cycle link (an isolated link edge is a path), so this is a compact connected triangulated 2-manifold, possibly with boundary, interpreted as a triangle gluing / Delta-complex. For F faces and e shared edges, dual cycle rank r=e-F+1, boundary edge count B=3F-2e=F+2-2r, and E'=3F-e. With I interior split vertices (cycle links), V'=B+I and Euler characteristic chi=1-r+I. For a nonempty boundary, chi<=1 gives I<=r.

For maximum R and odd n, Section 2 implies I=0. Each component has nonempty boundary, V'=B, chi=1-r. At r=0 it is a disk; at r=1 it is an annulus or Mobius band. Here r is dual graph cycle rank, NOT necessarily the rank in the user's other agent or the coordinate transcendence rank.

## 5. Dual-cut inequality for arbitrary R

For each shared chord AB of a radius-R class, let O_+,O_- be its two centers. They are distinct (otherwise four concyclic). Write A=(-a,0), B=(a,0), O_+=(0,h), O_-=(0,-h) with h>0, h^2=R^2-a^2. If X=(x,y) is not in the two corresponding class triangles, y!=0. Set f_+=(x^2+y^2-a^2)-2hy, f_-=(x^2+y^2-a^2)+2hy. Then
    r(ABX)^2 - R^2 = f_+ f_-/(4y^2).
No f is zero, since the third point of either original triangle plus X would give four concyclic. Thus r(ABX)>R if X lies in both open circumdisks or in neither, and r(ABX)<R iff X lies in exactly one.

For an arbitrary X in the full point set, take G_X, the induced graph of the class triangle dual graph on triangles not containing X. Partition its vertices by whether X is in their open circumdisk. Each edge outside the cut gives a distinct larger-radius triangle ABX (an edge AB identifies at most one dual edge). Therefore the number of larger-radius triangles containing X is at least |E(G_X)|-MaxCut(G_X). Summing this over X and dividing by three (each larger triangle counted at most three times) yields a global lower bound on the number of strictly larger triangles. One can instead use per-apex bounds or count distinct witnesses explicitly across classes. This is a rank-independent exact geometric-to-combinatorial cut constraint, not simply a SAT relaxation.

In particular any odd dual cycle supported on s input points forces at least n-s larger triangles, one for each outsider. A monochromatic K4 (all four triangles same radius) has dual K4, whose cut sizes 0,3,4 imply each outsider forms exactly 6,3,2 larger-radius triples respectively with its six core pairs. In GP13 such a K4 forces >=18 larger triangles. This elaborates the odd-link rule, including 3-cycles (indeed if Q=0 and link 3-cycle centers A,B,C, its neighbor points are A+B,B+C,C+A; their triangle has circumcenter A+B+C and radius R). In particular no maximum class can contain a monochromatic K4 if n>=5.

## 6. Longest shared side reciprocity for the maximum class, n>=5

Use the earlier proved global maximum triangle is strictly obtuse. Let ABC be such a triangle, obtuse at C and longest side AB, with circumcenter 0 and radius scaled to 1. C lies on the open minor arc AB, hence after rotation C=(1,0), A=(cos(alpha),sin(alpha)), B=(cos(beta),-sin(beta)) for alpha,beta>0, alpha+beta<pi (swap A,B if needed). The reflected circumcenter across AB is A+B; suppose ABD has the same maximum radius and D != C. Then D lies on the circle around A+B and not on the original circle (GP).

If D is outside the original disk, the two-disk identity of Section 5 (valid with equality as well) and both r(ACD),r(BCD)<=1 force D into the two closed reflected disks around A+C, B+C. Comparing squared distances with |D-A-B|^2=1 gives
    (D-A).(C-B)>=0,  (D-B).(C-A)>=0.
Set H=A+B+C. Since (H-A).(C-B)=(B+C).(C-B)=0, and likewise for H-B, these inequalities become (D-H).(C-B)>=0 and (D-H).(C-A)>=0. The vector C is a strict positive combination of C-A,C-B: sin(beta)(C-A)+sin(alpha)(C-B)=[sin(beta)(1-cos(alpha))+sin(alpha)(1-cos(beta))]C. Thus (D-H).C>=0. But H=A+B+C is the unique supporting point of the disk centered A+B in direction C. Therefore D=H. This makes a monochromatic K4, impossible at maximum R by Section 5 when n>=5. Hence D must be inside the original disk. On the reflected circle, this is precisely the open minor arc AB, so ABD is obtuse at D and AB is also its longest side. (Reflection swaps the centers and the minor arcs on opposite sides of AB.) Thus whenever the longest side is shared within maximum class, it is the longest side of BOTH triangles.

Consequently marked longest-side dual edges form a matching; every other dual edge joins two short sides. This can be enforced in any maximum-color SAT/geometry test, independently of coordinate rank.

## Next steps

Use the actual dual graph and per-apex link constraints together with maximum-class sweep/pseudoline restrictions. Add dual-cut lower bounds to ordered palette/coverage feasibility; do not assume graph cycle rank equals coordinate trdeg or the user's agent matrix rank. No unrestricted proof or exact counterexample yet.
