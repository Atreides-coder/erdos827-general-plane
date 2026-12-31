module

public import E827FiveAnchorLean.Dense

/-! Fast, exact Kronecker-substitution checking for bivariate integer
identities. The validity proof uses a digit bound, so a zero packed value
certifies an identity rather than just a congruence. -/

@[expose] public section

namespace E827.FiveAnchor.Certificate.Packed

open E827.FiveAnchor.Certificate.Dense

def firstDegree (t : Term) : ℕ := t.1.getD 0 0
def secondDegree (t : Term) : ℕ := t.1.getD 1 0

def place (width : ℕ) (t : Term) : ℕ := firstDegree t + width*secondDegree t

def digit (width : ℕ) (t : Term) : Coeffs :=
  List.replicate (place width t) 0 ++ [t.2]

def flatten (width : ℕ) : Sparse → Coeffs
  | [] => []
  | t::p => plus (digit width t) (flatten width p)

def budget (p : Sparse) : ℕ := (p.map fun t => t.2.natAbs).sum
def width (p : Sparse) : ℕ := (p.map firstDegree).foldr max 0 + 1

def dot {R : Type*} [Ring R] (w : ℕ → R) : Coeffs → R
  | [] => 0
  | a::p => (a : R)*w 0 + dot (fun n => w (n+1)) p

@[simp] theorem dot_nil {R : Type*} [Ring R] (w : ℕ → R) : dot w [] = 0 := rfl

@[simp] theorem dot_cons {R : Type*} [Ring R] (w : ℕ → R) (a : ℤ) (p : Coeffs) :
    dot w (a::p) = (a : R)*w 0 + dot (fun n => w (n+1)) p := rfl

@[simp] theorem dot_plus {R : Type*} [Ring R] (w : ℕ → R) (p q : Coeffs) :
    dot w (plus p q) = dot w p + dot w q := by
  induction p generalizing w q with
  | nil => simp [plus]
  | cons a p ih =>
    cases q with
    | nil => simp [plus]
    | cons b q =>
      simp only [plus,dot_cons,Int.cast_add,add_mul,ih]
      ac_rfl

theorem dot_digit {R : Type*} [Ring R] (w : ℕ → R) (e : ℕ) (c : ℤ) :
    dot w (List.replicate e 0 ++ [c]) = (c : R)*w e := by
  induction e generalizing w with
  | zero => simp
  | succ e ih => simp [List.replicate_succ,ih]

theorem dot_smul {R : Type*} [CommRing R] (w : ℕ → R) (r : R) (p : Coeffs) :
    dot (fun n => r*w n) p = r*dot w p := by
  induction p generalizing w with
  | nil => simp
  | cons a p ih =>
    simp only [dot_cons,ih]
    ring

