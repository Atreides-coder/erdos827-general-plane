module

public import E827FiveAnchorLean.FiniteEndpointReduction
public import E827FiveAnchorLean.RationalCharts

/-! The sole pair of different endpoint references left by the finite
window test outside the stored edges is the same point in two charts. -/

@[expose] public section

open scoped EuclideanGeometry
namespace E827.FiveAnchor
open Certificate Certificate.Dense

theorem endpoint_linear_parameter {v : PointRef} {x : ℝ} {n : ℤ} (h : Represents v x)
    (coeff : (endpoint v).map (fun e => e.coeffs) = some [n,1]) : x = -(n : ℝ) := by
  obtain ⟨e,he,_,z⟩ := h
  rw [he] at coeff
  have eq : e.coeffs = [n,1] := Option.some.inj coeff
  rw [eq] at z
  simp [value] at z
  linarith

theorem same_point_two_charts {p q : ℝ²}
    (h : RealizesVertex ⟨10,1,0⟩ p) (k : RealizesVertex ⟨16,2,0⟩ q) :
    p = xy 15 (-3) ∧ q = xy 15 (-3) := by
  obtain ⟨s,hs,ps⟩ := h
  obtain ⟨t,ht,qt⟩ := k
  have ss : s = -3 := endpoint_linear_parameter (n := 3) hs (by decide)
  have tt : t = -9 := endpoint_linear_parameter (n := 9) ht (by decide)
  subst s
  subst t
  change (supportChart 10 (-3)).toPlane = p at ps
  change (supportChart 16 (-9)).toPlane = q at qt
  rw [← ps,← qt,← rationalChart10S_eval (-3) 0,← rationalChart16T_eval 0 (-9)]
  norm_num [HPoly.eval,HPoint.toPlane,rationalChart10S,rationalChart16T,coordinateAssignment,
    Term.eval,Exponents.eval]

end E827.FiveAnchor
