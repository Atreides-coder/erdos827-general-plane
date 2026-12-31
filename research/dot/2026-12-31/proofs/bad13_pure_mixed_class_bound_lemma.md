# Necessary large equal-radius class in a hypothetical pure-mixed bad13

A pure-mixed configuration means no two equal-circumradius triangles share a chord (each radius class is a linear 3-uniform hypergraph). This is a restriction, not known to hold for every hypothetical bad13.

Let its classes have sizes m_i and degrees d_{i,v}. A same-class pair of triangles inside a five-set must meet in exactly one vertex, since a shared chord is forbidden and disjoint triples need six sites. Each such intersecting pair covers exactly one five-set, namely its union. Therefore absence of rainbow five-sets requires

`Σ_i M_i ≥ C(13,5)=1287`, where `M_i=Σ_v C(d_{i,v},2)` and `Σ_i m_i=C(13,3)=286`.

For one linear class, each chord appears at most once, so d_v≤6. The leave graph of unused chords is simple with degrees 12−2d_v, and there are 78−3m unused edges. For any subset of s vertices, let t_j count its class triangles using exactly j vertices from that subset. Necessarily t_j≥0 integral, Σt_j=m, Σj t_j=Σd_v over the subset. Chord capacities imply t_2+3t_3≤C(s,2), 3t_0+t_1≤C(13−s,2), and 2(t_1+t_2)≤s(13−s). These are purely necessary constraints; no sufficiency is assumed.

Exact degree histogram enumeration under these necessary tests and the elementary bound M_i≤C(m_i,2) gives the upper bounds (m=1,...,26):

`0,1,3,6,10,15,21,24,30,37,45,54,58,66,75,84,94,102,111,121,132,141,153,166,180,195`.

An independent replay uses histogram recursion, Havel–Hakimi rather than Erdős–Gallai for leave graphicality, and bit-plane subset-sum testing. Both independently reproduce all degree counts and bounds. Exact unbounded knapsack on total 286 triangles shows that with every class size≤13, the upper bound on total coverage is 1282 <1287. (Even omitting the cut conditions gives the same cap-13 maximum.) Thus **at least one radius class has 14 or more triangles**. Such a class spans at least 11 sites: on ≤10 sites a linear class has degree≤4 and hence ≤floor(10×4/3)=13 triangles.

Moreover at least one class simultaneously has m≥14 and some degree≥5. Otherwise every class of size≤13 has M≤(9/2)m by the bound above, and every larger class has all d≤4, so M≤(3/2)Σd=(9/2)m. Total coverage could reach 1287 only with equality in every class. For m≤13 equality occurs only at m=12, with nine vertices of degree4 and four of degree0 (Steiner triple system on 9 sites); for m≥14 equality forces every nonzero degree4, hence m divisible by4. All m would then be divisible by4, contradicting total286. The high-degree vertex in the required class is the common apex of at least five same-radius triangles with pairwise disjoint other-vertex pairs.

Optional further consequence of the same bound: if no class exceeds 14, at least two 14-triangle classes are necessary (exact knapsack; one cannot reach 1287). This is not an exclusion of the pure-mixed branch; it identifies the geometric configurations that must be targeted next. The unrestricted problem still permits shared-chord collisions.
