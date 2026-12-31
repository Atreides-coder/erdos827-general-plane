module

public import E827FiveAnchorLean.Sparse

/-! Sound rational interval arithmetic for candidate-box exclusions. -/

@[expose] public section

namespace E827.FiveAnchor.Certificate

structure Interval where
  lo : ℚ
  hi : ℚ
  deriving DecidableEq

def Interval.contains (B : Interval) (x : ℝ) : Prop :=
  (B.lo : ℝ) ≤ x ∧ x ≤ (B.hi : ℝ)

def Interval.excludesZero (B : Interval) : Bool :=
  decide (B.hi < 0 ∨ 0 < B.lo)

def Interval.point (q : ℚ) : Interval := ⟨q,q⟩

def Interval.add (A B : Interval) : Interval := ⟨A.lo+B.lo,A.hi+B.hi⟩

def Interval.mul (A B : Interval) : Interval :=
  ⟨min (min (A.lo*B.lo) (A.hi*B.lo)) (min (A.lo*B.hi) (A.hi*B.hi)),
   max (max (A.lo*B.lo) (A.hi*B.lo)) (max (A.lo*B.hi) (A.hi*B.hi))⟩

theorem Interval.point_contains (q : ℚ) : (Interval.point q).contains (q : ℝ) := by
  exact ⟨le_rfl,le_rfl⟩

theorem Interval.add_contains {A B : Interval} {x y : ℝ}
    (hx : A.contains x) (hy : B.contains y) : (A.add B).contains (x+y) := by
  simp only [Interval.contains,Interval.add,Rat.cast_add]
  exact ⟨add_le_add hx.1 hy.1,add_le_add hx.2 hy.2⟩

private theorem const_mul_bounds {a b x : ℝ} (hx : a ≤ x ∧ x ≤ b) (q : ℝ) :
    min (a*q) (b*q) ≤ x*q ∧ x*q ≤ max (a*q) (b*q) := by
  obtain hq | hq := le_total 0 q
  · exact ⟨(min_le_left _ _).trans (mul_le_mul_of_nonneg_right hx.1 hq),
      (mul_le_mul_of_nonneg_right hx.2 hq).trans (le_max_right _ _)⟩
  · exact ⟨(min_le_right _ _).trans (mul_le_mul_of_nonpos_right hx.2 hq),
      (mul_le_mul_of_nonpos_right hx.1 hq).trans (le_max_left _ _)⟩

theorem Interval.mul_contains {A B : Interval} {x y : ℝ}
    (hx : A.contains x) (hy : B.contains y) : (A.mul B).contains (x*y) := by
  obtain h | h := le_total 0 x
  · simp only [Interval.contains,Interval.mul,Rat.cast_min,Rat.cast_max,Rat.cast_mul]
    exact ⟨(min_le_left _ _).trans ((const_mul_bounds hx _).1.trans
               (mul_le_mul_of_nonneg_left hy.1 h)),
      (mul_le_mul_of_nonneg_left hy.2 h).trans ((const_mul_bounds hx _).2.trans
               (le_max_right _ _))⟩
  · simp only [Interval.contains,Interval.mul,Rat.cast_min,Rat.cast_max,Rat.cast_mul]
    exact ⟨(min_le_right _ _).trans ((const_mul_bounds hx _).1.trans
               (mul_le_mul_of_nonpos_left hy.2 h)),
      (mul_le_mul_of_nonpos_left hy.1 h).trans ((const_mul_bounds hx _).2.trans
               (le_max_left _ _))⟩

def Interval.pow (A : Interval) : ℕ → Interval
  | 0 => Interval.point 1
  | n+1 => (A.pow n).mul A

theorem Interval.pow_contains {A : Interval} {x : ℝ} (hx : A.contains x) (n : ℕ) :
    (A.pow n).contains (x^n) := by
  induction n with
  | zero => simp only [Interval.pow,pow_zero]; exact ⟨by norm_num [Interval.point], by norm_num [Interval.point]⟩
  | succ n ih => simpa only [Interval.pow,pow_succ] using Interval.mul_contains ih hx

def boundExponents (env : ℕ → Interval) : Exponents → Interval
  | [] => Interval.point 1
  | n::ns => ((env 0).pow n).mul (boundExponents (fun i => env (i+1)) ns)

theorem boundExponents_sound (env : ℕ → Interval) (x : ℕ → ℝ)
    (hx : ∀ i, (env i).contains (x i)) (p : Exponents) :
    (boundExponents env p).contains (p.eval x) := by
  induction p generalizing env x with
  | nil => simpa [boundExponents,Exponents.eval] using Interval.point_contains 1
  | cons n ns ih =>
    exact Interval.mul_contains (Interval.pow_contains (hx 0) n)
      (ih (fun i => env (i+1)) (fun i => x (i+1)) (fun i => hx (i+1)))

def boundTerm (env : ℕ → Interval) (p : Term) : Interval :=
  (Interval.point p.2).mul (boundExponents env p.1)

theorem boundTerm_sound (env : ℕ → Interval) (x : ℕ → ℝ)
    (hx : ∀ i, (env i).contains (x i)) (p : Term) :
    (boundTerm env p).contains (p.eval x) := by
  simpa [boundTerm,Term.eval] using
    Interval.mul_contains (Interval.point_contains (p.2 : ℚ)) (boundExponents_sound env x hx p.1)

def bound (env : ℕ → Interval) : Sparse → Interval
  | [] => Interval.point 0
  | t::p => (boundTerm env t).add (bound env p)

theorem bound_sound (env : ℕ → Interval) (x : ℕ → ℝ)
    (hx : ∀ i, (env i).contains (x i)) (p : Sparse) :
    (bound env p).contains (eval x p) := by
  induction p with
  | nil => simpa [bound] using Interval.point_contains 0
  | cons t p ih => exact Interval.add_contains (boundTerm_sound env x hx t) ih

theorem Interval.ne_zero {A : Interval} {x : ℝ} (hx : A.contains x)
    (h : A.excludesZero = true) : x ≠ 0 := by
  change decide (A.hi < 0 ∨ 0 < A.lo) = true at h
  rcases of_decide_eq_true h with hn | hp
  · exact (lt_of_le_of_lt hx.2 (by exact_mod_cast hn)).ne
  · exact (lt_of_lt_of_le (by exact_mod_cast hp) hx.1).ne'

/-- A candidate box is certified impossible using exact rational arithmetic. -/
theorem no_root_in_box (env : ℕ → Interval) (x : ℕ → ℝ)
    (hx : ∀ i, (env i).contains (x i)) (p : Sparse)
    (h : (bound env p).excludesZero = true) : eval x p ≠ 0 :=
  Interval.ne_zero (bound_sound env x hx p) h

end E827.FiveAnchor.Certificate
