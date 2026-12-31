module

public import E827FiveAnchorLean.DiagonalThirdTargets

/-! A seven-point consequence in the original coordinates. The first extra
point may lie on any of the three displayed circles through (1,1) and (2,1/2). -/

@[expose] public section

open EuclideanGeometry
open scoped EuclideanGeometry

namespace E827.FiveAnchor

open Certificate

def OnOneOfThreeCircles (x y : ℝ) : Prop :=
  (x-3/4)^2+(y+3/4)^2 = 25/8 ∨
  (x-7/12)^2+(y+13/12)^2 = 325/72 ∨
  (x-29/12)^2+(y-31/12)^2 = 325/72

theorem three_circles_support {x y : ℝ} (circle : OnOneOfThreeCircles x y) :
    ∃ i, blockedDiagonalCircle i = true ∧ onSupport i (6*x) (6*y) := by
  rcases circle with first | second | third
  · refine ⟨10,by decide,?_⟩
    change eval (extendedAssignment (6*x) (6*y) 0)
      [([2,0,0],1),([1,0,0],-9),([0,2,0],1),([0,1,0],9),([0,0,0],-72)] = 0
    simp [Term.eval,Exponents.eval,extendedAssignment,coordinateAssignment]
    linear_combination 36*first
  · refine ⟨11,by decide,?_⟩
    change eval (extendedAssignment (6*x) (6*y) 0)
      [([2,0,0],1),([1,0,0],-7),([0,2,0],1),([0,1,0],13),([0,0,0],-108)] = 0
    simp [Term.eval,Exponents.eval,extendedAssignment,coordinateAssignment]
    linear_combination 36*second
  · refine ⟨12,by decide,?_⟩
    change eval (extendedAssignment (6*x) (6*y) 0)
      [([2,0,0],1),([1,0,0],-29),([0,2,0],1),([0,1,0],-31),([0,0,0],288)] = 0
    simp [Term.eval,Exponents.eval,extendedAssignment,coordinateAssignment]
    linear_combination 36*third

theorem three_circles_diagonal_good_five {S : Finset ℝ²} (gp : InGeneralPosition (S : Set ℝ²))
    (ha : prescribed ⊆ S) {p q : ℝ²} (hp : p ∈ S) (hq : q ∈ S) (hne : p ≠ q)
    (op : p 0*p 1 ≠ 1) (oq : q 0*q 1 ≠ 1) (circle : OnOneOfThreeCircles (p 0) (p 1)) (line : q 0 = q 1) :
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
  obtain ⟨i,hi,sp⟩ := three_circles_support circle
  exact diagonal_pair_impossible hg (bad_scale (by norm_num) bad)
    (fun j => scaledAnchors_subset ha (anchor_mem_scaledAnchors j)) hi (member hp) (member hq)
    (newPoint op) (newPoint oq) (fun e => hne (f.injective ((cart p).trans (e.trans (cart q).symm))))
    (off op) (off oq) sp ((on_line_iff _ _).mpr (by simp [u,v,line]))

theorem good_five_in_seven (p q : ℝ²)
    (gp : InGeneralPosition (↑(insert p (insert q prescribed)) : Set ℝ²)) (hne : p ≠ q)
    (op : p 0*p 1 ≠ 1) (oq : q 0*q 1 ≠ 1) (circle : OnOneOfThreeCircles (p 0) (p 1)) (line : q 0 = q 1) :
    ∃ T ⊆ insert p (insert q prescribed), T.card = 5 ∧ Erdos827.HasDistinctCircumradii T := by
  classical
  exact three_circles_diagonal_good_five gp (by intro r hr; simp [hr]) (by simp) (by simp)
    hne op oq circle line

end E827.FiveAnchor
