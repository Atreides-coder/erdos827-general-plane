module

public import Mathlib
public import E827FiveAnchorLean.Elimination

/-! Exact integer Horner arithmetic for root-isolation certificates. -/

@[expose] public section

namespace E827.FiveAnchor.Certificate.Dense

abbrev Coeffs := List ℤ

def value {R : Type*} [Ring R] (x : R) : Coeffs → R
  | [] => 0
  | a::p => (a : R) + x * value x p

def plus : Coeffs → Coeffs → Coeffs
  | [], q => q
  | p, [] => p
  | a::p, b::q => (a+b) :: plus p q

def scale (a : ℤ) (p : Coeffs) : Coeffs := p.map (a * ·)

def timesLin (a b : ℤ) (p : Coeffs) : Coeffs := plus (scale a p) (0 :: scale b p)

@[simp] theorem value_nil {R : Type*} [Ring R] (x : R) : value x [] = 0 := rfl

@[simp] theorem value_cons {R : Type*} [Ring R] (x : R) (a : ℤ) (p : Coeffs) :
    value x (a::p) = (a : R) + x * value x p := rfl

@[simp] theorem value_plus {R : Type*} [Ring R] (x : R) (p q : Coeffs) :
    value x (plus p q) = value x p + value x q := by
  induction p generalizing q with
  | nil => simp [plus]
  | cons a p ih =>
    cases q with
    | nil => simp [plus]
    | cons b q =>
      simp only [plus,value_cons,ih,Int.cast_add,mul_add]
      ac_rfl

@[simp] theorem value_scale {R : Type*} [CommRing R] (x : R) (a : ℤ) (p : Coeffs) :
    value x (scale a p) = (a : R)*value x p := by
  induction p with
  | nil => simp [scale]
  | cons b p ih =>
    change ((a*b : ℤ) : R) + x * value x (scale a p) = (a : R)*((b : R)+x*value x p)
    rw [ih, Int.cast_mul]
    ring

@[simp] theorem value_timesLin {R : Type*} [CommRing R] (x : R) (a b : ℤ) (p : Coeffs) :
    value x (timesLin a b p) = ((a : R)+(b : R)*x)*value x p := by
  simp [timesLin]
  ring

/-- The numerator of a linear-fractional substitution, together with the
denominator to the power `p.length`. The degree of a padded list is harmless. -/
def hom (a b c d : ℤ) : Coeffs → Coeffs × Coeffs
  | [] => ([],[1])
  | u::p =>
    let (q,r) := hom a b c d p
    (plus (scale u r) (timesLin a b q), timesLin c d r)

