# Maximum radius: two barycentric cones, and common-apex short-side fans
2026-12-31. Rank-independent exact paper proof, for any Euclidean GP set of n>=5 points. Earlier established every global maximum circumradius triangle is strictly obtuse. No complete Erdős 827 proof yet.

## 1. Two open cones, with disk membership distinguished

Let ABC have globally maximum circumradius R and be obtuse at C. Normalize R=1 and circumcenter O=0. For any point X distinct from A,B,C, let x,y,z be its affine barycentric coordinates relative to ABC, x+y+z=1. No coordinate vanishes (no three collinear), and X is not on the circumcircle (no four concyclic).

Put f(X)=|X|^2-1. For each side AB, BC, AC, its reflected radius-one circle center is A+B, B+C, A+C respectively. Define f_AB(X)=|X-A-B|^2-1 and similarly. Then f_AB-f is affine, vanishes on line AB, so equals k_C z, where k_C=f_AB(C). Since C lies on the open minor arc AB of its own circumcircle, it is strictly inside the reflected disk; thus k_C<0. For BC and AC, the opposite vertices A,B lie on the major arcs (acute at A,B), hence k_A=f_BC(A)>0 and k_B=f_AC(B)>0. Equivalently
    f_AB=f+k_C z,  f_BC=f+k_A x,  f_AC=f+k_B y.
These signs can also be derived from the identity k_C=2(A-C).(B-C), with corresponding cyclic formulas; check |C-A-B|^2-1=2(A-C).(B-C) since |A|=|B|=|C|=1.

The two-disk identity for radius comparison says f(X) f_AB(X)<=0, f(X) f_BC(X)<=0, f(X) f_AC(X)<=0, since all three radii through X and a side are <=1. Equality allowed on a reflected circle, but f!=0.
* If f<0, the other three f_side>=0; using k_C<0, k_A,k_B>0 yields strictly x>0,y>0,z<0.
* If f>0, the other three f_side<=0, giving strictly x<0,y<0,z>0.

Thus EVERY other input point lies in one of these two open barycentric cones: on the side beyond AB if inside the circumdisk, or beyond obtuse apex C (negative coefficients at A,B) if outside the circumdisk. These are necessary, not sufficient radius constraints. In particular angles at A,B cannot contain another neighbor direction in the projective interior sector; at C all other projective directions ARE in the interior sector.

## 2. Shared short sides force the SAME obtuse vertex

Let ACD be another globally maximum-radius triangle sharing AC with ABC obtuse at C. The reflected circle through AC is centered A+C; D lies on it by GP. Previous longest-side reciprocity says AC is short in both. Let x,y,z be D's barycentric coordinates in ABC. Since f_AC(D)=0 gives f(D)=-k_B y, the case f(D)<0 would give y>0 and place D on the same side of AC as B. But adjacent max triangles have third vertices on opposite sides (both major arcs on mirrored circles for shared short side). Therefore f(D)>0, y<0, and by Section 1 x<0,z>0.

Alternatively, because B lies on a major arc AC, and reciprocity makes D also on a major reflected arc, both third vertices lie OUTSIDE the other's circumdisk, directly giving f(D)>0.

Solve D=xA+yB+zC for B:
    B=(-x/y) A + (-z/y) C + (1/y) D.
In ACD the coefficients at A,D are negative and at C positive. By Section 1 applied to ACD with outsider B (which is outside the circumdisk of ACD), the positive coefficient must be at its unique obtuse vertex. Thus ACD is also obtuse at C. This applies to any shared short side (swap A,B if needed).

## 3. Consequences for maximum class dual graphs

Delete the dual edges corresponding to shared longest sides, which form a matching (previous archive). Each remaining short-edge component has a single common obtuse apex. Every such dual component is a chain of adjacent triangles about that apex: along each edge of the chain the obtuse apex is retained. The short-edge graph has maximum degree two. A cycle would give a cycle in the maximum-radius link at this apex, which is impossible for odd n by the earlier convex-chord theorem. Thus for GP13 **the short-edge graph is a linear forest, each nontrivial component a fan of triangles with common obtuse vertex**. In combination with bipartition and the inside-count identity, a max class dual cycle must use at least two long edges (equally many in alternate positions) and cannot consist entirely of short edges.

The common-apex statement is purely geometric and valid also for even n>=5; the forest conclusion uses odd n. The split surface of maximum class is orientable, no interior vertex for n odd. No conclusion that different short fans are pairwise disjoint as embedded planar regions or that distinct fan components have distinct apex labels. Likewise no assertion that all dual cycles are absent.

## 4. Additional consequence for a long shared side

If ABC and ABD share their longest side AB, then D lies in ABC's inside-disk cone x,y>0,z<0. Therefore segment CD intersects the open segment AB: choose along CD the point of barycentric z-coordinate zero, whose other two coordinates are strictly positive. Likewise every input point outside these four lies on either the C-side or D-side of AB; on the C-side it must be in ABC's beyond-C cone (x,y<0,z>0), and on D-side it must be in ABD's beyond-D cone. This follows from Section 1 for both triangles. Such a pair imposes tighter global cones on all remaining points. Whether multiple long shared sides can join the same pair of distinct obtuse apexes is not resolved here.

## Next
Use the short-edge common-apex linear-forest condition to further screen the induced dual cycle survivors from prior archive, treating edge marks as long/short. Test and analyze maximum radius classes beyond pure-mixed; pure mixed has no shared chord so still needs global palette constraints. No stop gate achieved.
