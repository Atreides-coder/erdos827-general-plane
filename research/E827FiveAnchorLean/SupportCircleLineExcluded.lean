module

public import E827FiveAnchorLean.CircleLineCut0
public import E827FiveAnchorLean.CircleLineCut1
public import E827FiveAnchorLean.CircleLineCut2
public import E827FiveAnchorLean.CircleLineCut3
public import E827FiveAnchorLean.CircleLineCut4
public import E827FiveAnchorLean.CircleLineCut5
public import E827FiveAnchorLean.CircleLineCut6
public import E827FiveAnchorLean.CircleLineCut7
public import E827FiveAnchorLean.CircleLineCut8
public import E827FiveAnchorLean.CircleLineCut9
public import E827FiveAnchorLean.CircleLineCut10
public import E827FiveAnchorLean.CircleLineCut11
public import E827FiveAnchorLean.CircleLineCut12
public import E827FiveAnchorLean.CircleLineCut13
public import E827FiveAnchorLean.CircleLineCut14
public import E827FiveAnchorLean.CircleLineCut15
public import E827FiveAnchorLean.CircleLineCut16
public import E827FiveAnchorLean.CircleLineCut17
public import E827FiveAnchorLean.CircleLineCut18
public import E827FiveAnchorLean.CircleLineCut19
public import E827FiveAnchorLean.CircleLineCut20
public import E827FiveAnchorLean.CircleLineCut21
public import E827FiveAnchorLean.CircleLineCut22
public import E827FiveAnchorLean.CircleLineCut23
public import E827FiveAnchorLean.CircleLineCut24
public import E827FiveAnchorLean.CircleLineCut25
public import E827FiveAnchorLean.CircleLineCut26
public import E827FiveAnchorLean.CircleLineCut27
public import E827FiveAnchorLean.CircleLineCut28
public import E827FiveAnchorLean.CircleLineCut29
public import E827FiveAnchorLean.CircleLineCut30
public import E827FiveAnchorLean.CircleLineCut31
public import E827FiveAnchorLean.CircleLineCut32
public import E827FiveAnchorLean.CircleLineCut33
public import E827FiveAnchorLean.CircleLineCut34
public import E827FiveAnchorLean.CircleLineCut35
public import E827FiveAnchorLean.CircleLineCut36
public import E827FiveAnchorLean.CircleLineCut37
public import E827FiveAnchorLean.CircleLineCut38
public import E827FiveAnchorLean.CircleLineCut39
public import E827FiveAnchorLean.CircleLineCut40
public import E827FiveAnchorLean.CircleLineCut41
public import E827FiveAnchorLean.CircleLineCut42
public import E827FiveAnchorLean.CircleLineCut43
public import E827FiveAnchorLean.CircleLineCut44
public import E827FiveAnchorLean.CircleLineCut45

/-! The nine circle-line window constraints force the line point back
onto the original hyperbola. All parameters here are real. -/

@[expose] public section

open EuclideanGeometry
open scoped EuclideanGeometry

namespace E827.FiveAnchor

open Certificate Certificate.Dense

set_option maxRecDepth 32768
set_option maxHeartbeats 0

def linePolynomials : List Coeffs :=
  [[-36,1],[-12,7],[-11,1],[4,1],[9,1],[54,1],[-6,1],[6,1]]

