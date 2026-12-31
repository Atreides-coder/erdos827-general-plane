import Mathlib

/-! The two factors in an equal-circumradius comparison across a shared edge.
After a Euclidean similarity the two vertices outside the shared edge are
(-1,0) and (1,0). All expressions below are in ordinary real coordinates. -/

namespace E827.Plane

def circleFactor (x y s t : ℝ) : ℝ :=
  y * (s^2 + t^2 - 1) - t * (x^2 + y^2 - 1)

def hyperbolaFactor (x y s t : ℝ) : ℝ :=
  x*y*(s^2 - t^2 - 1) - s*t*(x^2 - y^2 - 1)

/-- Cross-multiplication of the two squared circumradii, after cancellation
of the squared length of their shared edge. -/
def radiusDifference (x y s t : ℝ) : ℝ :=
  ((x+1)^2+y^2)*((s+1)^2+t^2)*((x-1)*t-y*(s-1))^2 -
  ((x-1)^2+y^2)*((s-1)^2+t^2)*((x+1)*t-y*(s+1))^2

theorem normalized_factorization (x y s t : ℝ) :
    radiusDifference x y s t = 4 * circleFactor x y s t * hyperbolaFactor x y s t := by
  unfold radiusDifference circleFactor hyperbolaFactor
  ring

/-- A circle through (-1,0) and (1,0) has equation X² + Y² - 1 = eY. -/
theorem circleFactor_iff {x y s t : ℝ} (hy : y ≠ 0) :
    circleFactor x y s t = 0 ↔ ∃ e : ℝ,
      x^2 + y^2 - 1 = e*y ∧ s^2 + t^2 - 1 = e*t := by
  constructor
  · intro h
    refine ⟨(x^2+y^2-1)/y, ?_, ?_⟩
    · field_simp
    · unfold circleFactor at h
      field_simp
      linarith
  · rintro ⟨e,hx,hs⟩
    unfold circleFactor
    rw [hx,hs]
    ring

theorem hyperbola_of_noncircular_collision {x y s t : ℝ}
    (hr : radiusDifference x y s t = 0) (hc : circleFactor x y s t ≠ 0) :
    hyperbolaFactor x y s t = 0 := by
  rw [normalized_factorization] at hr
  rcases mul_eq_zero.mp hr with h | h
  · exact False.elim (hc ((mul_eq_zero.mp h).resolve_left (by norm_num)))
  · exact h

/-- Points in the same real direction from a nonzero two-vector have zero
pairwise determinant. This is used with the quadratic map z ↦ z² − 1. -/
theorem collinear_direction_trans {a b c d e f : ℝ} (hn : a ≠ 0 ∨ b ≠ 0)
    (h₁ : a*d-b*c = 0) (h₂ : a*f-b*e = 0) : c*f-d*e = 0 := by
  have ha : a*(c*f-d*e) = 0 := by linear_combination c*h₂ - e*h₁
  have hb : b*(c*f-d*e) = 0 := by linear_combination d*h₂ - f*h₁
  rcases hn with h | h
  · exact (mul_eq_zero.mp ha).resolve_left h
  · exact (mul_eq_zero.mp hb).resolve_left h

theorem hyperbolaFactor_trans {x y s t u v : ℝ}
    (hn : x*y ≠ 0 ∨ x^2-y^2-1 ≠ 0)
    (h₁ : hyperbolaFactor x y s t = 0) (h₂ : hyperbolaFactor x y u v = 0) :
    hyperbolaFactor s t u v = 0 := by
  unfold hyperbolaFactor at *
  have h := collinear_direction_trans (c := s*t) (d := s^2-t^2-1)
    (e := u*v) (f := u^2-v^2-1) hn
    (by simpa only [mul_comm (x^2-y^2-1) (s*t)] using h₁)
    (by simpa only [mul_comm (x^2-y^2-1) (u*v)] using h₂)
  simpa only [mul_comm (s^2-t^2-1) (u*v)] using h

end E827.Plane

#print axioms E827.Plane.normalized_factorization
#print axioms E827.Plane.circleFactor_iff
#print axioms E827.Plane.hyperbola_of_noncircular_collision

#print axioms E827.Plane.hyperbolaFactor_trans
