module

public import E827FiveAnchorLean.WindowPolynomial
public import E827FiveAnchorLean.Interval

/-! Projection certificates for eliminating either coordinate, together with the
root-cover positivity rule needed to certify interval enclosures exhaustively. -/

@[expose] public section

namespace E827.FiveAnchor.Certificate

abbrev Uni := List (ℕ × ℤ)

def embed (second : Bool) : Uni → Sparse :=
  List.map fun (n,a) => (if second then [0,n] else [n],a)

def Uni.value {R : Type*} [CommRing R] (u : Uni) (t : R) : R :=
  (u.map fun (n,a) => (a : R)*t^n).sum

noncomputable def Uni.poly (u : Uni) : Polynomial ℝ :=
  (u.map fun (n,a) => Polynomial.monomial n (a : ℝ)).sum

theorem Uni.eval_poly (u : Uni) (x : ℝ) : (Uni.poly u).eval x = Uni.value u x := by
  induction u with
  | nil => simp [Uni.poly,Uni.value]
  | cons a u ih =>
    rcases a with ⟨n,z⟩
    change (Polynomial.monomial n (z : ℝ)+Uni.poly u).eval x = (z : ℝ)*x^n+Uni.value u x
    rw [Polynomial.eval_add,Polynomial.eval_monomial,ih]

theorem Uni.value_int_cast (u : Uni) (k : ℤ) :
    ((Uni.value u k : ℤ) : ℝ) = Uni.value u (k : ℝ) := by
  induction u with
  | nil => simp [Uni.value]
  | cons a u ih =>
    rcases a with ⟨n,z⟩
    change ((z*k^n + Uni.value u k : ℤ) : ℝ) = (z : ℝ)*(k : ℝ)^n+Uni.value u (k : ℝ)
    rw [Int.cast_add,Int.cast_mul,Int.cast_pow,ih]

theorem Uni.poly_ne_zero_of_sample (u : Uni) (k : ℤ) (hk : Uni.value u k ≠ 0) :
    Uni.poly u ≠ 0 := by
  intro h
  have hn := congrArg (Polynomial.eval (k : ℝ)) h
  rw [Uni.eval_poly,← Uni.value_int_cast] at hn
  apply hk
  simpa only [Polynomial.eval_zero, Int.cast_eq_zero] using hn

theorem eval_embed (u : Uni) (x y : ℝ) (second : Bool) :
    eval (coordinateAssignment x y) (embed second u) = Uni.value u (if second then y else x) := by
  induction u with
  | nil => simp [embed,Uni.value]
  | cons a u ih =>
    rcases a with ⟨n,z⟩
    change eval (coordinateAssignment x y) ((if second then [0,n] else [n],z)::embed second u) = _
    cases second <;>
      simp [Term.eval,Exponents.eval,coordinateAssignment,Uni.value] at ih ⊢ <;> exact ih

structure Projection where
  output : Uni
  firstMultiplier : Sparse
  secondMultiplier : Sparse
  nonzeroSample : ℤ

def Projection.valid (w : Projection) (p q : Sparse) (second : Bool) : Bool :=
  agrees (add (mul w.firstMultiplier p) (mul w.secondMultiplier q)) (embed second w.output)
    && decide (w.output.value w.nonzeroSample ≠ 0)

theorem Projection.sound {w : Projection} {p q : Sparse} {second : Bool}
    (h : w.valid p q second = true) (x y : ℝ)
    (hp : eval (coordinateAssignment x y) p = 0) (hq : eval (coordinateAssignment x y) q = 0) :
    (w.output.poly.IsRoot (if second then y else x)) ∧ w.output.poly ≠ 0 := by
  have hh : agrees (add (mul w.firstMultiplier p) (mul w.secondMultiplier q))
      (embed second w.output) = true ∧ decide (w.output.value w.nonzeroSample ≠ 0) = true := by
    simpa [Projection.valid] using h
  obtain ⟨identity,nonzero⟩ := hh
  refine ⟨?_,w.output.poly_ne_zero_of_sample w.nonzeroSample (of_decide_eq_true nonzero)⟩
  rw [Polynomial.IsRoot,Uni.eval_poly,← eval_embed]
  exact zero_of_bezout identity (coordinateAssignment x y) hp hq

theorem Exponents.eval_nonneg (env : ℕ → ℝ) (h : ∀ i, 0 ≤ env i) (e : Exponents) :
    0 ≤ e.eval env := by
  induction e generalizing env with
  | nil => simp [Exponents.eval]
  | cons i e ih =>
    exact mul_nonneg (pow_nonneg (h 0) _)
      (ih (fun n => env (n+1)) (fun n => h (n+1)))

theorem eval_nonneg_of_coefficients (env : ℕ → ℝ) (he : ∀ i, 0 ≤ env i) (p : Sparse)
    (hp : ∀ t ∈ p, 0 ≤ t.2) : 0 ≤ eval env p := by
  induction p with
  | nil => simp
  | cons t p ih =>
    have ht : 0 ≤ t.eval env :=
      mul_nonneg (by exact_mod_cast hp t (by simp)) (t.1.eval_nonneg env he)
    exact add_nonneg ht (ih (fun u hu => hp u (List.mem_cons_of_mem _ hu)))

/-- Positive coefficients after an exact polynomial transformation certify an
entire open gap in a root cover. The transformed variable is nonnegative. -/
theorem no_root_of_positive_transform {p transformed modulus multiplier witness : Sparse}
    {k : ℤ}
    (cert : agrees (mul multiplier p)
      (add (add (c k) transformed) (mul witness modulus)) = true)
    (hk : 0 < k) (hc : ∀ t ∈ transformed, 0 ≤ t.2)
    (env : ℕ → ℝ) (he : ∀ i, 0 ≤ env i) (hm : eval env modulus = 0) :
    eval env p ≠ 0 := by
  intro hz
  have eq := agrees_sound cert env
  have hpos : 0 < (k : ℝ) := by exact_mod_cast hk
  have nonneg := eval_nonneg_of_coefficients env he transformed hc
  simp [hz,hm] at eq
  linarith

end E827.FiveAnchor.Certificate
