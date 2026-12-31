import Proof.Framework

/-! Equal circumradii on three faces of a four-point set.

Check from E827Submission with `lake env lean -j1 ../E827Orthocentric.lean`.
The radius predicate and the general-position hypotheses are those of Erdős 827.
-/

open EuclideanGeometry Erdos827
open scoped EuclideanGeometry RealInnerProductSpace

namespace E827.Orthocentric

private theorem dot_coords (x y : ℝ²) :
    ⟪x, y⟫ = x 0 * y 0 + x 1 * y 1 := by
  simp [PiLp.inner_apply, Fin.sum_univ_two, mul_comm]

private theorem dist_sq (x y : ℝ²) :
    dist x y ^ 2 = (x 0 - y 0)^2 + (x 1 - y 1)^2 := by
  rw [EuclideanSpace.dist_sq_eq, Fin.sum_univ_two]
  simp [Real.dist_eq, sq_abs]

private theorem third_orthogonal {u v w : ℝ²} (hu : u ≠ 0) (hv : v ≠ 0)
    (huv : ⟪u,v⟫ = 0) (huw : ⟪u,w⟫ = 0) (hvw : ⟪v,w⟫ = 0) : w = 0 := by
  have gram : (u 0 * v 1 - u 1 * v 0)^2 = ‖u‖^2 * ‖v‖^2 := by
    rw [← real_inner_self_eq_norm_sq, ← real_inner_self_eq_norm_sq]
    simp only [dot_coords] at huv ⊢
    linear_combination -(u 0 * v 0 + u 1 * v 1) * huv
  have hdet : u 0 * v 1 - u 1 * v 0 ≠ 0 := by
    intro h
    rw [h, zero_pow (by decide : 2 ≠ 0)] at gram
    exact (mul_ne_zero (pow_ne_zero 2 (norm_ne_zero_iff.mpr hu))
      (pow_ne_zero 2 (norm_ne_zero_iff.mpr hv))) gram.symm
  simp only [dot_coords] at huw hvw
  apply PiLp.ext
  intro i
  fin_cases i
  · change w 0 = 0
    apply (mul_eq_zero.mp (show (u 0 * v 1 - u 1 * v 0) * w 0 = 0 by
      linear_combination v 1 * huw - u 1 * hvw)).resolve_left hdet
  · change w 1 = 0
    apply (mul_eq_zero.mp (show (u 0 * v 1 - u 1 * v 0) * w 1 = 0 by
      linear_combination u 0 * hvw - v 0 * huw)).resolve_left hdet

/-- Two distinct centers of equal circles through distinct points have
the same midpoint as the two intersection points. -/
theorem chord_sum {a b p q : ℝ²} {r : ℝ} (hab : a ≠ b) (hpq : p ≠ q)
    (hap : dist a p = r) (hbp : dist b p = r)
    (haq : dist a q = r) (hbq : dist b q = r) : a + b = p + q := by
  replace hap := congrArg (fun t : ℝ => t^2) hap
  replace hbp := congrArg (fun t : ℝ => t^2) hbp
  replace haq := congrArg (fun t : ℝ => t^2) haq
  replace hbq := congrArg (fun t : ℝ => t^2) hbq
  simp only [dist_sq] at hap hbp haq hbq
  apply sub_eq_zero.mp
  apply third_orthogonal (sub_ne_zero.mpr hab.symm) (sub_ne_zero.mpr hpq.symm)
  all_goals simp only [dot_coords, PiLp.sub_apply, PiLp.add_apply]
  · linear_combination (hbp - hbq - hap + haq) / 2
  · linear_combination (hbp + hbq - hap - haq) / 2
  · linear_combination (hap + hbp - haq - hbq) / 2

