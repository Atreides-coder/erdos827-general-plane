module

public import E827FiveAnchorLean.SupportData

/-! The common factors are covered by the eighteen explicitly recorded real
support equations. The four degree-four factors are checked over quadratic
extensions using the defining square-root equation. -/

@[expose] public section

open E827.FiveAnchor.Certificate

namespace E827.FiveAnchor

set_option maxRecDepth 8192
set_option maxHeartbeats 0

def extendedAssignment (x y a : ℝ) (n : ℕ) : ℝ :=
  if n = 2 then a else coordinateAssignment x y n

def onSupport (i : SupportID) (x y : ℝ) : Prop :=
  eval (extendedAssignment x y (Real.sqrt (supportEquation i).1)) (supportEquation i).2 = 0

theorem exponents_eval_congr_prefix (e : Exponents) (p q : ℕ → ℝ)
    (h : ∀ n < e.length, p n = q n) : e.eval p = e.eval q := by
  induction e generalizing p q with
  | nil => rfl
  | cons n e ih =>
    change p 0^n * Exponents.eval (fun i => p (i+1)) e = q 0^n * Exponents.eval (fun i => q (i+1)) e
    rw [h 0 (by simp), ih (fun i => p (i+1)) (fun i => q (i+1))]
    intro i hi
    exact h (i+1) (by simpa using Nat.succ_lt_succ hi)

theorem eval_congr_prefix (p : Sparse) (x y : ℕ → ℝ) (k : ℕ)
    (bound : ∀ m ∈ p, m.1.length ≤ k) (eq : ∀ n < k, x n = y n) : eval x p = eval y p := by
  induction p with
  | nil => rfl
  | cons a p ih =>
    have hm := exponents_eval_congr_prefix a.1 x y
      (fun n hn => eq n (hn.trans_le (bound a List.mem_cons_self)))
    simp only [eval_cons,Term.eval,hm]
    rw [ih (fun m hm => bound m (List.mem_cons_of_mem _ hm))]

theorem factor_uses_two_variables (f : FactorID) : ∀ t ∈ factor f, t.1.length ≤ 2 := by
  revert f
  decide +kernel

theorem eval_factor_extended (f : FactorID) (x y a : ℝ) :
    eval (extendedAssignment x y a) (factor f) = eval (coordinateAssignment x y) (factor f) := by
  apply eval_congr_prefix _ _ _ 2 (factor_uses_two_variables f)
  intro n hn
  have ne : n ≠ 2 := by omega
  simp [extendedAssignment, ne]

def SupportRow.valid (r : SupportRow) : Bool :=
  decide (0 ≤ r.radicand) &&
  r.parts.all (fun i => (supportEquation i).1 == r.radicand) &&
  agrees (mul (Certificate.c r.scale) (factor r.id))
    (add (product (r.parts.map fun i => (supportEquation i).2))
      (mul (sub (sq (var 2)) (Certificate.c r.radicand)) r.quotient))

theorem supportRows_checked : supportRows.all SupportRow.valid = true := by decide

theorem supportRows_cover (f : FactorID) (hf : f ∈ common) :
    f ∈ supportRows.map SupportRow.id := by
  revert f
  decide +kernel

theorem on_support_of_common_zero {f : FactorID} (hf : f ∈ common) {x y : ℝ}
    (hz : eval (coordinateAssignment x y) (factor f) = 0) : ∃ i, onSupport i x y := by
  obtain ⟨r,hr,rfl⟩ := List.mem_map.mp (supportRows_cover f hf)
  have check := List.all_eq_true.mp supportRows_checked r hr
  have tests : (0 ≤ r.radicand) ∧
      List.all r.parts (fun i => (supportEquation i).1 == r.radicand) = true ∧
      agrees (mul (Certificate.c r.scale) (factor r.id))
        (add (product (r.parts.map fun i => (supportEquation i).2))
          (mul (sub (sq (var 2)) (Certificate.c r.radicand)) r.quotient)) = true := by
    simpa [SupportRow.valid, and_assoc] using check
  let a := Real.sqrt (r.radicand : ℝ)
  have ha : a^2 = (r.radicand : ℝ) := Real.sq_sqrt (by exact_mod_cast tests.1)
  have eq := agrees_sound tests.2.2 (extendedAssignment x y a)
  have zero : eval (extendedAssignment x y a)
      (product (r.parts.map fun i => (supportEquation i).2)) = 0 := by
    rw [eval_mul,eval_c,eval_factor_extended,hz,mul_zero,eval_add,eval_mul,eval_sub,
      eval_sq,eval_c,eval_var] at eq
    simp only [extendedAssignment,ite_true,ha,sub_self,zero_mul,add_zero] at eq
    exact eq.symm
  obtain ⟨p,hp,hz'⟩ := exists_zero_of_eval_product_eq_zero zero
  obtain ⟨i,hi,rfl⟩ := List.mem_map.mp hp
  have same := List.all_eq_true.mp tests.2.1 i hi
  have same' : (supportEquation i).1 = r.radicand := by simpa using same
  refine ⟨i,?_⟩
  simpa [onSupport,same',a] using hz'

end E827.FiveAnchor