theorem circleLine_eight_candidates {s t : ℝ} (h : CircleLineHits s t) : HasRoot t linePolynomials := by
  obtain ⟨f,hf,hz⟩ := h circleLineWindow1 (by simp [circleLineWindows])
  have keys : circleLineWindow1.candidates circleLineGuards = [cut0Base,cut1Base,cut2Base,cut3Base,cut4Base,cut5Base,cut6Base,cut7Base,cut8Base,cut9Base,cut10Base,cut11Base,cut12Base,cut13Base,cut14Base,cut15Base,cut16Base,cut17Base,cut18Base,cut19Base,cut20Base,cut21Base,cut22Base,cut23Base,cut24Base,cut25Base,cut26Base,cut27Base,cut28Base,cut29Base,cut30Base,cut31Base,cut32Base,cut33Base,cut34Base,cut35Base,cut36Base,cut37Base,cut38Base,cut39Base] := by decide
  rw [keys] at hf
  simp only [List.mem_cons,List.not_mem_nil,or_false] at hf
  have includeRoots {ps : List Coeffs} (hit : HasRoot t ps)
      (ok : ps.all (fun p => linePolynomials.contains p) = true) : HasRoot t linePolynomials := by
    obtain ⟨p,hp,z⟩ := hit
    exact ⟨p,by simpa using List.all_eq_true.mp ok p hp,z⟩
  rcases hf with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
  · exact includeRoots (cut0_root hz h) (by decide)
  · exact includeRoots (cut1_root hz h) (by decide)
  · exact includeRoots (cut2_root hz h) (by decide)
  · exact includeRoots (cut3_root hz h) (by decide)
  · exact includeRoots (cut4_root hz h) (by decide)
  · exact includeRoots (cut5_root hz h) (by decide)
  · exact includeRoots (cut6_root hz h) (by decide)
  · exact includeRoots (cut7_root hz h) (by decide)
  · exact includeRoots (cut8_root hz h) (by decide)
  · exact includeRoots (cut9_root hz h) (by decide)
  · exact includeRoots (cut10_root hz h) (by decide)
  · exact includeRoots (cut11_root hz h) (by decide)
  · exact includeRoots (cut12_root hz h) (by decide)
  · exact includeRoots (cut13_root hz h) (by decide)
  · exact includeRoots (cut14_root hz h) (by decide)
  · exact includeRoots (cut15_root hz h) (by decide)
  · exact includeRoots (cut16_root hz h) (by decide)
  · exact includeRoots (cut17_root hz h) (by decide)
  · exact includeRoots (cut18_root hz h) (by decide)
  · exact includeRoots (cut19_root hz h) (by decide)
  · exact includeRoots (cut20_root hz h) (by decide)
  · exact includeRoots (cut21_root hz h) (by decide)
  · exact includeRoots (cut22_root hz h) (by decide)
  · exact includeRoots (cut23_root hz h) (by decide)
  · exact includeRoots (cut24_root hz h) (by decide)
  · exact includeRoots (cut25_root hz h) (by decide)
  · exact includeRoots (cut26_root hz h) (by decide)
  · exact includeRoots (cut27_root hz h) (by decide)
  · exact includeRoots (cut28_root hz h) (by decide)
  · exact includeRoots (cut29_root hz h) (by decide)
  · exact includeRoots (cut30_root hz h) (by decide)
  · exact includeRoots (cut31_root hz h) (by decide)
  · exact includeRoots (cut32_root hz h) (by decide)
  · exact includeRoots (cut33_root hz h) (by decide)
  · exact includeRoots (cut34_root hz h) (by decide)
  · exact includeRoots (cut35_root hz h) (by decide)
  · exact includeRoots (cut36_root hz h) (by decide)
  · exact includeRoots (cut37_root hz h) (by decide)
  · exact includeRoots (cut38_root hz h) (by decide)
  · exact includeRoots (cut39_root hz h) (by decide)