theorem value_eq_dot {R : Type*} [CommRing R] (x : R) (p : Coeffs) :
    value x p = dot (fun n => x^n) p := by
  induction p with
  | nil => rfl
  | cons a p ih => simp [ih,pow_succ',dot_smul]

theorem eval_two {R : Type*} [CommRing R] (ph : ℕ → R) (t : Term) (ht : t.1.length ≤ 2) :
    t.eval ph = (t.2 : R)*ph 0^(firstDegree t)*ph 1^(secondDegree t) := by
  rcases t with ⟨e,z⟩
  cases e with
  | nil => simp [Term.eval,firstDegree,secondDegree,Exponents.eval]
  | cons a e =>
    cases e with
    | nil => simp [Term.eval,firstDegree,secondDegree,Exponents.eval]
    | cons b e =>
      cases e with
      | nil =>
        simp only [Term.eval,firstDegree,secondDegree,List.getD_cons_zero,List.getD_cons_succ,
          Exponents.eval,zero_add,mul_one]
        ring
      | cons c e => simp at ht

theorem dot_flatten {R : Type*} [Ring R] (w : ℕ → R) (k : ℕ) (p : Sparse) :
    dot w (flatten k p) = (p.map fun t => (t.2 : R)*w (place k t)).sum := by
  induction p with
  | nil => rfl
  | cons t p ih => simp [flatten,digit,dot_digit,ih]

theorem eval_packed_eq {R : Type*} [CommRing R] (k : ℕ) (p : Sparse)
    (ht : ∀ t ∈ p, t.1.length ≤ 2) (x : R) :
    value x (flatten k p) = eval (fun n => if n = 0 then x else x^k) p := by
  rw [value_eq_dot,dot_flatten]
  induction p with
  | nil => rfl
  | cons a p ih =>
    simp only [List.map_cons,List.sum_cons,eval_cons]
    rw [ih (fun t h => ht t (by simp [h]))]
    congr 1
    rw [eval_two _ _ (ht _ (by simp))]
    simp only [ite_true,one_ne_zero,ite_false,place,pow_add,pow_mul]
    ring

theorem first_lt_width (p : Sparse) {t : Term} (h : t ∈ p) : firstDegree t < width p := by
  unfold width
  have le : firstDegree t ≤ (p.map firstDegree).foldr max 0 := by
    induction p with
    | nil => contradiction
    | cons a p ih =>
      rcases List.mem_cons.mp h with rfl | hp
      · exact le_max_left _ _
      · exact (ih hp).trans (le_max_right _ _)
  omega

theorem eval_flatten_decode_at {R : Type*} [CommRing R] (x : ℕ → R) (p : Sparse)
    (k : ℕ) (hk : 0 < k) (hf' : ∀ t ∈ p, firstDegree t < k)
    (ht : ∀ t ∈ p, t.1.length ≤ 2) :
    eval x p = dot (fun n => x 0^(n % k) * x 1^(n / k)) (flatten k p) := by
  rw [dot_flatten]
  have hdecode (t) (hm : t ∈ p) :
      t.eval x = (t.2 : R)*(x 0^(place k t % k)*x 1^(place k t / k)) := by
    have hf := hf' t hm
    have hmod : place k t % k = firstDegree t := by
      rw [place, Nat.add_mul_mod_self_left, Nat.mod_eq_of_lt hf]
    have hdiv : place k t / k = secondDegree t := by
      rw [place, Nat.add_mul_div_left _ _ hk, Nat.div_eq_of_lt hf, zero_add]
    rw [hmod,hdiv,eval_two x t (ht t hm)]
    ring
  have hsum : ∀ q : Sparse, q ⊆ p →
      eval x q = (q.map fun t => (t.2 : R)*(x 0^(place k t % k)*x 1^(place k t / k))).sum := by
    intro q hq
    induction q with
    | nil => rfl
    | cons a q ih =>
      simp only [eval_cons,List.map_cons,List.sum_cons]
      rw [hdecode a (hq (by simp)), ih (fun r hr => hq (by simp [hr]))]
  exact hsum p (fun _ h => h)

theorem eval_flatten_decode {R : Type*} [CommRing R] (x : ℕ → R) (p : Sparse)
    (ht : ∀ t ∈ p, t.1.length ≤ 2) :
    eval x p = dot (fun n => x 0^(n % width p) * x 1^(n / width p)) (flatten (width p) p) :=
  eval_flatten_decode_at x p (width p) (by unfold width; omega)
    (fun _ h => first_lt_width p h) ht

theorem plus_getD (p q : Coeffs) (i : ℕ) : (plus p q).getD i 0 = p.getD i 0 + q.getD i 0 := by
  induction p generalizing q i with
  | nil => simp [plus]
  | cons a p ih =>
    cases q with
    | nil => simp [plus]
    | cons b q =>
      cases i with
      | zero => rfl
      | succ n =>
        simp only [plus,List.getD_cons_succ]
        exact ih q n

theorem digit_bound (k : ℕ) (t : Term) (i : ℕ) :
    |(digit k t).getD i 0| ≤ (t.2.natAbs : ℤ) := by
  have aux (n i : ℕ) (z : ℤ) :
      |(List.replicate n 0 ++ [z]).getD i 0| ≤ (z.natAbs : ℤ) := by
    induction n generalizing i with
    | zero =>
      cases i with
      | zero => simp
      | succ i => simp
    | succ n ih =>
      cases i with
      | zero => simp [List.replicate_succ]
      | succ i =>
        rw [List.replicate_succ,List.cons_append,List.getD_cons_succ]
        exact ih i
  exact aux (place k t) i t.2

theorem flatten_bound (k : ℕ) (p : Sparse) (i : ℕ) :
    |(flatten k p).getD i 0| ≤ (budget p : ℤ) := by
  induction p with
  | nil => simp [flatten,budget]
  | cons a p ih =>
    change |(plus (digit k a) (flatten k p)).getD i 0| ≤
      ((a.2.natAbs + budget p : ℕ) : ℤ)
    rw [plus_getD, Int.natCast_add]
    exact (abs_add_le _ _).trans (add_le_add (digit_bound k a i) ih)

theorem dot_zero_of_value_zero (B : ℤ) (hB : 0 < B) (p : Coeffs)
    (bounded : ∀ i, |p.getD i 0| < B) (h : value B p = 0) (env : ℕ → ℝ) :
    dot env p = 0 := by
  induction p generalizing env with
  | nil => rfl
  | cons a p ih =>
    have h0 : |a| < B := bounded 0
    have val : value B p = 0 := by
      by_contra hn
      have ha : a = -(B*value B p) := by
        change a + B*value B p = 0 at h
        omega
      rw [ha,abs_neg,abs_mul,abs_of_pos hB] at h0
      have hp : 1 ≤ |value B p| := by
        have nn := abs_pos.mpr hn
        omega
      have hb := mul_le_mul_of_nonneg_left hp hB.le
      linarith
    have ha : a = 0 := by simpa [val] using h
    have allTail : ∀ i, |p.getD i 0| < B := fun i => bounded (i+1)
    simp [ha,ih allTail val]

def evalAt (p : Sparse) (stride : ℕ) (B : ℤ) : ℤ :=
  let C := B^stride
  eval (fun n => if n = 0 then B else C) p

theorem eval_zero_of_bounded_pack {p : Sparse} {k : ℕ} {B : ℤ} (hk : 0 < k)
    (hB : (budget p : ℤ) < B)
    (hf : ∀ t ∈ p, firstDegree t < k) (ht : ∀ t ∈ p, t.1.length ≤ 2)
    (hz : evalAt p k B = 0) (x : ℕ → ℝ) : eval x p = 0 := by
  rw [eval_flatten_decode_at x p k hk hf ht]
  refine dot_zero_of_value_zero B (lt_of_le_of_lt (by positivity : 0 ≤ (budget p : ℤ)) hB) _
    (fun i => (flatten_bound k p i).trans_lt hB) ?_ _
  rw [eval_packed_eq _ _ ht]
  exact hz

def vanishes (p : Sparse) : Bool :=
  p.all (fun t => decide (t.1.length ≤ 2)) &&
    decide (evalAt p (width p) (budget p + 2 : ℤ) = 0)

theorem vanishes_sound {p : Sparse} (h : vanishes p = true) (x : ℕ → ℝ) : eval x p = 0 := by
  have checked :
      (∀ t ∈ p, t.1.length ≤ 2) ∧ evalAt p (width p) (budget p + 2 : ℤ) = 0 := by
    simpa [vanishes,List.all_eq_true] using h
  rw [eval_flatten_decode x p checked.1]
  refine dot_zero_of_value_zero (budget p + 2 : ℤ) (by positivity) _ ?_ ?_ _
  · intro i
    have b := flatten_bound (width p) p i
    omega
  · rw [eval_packed_eq _ _ checked.1]
    exact checked.2

end E827.FiveAnchor.Certificate.Packed
