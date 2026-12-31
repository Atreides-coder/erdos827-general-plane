module

public import E827FiveAnchorLean.Elimination
public import E827FiveAnchorLean.WindowData

/-! An explicit use of a checked projection pair, down to its candidate coordinates. -/

@[expose] public section

open E827.FiveAnchor.Certificate

namespace E827.FiveAnchor

/-- The first two-window projection row forces four possible coordinate
pairs before the other general-position and collision conditions are imposed. -/
theorem first_projection_row_roots (x y : ℝ)
    (ha : eval (coordinateAssignment x y) (factor 1) = 0)
    (hb : eval (coordinateAssignment x y) (factor 2) = 0) :
    (x = -6 ∨ x = 3) ∧ (y = -6 ∨ y = 12) := by
  let u : Projection :=
    ⟨[(2,30),(1,90),(0,-540)],
      [([0,0],3),([0,1],1),([1,0],2)],
      [([0,0],3),([0,1],-1),([1,0],-2)],0⟩
  let v : Projection :=
    ⟨[(2,30),(1,-180),(0,-2160)],
      [([0,0],12),([0,1],-1),([1,0],-2)],
      [([0,0],12),([0,1],1),([1,0],2)],0⟩
  have good' : u.valid (factor 1) (factor 2) false = true ∧
      v.valid (factor 1) (factor 2) true = true := by decide +revert
  have xu := (Projection.sound good'.1 x y ha hb).1
  have yv := (Projection.sound good'.2 x y ha hb).1
  norm_num [Polynomial.IsRoot, Uni.eval_poly, Uni.value,u,v] at xu yv
  have ax : (x+6)*(x-3) = 0 := by linear_combination xu/30
  have ay : (y+6)*(y-12) = 0 := by linear_combination yv/30
  constructor
  · rcases mul_eq_zero.mp ax with a | b
    · exact Or.inl (by linarith)
    · exact Or.inr (by linarith)
  · rcases mul_eq_zero.mp ay with a | b
    · exact Or.inl (by linarith)
    · exact Or.inr (by linarith)

end E827.FiveAnchor
