module

public import E827FiveAnchorLean.SupportPairs

/-! The homogeneous expressions used by the support-pair eliminator are
necessary for a bad configuration. General-position exclusions are expressed
with the same coordinate formulas as the collision polynomials. -/

@[expose] public section

open EuclideanGeometry
open scoped EuclideanGeometry

namespace E827.FiveAnchor

def HPoint.ofPlane (p : ℝ²) : HPoint ℝ := ⟨p 0,p 1,1⟩

@[simp] theorem HPoint.ofPlane_z (p : ℝ²) : (HPoint.ofPlane p).z = 1 := rfl

@[simp] theorem HPoint.toPlane_ofPlane (p : ℝ²) : (HPoint.ofPlane p).toPlane = p := by
  apply PiLp.ext
  intro i
  fin_cases i <;> simp [HPoint.ofPlane,HPoint.toPlane]

noncomputable def homogeneousPairWindow (w : Fin 10) (p q : HPoint ℝ) (i : Fin 5) : HPoint ℝ :=
  if h : i.val < 3 then HPoint.ofPlane (anchor (tripleIndex w ⟨i.val,h⟩))
  else if i = 3 then p else q

theorem homogeneousPairWindow_toPlane (w : Fin 10) (p q : HPoint ℝ) (i : Fin 5) :
    (homogeneousPairWindow w p q i).toPlane = pairWindow w p.toPlane q.toPlane i := by
  unfold homogeneousPairWindow pairWindow
  split
  · simp
  · split <;> rfl

theorem homogeneousPairWindow_z_ne_zero (w : Fin 10) {p q : HPoint ℝ}
    (hp : p.z ≠ 0) (hq : q.z ≠ 0) (i : Fin 5) :
    (homogeneousPairWindow w p q i).z ≠ 0 := by
  unfold homogeneousPairWindow
  split
  · simp
  · split
    · exact hp
    · exact hq

theorem bad_homogeneousPair_collision {S : Finset ℝ²} (bad : Bad S)
    (ha : ∀ i, anchor i ∈ S) {p q : HPoint ℝ}
    (hp : p.toPlane ∈ S) (hq : q.toPlane ∈ S) (zp : p.z ≠ 0) (zq : q.z ≠ 0)
    (hna : ∀ i, anchor i ≠ p.toPlane) (hnb : ∀ i, anchor i ≠ q.toPlane)
    (hne : p.toPlane ≠ q.toPlane) (w : Fin 10) :
    ∃ i j, i < j ∧ HPoint.collision (homogeneousPairWindow w p q) i j = 0 := by
  obtain ⟨i,j,hij,hzero⟩ := bad_pairWindow_collision bad ha hp hq hna hnb hne w
  refine ⟨i,j,hij,(HPoint.collision_eq_zero_iff _ (homogeneousPairWindow_z_ne_zero w zp zq) i j).2 ?_⟩
  simpa only [homogeneousPairWindow_toPlane w p q] using hzero

theorem HPoint.normNumerator_ne_zero {p q : HPoint ℝ} (zp : p.z ≠ 0) (zq : q.z ≠ 0)
    (hne : p.toPlane ≠ q.toPlane) : normNumerator p q ≠ 0 := by
  rw [normNumerator_eq p q zp zq]
  exact mul_ne_zero (pow_ne_zero _ (mul_ne_zero zp zq)) (normSq_ne_zero hne)

theorem HPoint.determinant_ne_zero {S : Set ℝ²} (gp : InGeneralPosition S)
    {p q r : HPoint ℝ} (zp : p.z ≠ 0) (zq : q.z ≠ 0) (zr : r.z ≠ 0)
    (hp : p.toPlane ∈ S) (hq : q.toPlane ∈ S) (hr : r.toPlane ∈ S)
    (pq : p.toPlane ≠ q.toPlane) (pr : p.toPlane ≠ r.toPlane) (qr : q.toPlane ≠ r.toPlane) :
    determinant p q r ≠ 0 := by
  rw [determinant_eq p q r zp zq zr]
  exact mul_ne_zero (mul_ne_zero (mul_ne_zero zp zq) zr)
    (area_ne_zero_of_generalPosition gp hp hq hr pq pr qr)

theorem HPoint.circleNumerator_ne_zero {S : Set ℝ²} (gp : InGeneralPosition S)
    {p q r s : HPoint ℝ} (zp : p.z ≠ 0) (zq : q.z ≠ 0) (zr : r.z ≠ 0) (zs : s.z ≠ 0)
    (hp : p.toPlane ∈ S) (hq : q.toPlane ∈ S) (hr : r.toPlane ∈ S) (hs : s.toPlane ∈ S)
    (pq : p.toPlane ≠ q.toPlane) (pr : p.toPlane ≠ r.toPlane) (ps : p.toPlane ≠ s.toPlane)
    (qr : q.toPlane ≠ r.toPlane) (qs : q.toPlane ≠ s.toPlane) (rs : r.toPlane ≠ s.toPlane) :
    circleNumerator p q r s ≠ 0 := by
  rw [circleNumerator_eq p q r s zp zq zr zs]
  exact mul_ne_zero (mul_ne_zero (pow_ne_zero _ (mul_ne_zero (mul_ne_zero zp zq) zr))
    (pow_ne_zero _ zs)) (concyclicity_ne_zero_of_generalPosition gp hp hq hr hs pq pr ps qr qs rs)

theorem HPoint.xy_product_eq {p : HPoint ℝ} (hz : p.z ≠ 0) (c : ℝ) :
    p.x*p.y-c*p.z^2 = 0 ↔ p.toPlane 0*p.toPlane 1 = c := by
  simp only [toPlane,xy_zero,xy_one,sub_eq_zero,div_mul_div_comm,div_eq_iff (mul_ne_zero hz hz),pow_two]

end E827.FiveAnchor
