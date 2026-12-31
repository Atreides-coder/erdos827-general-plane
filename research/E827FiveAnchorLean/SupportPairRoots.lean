module

public import E827FiveAnchorLean.RootPairCover
public import E827FiveAnchorLean.SupportPairs

/-! The root references of the 499 pair rows give actual, uniquely
parameterized finite points on their named supports. -/

@[expose] public section

open scoped EuclideanGeometry

namespace E827.FiveAnchor

open Certificate Certificate.Dense

set_option maxRecDepth 16384
set_option maxHeartbeats 0

theorem chart_den_ne_of_circle_or_line {i : SupportID} (h : i.val < 15 ∨ i = 17) (t : ℝ) :
    (supportChart i t).z ≠ 0 := by
  rcases h with hc | rfl
  · let m := supportModel i
    let a := anchor (chordIndices i).1
    let b := anchor (chordIndices i).2
    let d := direction a b t
    have hi : i ≠ 17 := by intro e; subst i; omega
    have ab : a ≠ b := fun e => (chartTests_checked i hi).2.1 (anchor_injective e)
    have test := circleTest_checked i hc
    change m.xx = m.yy ∧ m.xy = (0,0) ∧ m.xx = (m.xx.1,0) ∧ m.xx.1 ≠ 0 at test
    obtain ⟨he,hm,hn,hx⟩ := test
    have E : m.conic.xx = m.conic.yy := congrArg (QCoeff.atRoot m.sqrt) he
    have M : m.conic.xy = 0 := by
      change QCoeff.atRoot m.sqrt m.xy = 0
      simp [hm,QCoeff.atRoot]
    have X : m.conic.xx ≠ 0 := by
      change QCoeff.atRoot m.sqrt m.xx ≠ 0
      rw [hn]
      simpa [QCoeff.atRoot] using hx
    intro hz
    have e : m.conic.quadratic d.1 d.2 = 0 := by
      simpa only [supportChart,ite_eq_right hi] using hz
    rw [Conic.quadratic,← E,M,zero_mul,zero_mul,add_zero,← mul_add] at e
    have z := (mul_eq_zero.mp e).resolve_left X
    rcases direction_nonzero ab t with hp | hp
    · nlinarith [sq_pos_of_ne_zero hp,sq_nonneg d.2]
    · nlinarith [sq_pos_of_ne_zero hp,sq_nonneg d.1]
  · simp [supportChart]

def hyperbolaDenPoly (i : SupportID) : Coeffs :=
  if i = 15 then [1,6,-1] else [-1,6,1]

theorem chart_den_of_hyperbola {i : SupportID} (hi : i = 15 ∨ i = 16) (t : ℝ) :
    (supportChart i t).z = 162 * value t (hyperbolaDenPoly i) := by
  have coeffs15 : (supportModel 15).xx = (3,0) ∧ (supportModel 15).xy = (2,0) ∧
      (supportModel 15).yy = (-3,0) := by decide
  have coeffs16 : (supportModel 16).xx = (3,0) ∧ (supportModel 16).xy = (-2,0) ∧
      (supportModel 16).yy = (-3,0) := by decide
  obtain ⟨xx15,xy15,yy15⟩ := coeffs15
  obtain ⟨xx16,xy16,yy16⟩ := coeffs16
  rcases hi with rfl | rfl <;>
    norm_num [supportChart,chordIndices,anchor,anchorCoords,SupportModel.conic,
      xx15,xy15,yy15,xx16,xy16,yy16,QCoeff.atRoot,Conic.quadratic,direction,hyperbolaDenPoly] <;> ring

def chartDenCheck (r : PointRef) : Bool :=
  if r.support = 15 ∨ r.support = 16 then
    match endpoint r with
    | some e => decide (0 < e.cover.denominator) &&
      gap (hyperbolaDenPoly r.support) e.band.1 e.band.2 e.cover.denominator
    | none => false
  else true

theorem chartDenCheck_sound {r : PointRef} {e : Endpoint} (he : endpoint r = some e)
    (check : chartDenCheck r = true) {t : ℝ} (ht : t ∈ endpointSet e) :
    (supportChart r.support t).z ≠ 0 := by
  by_cases h : r.support = 15 ∨ r.support = 16
  · rw [chart_den_of_hyperbola h]
    have hc : 0 < e.cover.denominator ∧
        gap (hyperbolaDenPoly r.support) e.band.1 e.band.2 e.cover.denominator = true := by
      simpa [chartDenCheck,h,he] using check
    exact mul_ne_zero (by norm_num) (gap_noroot hc.1 ht hc.2)
  · have c : ∀ i : SupportID, ¬ (i = 15 ∨ i = 16) → i.val < 15 ∨ i = 17 := by decide
    exact chart_den_ne_of_circle_or_line (c _ h) t