private theorem perpendicular {a b c d p q : ℝ²} {r : ℝ}
    (hp : dist a p = r) (hq : dist a q = r)
    (hs : a + b = p + q) (hd : c - d = p - q) :
    ⟪b-a,c-d⟫ = 0 := by
  have e : b - a = -((a - p) + (a - q)) := by
    rw [show b = p + q - a from eq_sub_of_add_eq' hs]
    abel
  rw [e, hd, show p - q = (a - q) - (a - p) by abel]
  rw [inner_neg_left, inner_add_left,
    inner_sub_right (a - p) (a - q) (a - p),
    inner_sub_right (a - q) (a - q) (a - p),
    real_inner_self_eq_norm_sq, real_inner_self_eq_norm_sq,
    real_inner_comm (a - p) (a - q), ← dist_eq_norm, ← dist_eq_norm, hp, hq]
  ring

/-- The three prescribed faces have a common vertex a. The fourth face lies
on a circle of the same radius and the three pairs of opposite sides are perpendicular. -/
theorem three_faces {a b c d : ℝ²} {r : ℝ}
    (hab : a ≠ b) (hac : a ≠ c) (had : a ≠ d)
    (hnc : ¬Cospherical ({a,b,c,d} : Set ℝ²))
    (habc : OnCircleOfRadius {a,b,c} r) (habd : OnCircleOfRadius {a,b,d} r)
    (hacd : OnCircleOfRadius {a,c,d} r) :
    OnCircleOfRadius {b,c,d} r ∧ ⟪b-a,c-d⟫ = 0 ∧
      ⟪c-a,b-d⟫ = 0 ∧ ⟪d-a,b-c⟫ = 0 := by
  obtain ⟨p,hp⟩ := habc
  obtain ⟨q,hq⟩ := habd
  obtain ⟨s,hs⟩ := hacd
  have ap := hp a (by simp)
  have bp := hp b (by simp)
  have cp := hp c (by simp)
  have aq := hq a (by simp)
  have bq := hq b (by simp)
  have dq := hq d (by simp)
  have as' := hs a (by simp)
  have cs := hs c (by simp)
  have ds := hs d (by simp)
  have forbid (o : ℝ²) (ha : dist a o = r) (hb : dist b o = r)
      (hc : dist c o = r) (hd : dist d o = r) : False := by
    apply hnc
    refine ⟨o,r,?_⟩
    intro x hx
    simp only [Set.mem_insert_iff, Set.mem_singleton_iff] at hx
    rcases hx with rfl | rfl | rfl | rfl
    · exact ha
    · exact hb
    · exact hc
    · exact hd
  have hpq : p ≠ q := fun e => forbid p ap bp cp (e.symm ▸ dq)
  have hps : p ≠ s := fun e => forbid p ap bp cp (e.symm ▸ ds)
  have hqs : q ≠ s := fun e => forbid q aq bq (e.symm ▸ cs) dq
  have sumB := chord_sum hab hpq ap bp aq bq
  have sumC := chord_sum hac hps ap cp as' cs
  have sumD := chord_sum had hqs aq dq as' ds
  have hb := eq_sub_of_add_eq' sumB
  have hc := eq_sub_of_add_eq' sumC
  have hd := eq_sub_of_add_eq' sumD
  refine ⟨⟨p + q + s - a - a, ?_⟩,
    perpendicular ap aq sumB (by rw [hc, hd]; abel),
    perpendicular ap as' sumC (by rw [hb, hd]; abel),
    perpendicular aq as' sumD (by rw [hb, hc]; abel)⟩
  intro x hx
  simp only [Finset.mem_insert, Finset.mem_singleton] at hx
  rw [dist_eq_norm]
  rcases hx with rfl | rfl | rfl
  · rw [hb, show p + q - a - (p + q + s - a - a) = a - s by abel, ← dist_eq_norm, as']
  · rw [hc, show p + s - a - (p + q + s - a - a) = a - q by abel, ← dist_eq_norm, aq]
  · rw [hd, show q + s - a - (p + q + s - a - a) = a - p by abel, ← dist_eq_norm, ap]

/-- General-position version using exactly the plane and circle predicates
of the original problem. -/
theorem of_general_position {a b c d : ℝ²} {r : ℝ}
    (hg : InGeneralPosition ({a,b,c,d} : Set ℝ²))
    (hab : a ≠ b) (hac : a ≠ c) (had : a ≠ d)
    (hbc : b ≠ c) (hbd : b ≠ d) (hcd : c ≠ d)
    (habc : OnCircleOfRadius {a,b,c} r) (habd : OnCircleOfRadius {a,b,d} r)
    (hacd : OnCircleOfRadius {a,c,d} r) :
    OnCircleOfRadius {b,c,d} r ∧ ⟪b-a,c-d⟫ = 0 ∧
      ⟪c-a,b-d⟫ = 0 ∧ ⟪d-a,b-c⟫ = 0 := by
  apply three_faces hab hac had _ habc habd hacd
  apply hg.2 _ (Set.Subset.refl _)
  rw [Set.ncard_insert_of_notMem (by simp [hab, hac, had] : a ∉ ({b,c,d} : Set ℝ²)),
    Set.ncard_insert_of_notMem (by simp [hbc, hbd] : b ∉ ({c,d} : Set ℝ²)),
    Set.ncard_insert_of_notMem (by simp [hcd] : c ∉ ({d} : Set ℝ²)),
    Set.ncard_singleton]

end E827.Orthocentric