theorem circleLine_line_square {s t : ℝ} (h : CircleLineHits s t) : t*t = 36 := by
  obtain ⟨p,hp,hz⟩ := circleLine_eight_candidates h
  simp only [linePolynomials,List.mem_cons,List.not_mem_nil,or_false] at hp
  rcases hp with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
  · have base : eval (coordinateAssignment s t) cut40Base = 0 := by
      norm_num [value] at hz
      norm_num [cut40Base,Term.eval,Exponents.eval,coordinateAssignment]
      linarith
    obtain ⟨_,mem,_⟩ := cut40_root base h
    contradiction
  · have base : eval (coordinateAssignment s t) cut41Base = 0 := by
      norm_num [value] at hz
      norm_num [cut41Base,Term.eval,Exponents.eval,coordinateAssignment]
      linarith
    obtain ⟨_,mem,_⟩ := cut41_root base h
    contradiction
  · have base : eval (coordinateAssignment s t) cut42Base = 0 := by
      norm_num [value] at hz
      norm_num [cut42Base,Term.eval,Exponents.eval,coordinateAssignment]
      linarith
    obtain ⟨_,mem,_⟩ := cut42_root base h
    contradiction
  · have base : eval (coordinateAssignment s t) cut43Base = 0 := by
      norm_num [value] at hz
      norm_num [cut43Base,Term.eval,Exponents.eval,coordinateAssignment]
      linarith
    obtain ⟨_,mem,_⟩ := cut43_root base h
    contradiction
  · have base : eval (coordinateAssignment s t) cut44Base = 0 := by
      norm_num [value] at hz
      norm_num [cut44Base,Term.eval,Exponents.eval,coordinateAssignment]
      linarith
    obtain ⟨_,mem,_⟩ := cut44_root base h
    contradiction
  · have base : eval (coordinateAssignment s t) cut45Base = 0 := by
      norm_num [value] at hz
      norm_num [cut45Base,Term.eval,Exponents.eval,coordinateAssignment]
      linarith
    obtain ⟨_,mem,_⟩ := cut45_root base h
    contradiction
  · norm_num [value] at hz
    obtain rfl : t = 6 := by linarith
    norm_num
  · norm_num [value] at hz
    obtain rfl : t = -6 := by linarith
    norm_num

theorem circleLine_chart_impossible {S : Finset ℝ²} (gp : InGeneralPosition (S : Set ℝ²))
    (bad : Bad S) (ha : ∀ i, anchor i ∈ S) (s t : ℝ)
    (hp : (supportChart 10 s).toPlane ∈ S) (hq : (supportChart 17 t).toPlane ∈ S)
    (hna : ∀ i, anchor i ≠ (supportChart 10 s).toPlane)
    (hnb : ∀ i, anchor i ≠ (supportChart 17 t).toPlane)
    (hne : (supportChart 10 s).toPlane ≠ (supportChart 17 t).toPlane)
    (offp : (supportChart 10 s).toPlane 0 * (supportChart 10 s).toPlane 1 ≠ 36)
    (offq : (supportChart 17 t).toPlane 0 * (supportChart 17 t).toPlane 1 ≠ 36) : False := by
  have h := circleLine_line_square (fun w hw => circleLine_candidate_zero gp bad ha s t hp hq hna hnb hne offp offq (w := w) hw)
  exact offq (by simpa [supportChart,HPoint.toPlane] using h)

theorem circleLine_pair_impossible {S : Finset ℝ²} (gp : InGeneralPosition (S : Set ℝ²))
    (bad : Bad S) (ha : ∀ i, anchor i ∈ S) {x y u v : ℝ} (hp : xy x y ∈ S) (hq : xy u v ∈ S)
    (hna : ∀ i, anchor i ≠ xy x y) (hnb : ∀ i, anchor i ≠ xy u v) (hne : xy x y ≠ xy u v)
    (offp : x*y ≠ 36) (offq : u*v ≠ 36) (hs : onSupport 10 x y) (ht : onSupport 17 u v) : False := by
  obtain ⟨s,_,ps⟩ := exists_supportChart 10 hs hna
  obtain ⟨t,_,qt⟩ := exists_supportChart 17 ht hnb
  apply circleLine_chart_impossible gp bad ha s t <;> simpa only [ps,qt,xy_zero,xy_one]


def remainingAfterCircleLine : List (SupportID × SupportID) :=
  sameBlockPairs.filter fun ij => ij != (10,17)

theorem remainingAfterCircleLine_count : remainingAfterCircleLine.length = 30 := by decide