theorem pairChartDen_checked : pairRefs.all (fun r => chartDenCheck r.1 && chartDenCheck r.2) = true := by
  decide

theorem pairRefs_sameBlock_checked :
    pairRefs.all (fun r => decide (SameBlockPair r.1.support r.2.support)) = true := by
  decide

theorem chart_toPlane_onSupport (i : SupportID) (t : ℝ) (hz : (supportChart i t).z ≠ 0) :
    onSupport i ((supportChart i t).toPlane 0) ((supportChart i t).toPlane 1) := by
  by_cases hl : i = 17
  · subst i
    simp [on_line_iff,supportChart,HPoint.toPlane]
  · let a := anchor (chordIndices i).1
    let b := anchor (chordIndices i).2
    let F := (supportModel i).conic
    let d := direction a b t
    let Q := F.quadratic d.1 d.2
    let L := F.linearAt (a 0) (a 1) d.1 d.2
    let s := -L/Q
    have hq : Q ≠ 0 := by simpa only [supportChart,ite_eq_right hl] using hz
    rw [onSupport_iff_model,chart_eq_conicSlopePoint hl t hz]
    change F.value (a 0+s*d.1) (a 1+s*d.2) = 0
    have ha : F.value (a 0) (a 1) = 0 := (chord_model_zeros i hl).1
    have he : L+s*Q = 0 := by
      dsimp [s]
      rw [div_mul_cancel₀ _ hq,add_neg_cancel]
    rw [F.expand_line,ha]
    change 0+s*(L+s*Q) = 0
    simp [he]

theorem pair_parameters_realize_supports {r : PointRef × PointRef} (h : r ∈ pairRefs) :
    (r.1.support,r.2.support) ∈ sameBlockPairs ∧
      ∃ e f x y, endpoint r.1 = some e ∧ endpoint r.2 = some f ∧
        x ∈ endpointSet e ∧ y ∈ endpointSet f ∧ value x e.coeffs = 0 ∧ value y f.coeffs = 0 ∧
        (supportChart r.1.support x).z ≠ 0 ∧ (supportChart r.2.support y).z ≠ 0 ∧
        onSupport r.1.support ((supportChart r.1.support x).toPlane 0) ((supportChart r.1.support x).toPlane 1) ∧
        onSupport r.2.support ((supportChart r.2.support y).toPlane 0) ((supportChart r.2.support y).toPlane 1) := by
  have hs := of_decide_eq_true (List.all_eq_true.mp pairRefs_sameBlock_checked r h)
  obtain ⟨e,f,he,hf,⟨x,⟨hx,hpx⟩,_⟩,⟨y,⟨hy,hpy⟩,_⟩⟩ := every_pair_has_unique_real_parameters h
  have hc : chartDenCheck r.1 = true ∧ chartDenCheck r.2 = true := by
    simpa using List.all_eq_true.mp pairChartDen_checked r h
  have zx := chartDenCheck_sound he hc.1 hx
  have zy := chartDenCheck_sound hf hc.2 hy
  exact ⟨mem_sameBlockPairs.mpr hs,e,f,x,y,he,hf,hx,hy,hpx,hpy,zx,zy,
    chart_toPlane_onSupport _ _ zx,chart_toPlane_onSupport _ _ zy⟩

def occupancyBlocks (r : PointRef × PointRef) (i : SupportID) : Bool :=
  decide ((i.val < 15 ∨ i = 17) ∧ (i = r.1.support ∨ i = r.2.support))

theorem occupancyBlockedTargets_count :
    (pairRefs.map fun r => ((List.finRange 18).filter (occupancyBlocks r)).length).sum = 733 := by
  decide

theorem blocked_third_support {S : Finset ℝ²} (gp : EuclideanGeometry.InGeneralPosition (S : Set ℝ²))
    (ha : ∀ j, anchor j ∈ S) {r : PointRef × PointRef} {i : SupportID} (hi : occupancyBlocks r i = true)
    {x y u v a b : ℝ}
    (hp : xy x y ∈ S) (hq : xy u v ∈ S) (ht : xy a b ∈ S)
    (hp' : ∀ j, anchor j ≠ xy x y) (hq' : ∀ j, anchor j ≠ xy u v)
    (ht' : ∀ j, anchor j ≠ xy a b)
    (np : xy x y ≠ xy a b) (nq : xy u v ≠ xy a b)
    (sp : onSupport r.1.support x y) (sq : onSupport r.2.support u v)
    (st : onSupport i a b) : False := by
  obtain ⟨hc,first | second⟩ := of_decide_eq_true hi
  · exact support_no_two gp ha hc hp ht hp' ht' np (first.symm ▸ sp) st
  · exact support_no_two gp ha hc hq ht hq' ht' nq (second.symm ▸ sq) st

end E827.FiveAnchor
