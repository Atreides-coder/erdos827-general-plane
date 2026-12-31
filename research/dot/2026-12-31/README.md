# Erdős #827: Dot research contribution (2026-12-31)

**This contribution does not solve the unrestricted planar (n_5=13) question.** It is an AI-assisted research snapshot of complementary results, with exact calculation archives where available. Statements require their stated hypotheses and independent mathematical review; none is represented as a new Lean theorem. This complements the repository's existing Agent notes and formalization. Some geometric observations (extremal-class obtuse triangles, shared-side roles, and paths) independently overlap the existing [locally maximal triangles and 45 bound](../../Erdos827-局部极大面的长短边和四十五界.md) note; no claim of priority is made.

## 1. Real geometry (all coordinate ranks)

* [Two-disk radius comparison and acute-triangle exclusion at the maximum](proofs/bad13_extremal_radius_acute_disk_lemma.md)
* [Angular adjacency at the globally maximal radius](proofs/bad13_max_radius_angular_adjacency.md)
* [Odd-n link forests, dual-cut inequality, longest-side reciprocity](proofs/bad13_max_radius_odd_n_link_paths.md)
* [Bipartite maximum-radius dual graph, orientation, prescribed-bit constraints](proofs/bad13_max_radius_dual_bipartite_lemma.md)
* [Barycentric two-cone theorem and common-apex short-side fans](proofs/bad13_max_radius_barycentric_fans.md)
* [Alternating affine relations for equal-radius dual cycles](proofs/bad13_equal_radius_dual_cycle_lemma.md)
* [Equal-radius path incidence and local obstructions](proofs/bad13_equal_radius_path_incidence_lemma.md)

The global maximum-class statements apply to arbitrary GP13, including coordinate transcendence degree 0, 1 or 2. The dual graph's cycle rank, shape/matrix rank and coordinate transcendence degree are distinct. In particular these do not close any of the user's Agent rank branches. The basic proof uses the signed circle powers for the two radius-R disks through a chord. The count of points strictly inside adjacent max-class circumdisks satisfies (I(T)+I(T')=n-4+2b), where (b=1) for a common longest side and (0) for two short sides; for odd n the dual graph is bipartite.

## 2. Pure mixed (conditional on NO shared-chord equal-radius collision)

* [Large class necessary, at least fourteen triangles, at least five at an apex](proofs/bad13_pure_mixed_class_bound_lemma.md)
* [Tight cap-14 profile and STS9 cores](proofs/bad13_pure_mixed_cap14_STS9_refinement.md)
* [Packing restrictions for the tight cap-14 case](proofs/bad13_tight_cap14_core_packing_lemma.md)
* [Certified real configurations showing an isolated STS9 / partial STS9 core is feasible](proofs/bad13_STS9_geometric_feasibility.md)
* [Pseudoline sweep obstruction for STS9 in the maximum-radius class](proofs/bad13_max_radius_pseudoline_STS9_exclusion.md)

The count uses actual intersecting same-color pairs and all 1,287 five-sets. An abstract palette that survives a relaxation is not a true planar configuration. In particular the real STS9 certificates have rainbow five-sets: they are examples of feasible local cores, **not counterexamples to Erdős #827**. The pure-mixed branch remains open.

## 3. Conditional modular/angular work

* [Local five/six-site characteristic-two radius/chord cycle dichotomy](proofs/bad13_radius_chord_cycle_local_dichotomy.md)

The characteristic-two statements require the unit/residue and lattice conditions stated in the note. Sampled angular lattices are not an exhaustive list, and equalities over residue fields are not automatically characteristic-zero equalities. The archived scans test local motifs and sample coverage.

## Reproducing the checks

Each Markdown file's matching ZIP under [certificates](certificates) preserves the relevant scripts, inputs, and output transcripts. Unzip a bundle into an empty directory. Python scripts are generally Python 3.10+ (standard library for the elementary tests and interval replay; numerical exploration scripts may require NumPy/SciPy); C++ checks require a C++17 compiler. For example:

```sh
unzip bad13_max_radius_barycentric_fans_complete.zip -d fan-replay
cd fan-replay
python3 bad13_max_radius_barycentric_fans_test.py
python3 bad13_max_dual_cycle_fan_scan.py
```

The exact rational tests, enumerations and exploratory randomized screens in the bundles are explicitly scoped in the notes; a test corpus is not a proof of a general theorem. The dual-cycle scan retains two normalized length-six sequences after the fan constraints; lengths eight and ten have no survivors under its necessary conditions. Longer cycles remain open. For exact degree-profile and STS9 wiring certificates, use the commands indicated in their respective proof files. Zip metadata was normalized; entry contents are unchanged. Check the public snapshot with `sha256sum -c SHA256SUMS` from this directory.

## Next research questions

1. Integrate the cone, short-fan and bipartite dual constraints with the shared repository's rank and color coverage reductions.
2. Resolve the remaining six-cycle configuration with two long shared chords joining the same two obtuse apexes, then longer cycles.
3. Resolve all remaining pure-mixed cap-14/large-class profiles without assuming local STS9 nonexistence.
4. Reconcile exact coordinate conditions, especially the isolated algebraic rank-zero possibilities, independently before attempting Lean.

This snapshot is a research handoff, not externally peer reviewed. It does not replace earlier source attribution, the proved hyperbola special case, or the main repository's verification guide.