theorem remainingAfterCircleLine_complete {S : Finset ℝ²} (gp : InGeneralPosition (S : Set ℝ²))
    (bad : Bad S) (ha : ∀ k, anchor k ∈ S) {i j : SupportID} (hord : i ≤ j) (hb : block i = block j)
    {x y u v : ℝ} (hp : xy x y ∈ S) (hq : xy u v ∈ S)
    (hna : ∀ k, anchor k ≠ xy x y) (hnb : ∀ k, anchor k ≠ xy u v) (hne : xy x y ≠ xy u v)
    (op : x*y ≠ 36) (oq : u*v ≠ 36) (hs : onSupport i x y) (ht : onSupport j u v) :
    (i,j) ∈ remainingAfterCircleLine := by
  apply List.mem_filter.mpr
  refine ⟨ordered_support_pair_mem gp ha hord hb hp hq hna hnb hne hs ht,?_⟩
  apply bne_iff_ne.mpr
  rintro e
  obtain ⟨rfl,rfl⟩ := Prod.mk.inj e
  exact circleLine_pair_impossible gp bad ha hp hq hna hnb hne op oq hs ht

/-- In the original coordinates, the five anchors and these two extra points
already force five distinct-radius points, without a cardinality assumption. -/
theorem circle_diagonal_forces_good_five {S : Finset ℝ²}
    (gp : InGeneralPosition (S : Set ℝ²)) (ha : prescribed ⊆ S) {p q : ℝ²}
    (hp : p ∈ S) (hq : q ∈ S) (hne : p ≠ q)
    (offp : p 0 * p 1 ≠ 1) (offq : q 0 * q 1 ≠ 1)
    (circle : (p 0 - 3/4)^2 + (p 1 + 3/4)^2 = 25/8) (line : q 0 = q 1) :
    ∃ T ⊆ S, T.card = 5 ∧ Erdos827.HasDistinctCircumradii T := by
  classical
  by_contra! noFive
  have bad : Bad S := fun T sub card distinct => noFive T sub card distinct
  let f := scaleEmbedding 6 (by norm_num)
  let V := S.map f
  let u := fun r : ℝ² => 6*r 0
  let v := fun r : ℝ² => 6*r 1
  have cart (r : ℝ²) : f r = xy (u r) (v r) := by
    apply PiLp.ext
    intro i
    fin_cases i <;> rfl
  have member {r : ℝ²} (hr : r ∈ S) : xy (u r) (v r) ∈ V := by
    rw [← cart]
    exact Finset.mem_map.mpr ⟨r,hr,rfl⟩
  have off {r : ℝ²} (h : r 0*r 1 ≠ 1) : u r * v r ≠ 36 := by
    dsimp [u,v]
    intro e
    apply h
    linarith only [show (6:ℝ)*r 0*(6*r 1) = 36*(r 0*r 1) by ring,e]
  have newPoint {r : ℝ²} (hr : r 0*r 1 ≠ 1) (i : Fin 5) : anchor i ≠ xy (u r) (v r) := by
    intro e
    have ai : anchor i 0 * anchor i 1 = 36 := by
      fin_cases i <;> norm_num [anchor,anchorCoords]
    rw [e,xy_zero,xy_one] at ai
    exact off hr ai
  have hg : InGeneralPosition (V : Set ℝ²) := by
    change InGeneralPosition (↑(S.map f) : Set ℝ²)
    rw [Finset.coe_map]
    exact generalPosition_scale (by norm_num) gp
  have hs : onSupport 10 (u p) (v p) := by
    change eval (extendedAssignment (u p) (v p) 0)
      [([2,0,0],1),([1,0,0],-9),([0,2,0],1),([0,1,0],9),([0,0,0],-72)] = 0
    simp [Term.eval,Exponents.eval,extendedAssignment,coordinateAssignment,u,v]
    linarith only [show (6*p 0)^2 + -9*(6*p 0) + (6*p 1)^2 + 9*(6*p 1) - 72 =
      36*((p 0 - 3/4)^2+(p 1+3/4)^2-25/8) by ring,circle]
  exact circleLine_pair_impossible hg (bad_scale (by norm_num) bad)
    (fun i => scaledAnchors_subset ha (anchor_mem_scaledAnchors i)) (member hp) (member hq)
    (newPoint offp) (newPoint offq) (fun e => hne (f.injective ((cart p).trans (e.trans (cart q).symm))))
    (off offp) (off offq) hs ((on_line_iff _ _).mpr (by simp [u,v,line]))

end E827.FiveAnchor
