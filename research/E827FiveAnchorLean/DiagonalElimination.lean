module

public import E827FiveAnchorLean.ModularWindowCut
public import E827FiveAnchorLean.DiagonalCircleDegeneracies

/-! Rejoin the one-axis eliminations for a rational circle and the diagonal
with the original nondegeneracy requirements for two extra points. -/

@[expose] public section

open EuclideanGeometry
open scoped EuclideanGeometry

namespace E827.FiveAnchor

open Certificate Certificate.Dense

theorem zero_of_dense_factor {f : Sparse} {p : Coeffs} {second : Bool} {s t : ℝ}
    (same : agrees f (embed second (shiftedUni 0 p)) = true)
    (zero : value (if second then t else s) p = 0) : eval (coordinateAssignment s t) f = 0 := by
  have eq := agrees_sound same (coordinateAssignment s t)
  simpa only [eval_embed,value_shiftedUni,pow_zero,one_mul,zero] using eq

def diagonalDegeneracy (i : SupportID) (s t : ℝ) : Prop :=
  t*t = 36 ∨ (supportChart i s).toPlane = anchor 1 ∨
    (supportChart i s).toPlane = (supportChart 17 t).toPlane

theorem no_diagonal_pair_of_degeneracy {d : DiagonalWindows} {i : SupportID}
    (valid : d.valid = true) (chart : ∀ s t, d.chart.eval (coordinateAssignment s t) = supportChart i s)
    (forced : ∀ {s t}, d.hits s t → diagonalDegeneracy i s t)
    {S : Finset ℝ²} (gp : InGeneralPosition (S : Set ℝ²)) (bad : Bad S) (ha : ∀ j, anchor j ∈ S)
    {x y u v : ℝ} (hp : xy x y ∈ S) (hq : xy u v ∈ S)
    (hna : ∀ j, anchor j ≠ xy x y) (hnb : ∀ j, anchor j ≠ xy u v)
    (hne : xy x y ≠ xy u v) (op : x*y ≠ 36) (oq : u*v ≠ 36)
    (sp : onSupport i x y) (sq : onSupport 17 u v) : False := by
  obtain ⟨s,z,ps⟩ := exists_supportChart i sp hna
  obtain ⟨t,_,qt⟩ := exists_supportChart 17 sq hnb
  have h : d.hits s t := by
    apply DiagonalWindows.hits_of_bad valid (chart s t) z gp bad ha <;> simpa only [ps,qt,xy_zero,xy_one]
  rcases forced h with line | anchorEq | pairEq
  · have e : (supportChart 17 t).toPlane 0 * (supportChart 17 t).toPlane 1 = 36 := by
      simpa [supportChart,HPoint.toPlane] using line
    exact oq (by simpa only [qt,xy_zero,xy_one] using e)
  · exact hna 1 (ps ▸ anchorEq.symm)
  · exact hne (by simpa only [ps,qt] using pairEq)

end E827.FiveAnchor