theorem value_hom_den {R : Type*} [CommRing R] (t : R) (a b c d : ℤ) (p : Coeffs) :
    value t (hom a b c d p).2 = ((c : R)+(d : R)*t)^p.length := by
  induction p with
  | nil => simp [hom]
  | cons u p ih =>
    change value t (timesLin c d (hom a b c d p).2) = _
    rw [value_timesLin,ih]
    simp [pow_succ',mul_comm]

theorem value_hom_cross {R : Type*} [CommRing R] (t x : R) (a b c d : ℤ) (p : Coeffs)
    (h : (a : R)+(b : R)*t = x*((c : R)+(d : R)*t)) :
    value t (hom a b c d p).1 * ((c : R)+(d : R)*t) =
      value t (hom a b c d p).2 * value x p := by
  induction p with
  | nil => simp [hom]
  | cons u p ih =>
    change value t (plus (scale u (hom a b c d p).2) (timesLin a b (hom a b c d p).1)) *
      ((c : R)+(d : R)*t) = value t (timesLin c d (hom a b c d p).2) *
        ((u : R)+x*value x p)
    simp only [value_plus,value_scale,value_timesLin]
    rw [h,add_mul,mul_assoc (x * _) _ _,ih]
    ring

theorem value_int_cast (p : Coeffs) (z : ℤ) :
    ((value z p : ℤ) : ℝ) = value (z : ℝ) p := by
  induction p with
  | nil => simp
  | cons a p ih => simp [ih]

noncomputable def asPoly : Coeffs → Polynomial ℝ
  | [] => 0
  | a::p => Polynomial.C (a : ℝ) + Polynomial.X * asPoly p

@[simp] theorem eval_asPoly (p : Coeffs) (x : ℝ) :
    (asPoly p).eval x = value x p := by
  induction p with
  | nil => simp [asPoly]
  | cons a p ih => simp [asPoly,ih]

def derivAux (n : ℕ) : Coeffs → Coeffs
  | [] => []
  | a::p => ((n : ℤ)*a) :: derivAux (n+1) p

def derivative : Coeffs → Coeffs
  | [] => []
  | _::p => derivAux 1 p

theorem asPoly_derivAux (p : Coeffs) (n : ℕ) :
    asPoly (derivAux n p) =
      Polynomial.C (n : ℝ) * asPoly p + Polynomial.X * (asPoly p).derivative := by
  induction p generalizing n with
  | nil => simp [derivAux,asPoly]
  | cons a p ih =>
    simp only [asPoly,derivAux,Int.cast_mul,Int.cast_natCast,ih,Polynomial.derivative_add,
      Polynomial.derivative_C,Polynomial.derivative_mul,Polynomial.derivative_X,zero_add,
      one_mul,Nat.cast_add,Nat.cast_one,Polynomial.C_add,Polynomial.C_mul,map_one]
    ring

theorem asPoly_derivative (p : Coeffs) :
    asPoly (derivative p) = (asPoly p).derivative := by
  cases p with
  | nil => simp [asPoly,derivative]
  | cons a p => simp [asPoly,derivative,asPoly_derivAux,Polynomial.derivative_mul]

def positive : Coeffs → Bool
  | [] => false
  | a::p => decide (0 < a) && p.all (fun u => decide (0 ≤ u))

def negative : Coeffs → Bool
  | [] => false
  | a::p => decide (a < 0) && p.all (fun u => decide (u ≤ 0))

def sameSign (p : Coeffs) : Bool := positive p || negative p

theorem value_nonneg_of_all {t : ℝ} (ht : 0 ≤ t) (p : Coeffs)
    (h : p.all (fun u => decide (0 ≤ u)) = true) : 0 ≤ value t p := by
  induction p with
  | nil => simp
  | cons a p ih =>
    have parts : 0 ≤ a ∧ p.all (fun u => decide (0 ≤ u)) = true := by simpa using h
    exact add_nonneg (by exact_mod_cast parts.1) (mul_nonneg ht (ih parts.2))

theorem value_nonpos_of_all {t : ℝ} (ht : 0 ≤ t) (p : Coeffs)
    (h : p.all (fun u => decide (u ≤ 0)) = true) : value t p ≤ 0 := by
  induction p with
  | nil => simp
  | cons a p ih =>
    have parts : a ≤ 0 ∧ p.all (fun u => decide (u ≤ 0)) = true := by simpa using h
    exact add_nonpos (by exact_mod_cast parts.1) (mul_nonpos_of_nonneg_of_nonpos ht (ih parts.2))

theorem value_ne_zero_of_sameSign {t : ℝ} (ht : 0 ≤ t) (p : Coeffs)
    (h : sameSign p = true) : value t p ≠ 0 := by
  cases p with
  | nil => simp [sameSign,positive,negative] at h
  | cons a p =>
    have cases :
        (0 < a ∧ p.all (fun u => decide (0 ≤ u)) = true) ∨
        (a < 0 ∧ p.all (fun u => decide (u ≤ 0)) = true) := by
      simpa [sameSign,positive,negative] using h
    rcases cases with ⟨hp,hs⟩ | ⟨hn,hs⟩
    · exact (add_pos_of_pos_of_nonneg (by exact_mod_cast hp : 0 < (a : ℝ))
        (mul_nonneg ht (value_nonneg_of_all ht p hs))).ne'
    · exact (add_neg_of_neg_of_nonpos (by exact_mod_cast hn : (a : ℝ) < 0)
        (mul_nonpos_of_nonneg_of_nonpos ht (value_nonpos_of_all ht p hs))).ne

end E827.FiveAnchor.Certificate.Dense
