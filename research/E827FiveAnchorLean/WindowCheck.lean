module

public import E827FiveAnchorLean.WindowData

/-! The checker verifies all 90 ordered collisions of the two good quartets
and all divisibility witnesses used to remove a forbidden factor. -/

@[expose] public section

open E827.FiveAnchor.Certificate

namespace E827.FiveAnchor

def factorization (w : FactorRow) : Sparse :=
  product (Certificate.c w.1 :: w.2.map factor)

set_option maxRecDepth 8192 in
set_option maxHeartbeats 0 in
theorem checked_row (second : Bool) (i j : Fin 10) (h : i < j) :
    agrees (collisionPoly second i j) (factorization (row second i j)) = true := by
  revert second i j
  decide

set_option maxRecDepth 8192 in
set_option maxHeartbeats 0 in
theorem checked_forbidden :
    ∀ f ∈ forbiddenFactors, agrees (guard f.2.1) (mul (factor f.1) f.2.2) = true := by
  decide

theorem row_zero_factor (second : Bool) (x y : ℝ) (i j : Fin 10) (hij : i < j)
    (hz : windowCollision (window second x y) i j = 0) :
    ∃ k ∈ (row second i j).2, eval (coordinateAssignment x y) (factor k) = 0 := by
  let v := coordinateAssignment x y
  have units : ∀ (b : Bool) (k l : Fin 10), k < l → (row b k l).1 ≠ 0 := by decide
  have hn := units second i j hij
  have he := agrees_sound (checked_row second i j hij) v
  rw [eval_collisionPoly, hz] at he
  have hp : eval v (product ((row second i j).2.map factor)) = 0 := by
    have hx : ((row second i j).1 : ℝ) *
        eval v (product ((row second i j).2.map factor)) = 0 := by
      simpa [factorization, product, ← show
        List.foldr mul (Certificate.c 1) ((row second i j).2.map factor) =
        product ((row second i j).2.map factor) from rfl] using he.symm
    exact (mul_eq_zero.mp hx).resolve_left (Int.cast_ne_zero.mpr hn)
  obtain ⟨p,hp',hz'⟩ := exists_zero_of_eval_product_eq_zero hp
  obtain ⟨k,hk,rfl⟩ := List.mem_map.mp hp'
  exact ⟨k,hk,hz'⟩

end E827.FiveAnchor
