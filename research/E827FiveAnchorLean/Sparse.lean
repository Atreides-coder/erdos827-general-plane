module

public import Mathlib.RingTheory.Polynomial.Resultant.Basic
public import Mathlib.Tactic

/-! A kernel-computable checker for integer polynomial identities. The zero
propagation lemmas make externally computed identities safe to replay. -/

@[expose] public section

namespace E827.FiveAnchor.Certificate

abbrev Exponents := List ℕ
abbrev Term := Exponents × ℤ
abbrev Sparse := List Term

def Exponents.plus : Exponents → Exponents → Exponents
  | [], f => f
  | e, [] => e
  | i::e, j::f => (i+j) :: plus e f

def Exponents.eval {R : Type*} [CommSemiring R] (x : ℕ → R) : Exponents → R
  | [] => 1
  | i::e => x 0 ^ i * eval (fun n => x (n+1)) e

theorem Exponents.eval_plus {R : Type*} [CommSemiring R] (x : ℕ → R) (a b : Exponents) :
    (a.plus b).eval x = a.eval x * b.eval x := by
  induction a generalizing x b with
  | nil => simp [Exponents.plus, Exponents.eval]
  | cons i a ih =>
    cases b with
    | nil => simp [Exponents.plus, Exponents.eval]
    | cons j b =>
      simp only [Exponents.plus, Exponents.eval, ih, pow_add]
      ac_rfl

def Term.eval {R : Type*} [CommRing R] (x : ℕ → R) (a : Term) : R :=
  (a.2 : R) * a.1.eval x

def Term.mul (a b : Term) : Term :=
  (a.1.plus b.1, a.2*b.2)

theorem Term.eval_mul {R : Type*} [CommRing R] (x : ℕ → R) (a b : Term) :
    (a.mul b).eval x = a.eval x * b.eval x := by
  simp only [Term.eval, Term.mul, Exponents.eval_plus, Int.cast_mul]
  ac_rfl

def eval {R : Type*} [CommRing R] (x : ℕ → R) : Sparse → R
  | [] => 0
  | t::p => t.eval x + eval x p

@[simp] theorem eval_nil {R : Type*} [CommRing R] (x : ℕ → R) : eval x [] = 0 := rfl

@[simp] theorem eval_cons {R : Type*} [CommRing R] (x : ℕ → R) (t : Term) (p : Sparse) :
    eval x (t::p) = t.eval x + eval x p := rfl

@[simp] theorem eval_append {R : Type*} [CommRing R] (x : ℕ → R) (p q : Sparse) :
    eval x (p++q) = eval x p + eval x q := by
  induction p with
  | nil => simp
  | cons a p ih => simp [ih, add_assoc]

theorem eval_perm {R : Type*} [CommRing R] (x : ℕ → R) {p q : Sparse}
    (h : List.Perm p q) : eval x p = eval x q := by
  induction h with
  | nil => rfl
  | cons a h ih => simp [ih]
  | swap a b l => simp [add_left_comm]
  | trans _ _ h₁ h₂ => exact h₁.trans h₂

def collect (current : Term) : Sparse → Sparse
  | [] => [current]
  | a::p =>
    if current.1 = a.1 then collect (a.1,current.2+a.2) p
    else current :: collect a p

theorem eval_collect {R : Type*} [CommRing R] (x : ℕ → R)
    (t : Term) (p : Sparse) : eval x (collect t p) = t.eval x + eval x p := by
  induction p generalizing t with
  | nil => simp [collect]
  | cons a p ih =>
    by_cases h : t.1 = a.1 <;> simp [collect, h, ih, Term.eval, add_mul, add_assoc]

def combine : Sparse → Sparse
  | [] => []
  | a::p => collect a p

theorem eval_combine {R : Type*} [CommRing R] (x : ℕ → R) (p : Sparse) :
    eval x (combine p) = eval x p := by
  cases p with
  | nil => rfl
  | cons a p => simp [combine,eval_collect]

def Exponents.trim : Exponents → Exponents
  | [] => []
  | i::e =>
    let f := trim e
    if i = 0 ∧ f = [] then [] else i::f

@[simp] theorem Exponents.eval_trim {R : Type*} [CommSemiring R] (x : ℕ → R)
    (e : Exponents) : e.trim.eval x = e.eval x := by
  induction e generalizing x with
  | nil => rfl
  | cons i e ih =>
    change Exponents.eval x (if i = 0 ∧ Exponents.trim e = [] then [] else i::Exponents.trim e) =
      Exponents.eval x (i::e)
    split
    · rename_i h
      simp only [h.1, Exponents.eval, pow_zero, one_mul]
      simpa [h.2,Exponents.eval] using ih (fun n => x (n+1))
    · rw [Exponents.eval, Exponents.eval, ih]

def trimTerm (t : Term) : Term := (t.1.trim,t.2)

/-- Kernel reduction uses an explicit natural-number recursion bound for both
merging and sorting. This avoids reducing well-founded recursion proofs when
checking a large certificate. -/
def mergeTerms : ℕ → Sparse → Sparse → Sparse
  | 0, p, q => p++q
  | _+1, [], q => q
  | _+1, p, [] => p
  | n+1, a::p, b::q =>
    if compare a.1 b.1 == .gt then b :: mergeTerms n (a::p) q
    else a :: mergeTerms n p (b::q)

theorem eval_mergeTerms {R : Type*} [CommRing R] (x : ℕ → R) (n : ℕ) (p q : Sparse) :
    eval x (mergeTerms n p q) = eval x p + eval x q := by
  induction n generalizing p q with
  | zero => simp [mergeTerms]
  | succ n ih =>
    cases p with
    | nil => simp [mergeTerms]
    | cons a p =>
      cases q with
      | nil => simp [mergeTerms]
      | cons b q =>
        simp only [mergeTerms]
        split <;> simp [ih] <;> ac_rfl

def sortTerms : ℕ → Sparse → Sparse
  | 0, p => p
  | _+1, [] => []
  | _+1, [a] => [a]
  | n+1, a::b::p =>
    let full := a::b::p
    let cut := full.length / 2
    mergeTerms full.length (sortTerms n (full.take cut)) (sortTerms n (full.drop cut))

theorem eval_sortTerms {R : Type*} [CommRing R] (x : ℕ → R) (n : ℕ) (p : Sparse) :
    eval x (sortTerms n p) = eval x p := by
  induction n generalizing p with
  | zero => rfl
  | succ n ih =>
    cases p with
    | nil => rfl
    | cons a p =>
      cases p with
      | nil => rfl
      | cons b p =>
        simp only [sortTerms,eval_mergeTerms,ih]
        rw [← eval_append,List.take_append_drop]

def compact (p : Sparse) : Sparse :=
  (combine (sortTerms p.length (p.map trimTerm))).filter
    (fun t => t.2 != 0)

theorem eval_filter_nonzero {R : Type*} [CommRing R] (x : ℕ → R) (p : Sparse) :
    eval x (p.filter (fun t => t.2 != 0)) = eval x p := by
  induction p with
  | nil => rfl
  | cons a p ih =>
    by_cases h : a.2 = 0 <;> simp [h, Term.eval, ih]

@[simp] theorem eval_compact {R : Type*} [CommRing R] (x : ℕ → R) (p : Sparse) :
    eval x (compact p) = eval x p := by
  unfold compact
  rw [eval_filter_nonzero, eval_combine, eval_sortTerms]
  induction p with
  | nil => rfl
  | cons a p ih => simp [ih, trimTerm, Term.eval]

def add (p q : Sparse) : Sparse := compact (p++q)

def timesTerm (t : Term) (p : Sparse) : Sparse := p.map (Term.mul t)

def mul (p q : Sparse) : Sparse := compact (p.flatMap fun a => timesTerm a q)

def c (z : ℤ) : Sparse := [([],z)]

def agrees (p q : Sparse) : Bool := decide (compact p = compact q)

theorem agrees_sound {p q : Sparse} (h : agrees p q = true) {R : Type*} [CommRing R]
    (x : ℕ → R) : eval x p = eval x q := by
  have he : compact p = compact q := of_decide_eq_true h
  simpa using congrArg (eval x) he

@[simp] theorem eval_add {R : Type*} [CommRing R] (x : ℕ → R) (p q : Sparse) :
    eval x (add p q) = eval x p + eval x q := by simp [add]

theorem eval_timesTerm {R : Type*} [CommRing R] (x : ℕ → R) (t : Term) (p : Sparse) :
    eval x (timesTerm t p) = t.eval x * eval x p := by
  induction p with
  | nil => simp [timesTerm]
  | cons a p ih =>
    change eval x (t.mul a :: timesTerm t p) = t.eval x * eval x (a::p)
    simp [Term.eval_mul, ih, mul_add]

@[simp] theorem eval_mul {R : Type*} [CommRing R] (x : ℕ → R) (p q : Sparse) :
    eval x (mul p q) = eval x p * eval x q := by
  unfold mul
  rw [eval_compact]
  induction p with
  | nil => simp
  | cons a p ih => simp [eval_timesTerm, ih, add_mul]

@[simp] theorem eval_c {R : Type*} [CommRing R] (x : ℕ → R) (z : ℤ) :
    eval x (c z) = (z : R) := by simp [c, Term.eval, Exponents.eval]

def neg (p : Sparse) : Sparse := timesTerm ([], -1) p

def sub (p q : Sparse) : Sparse := add p (neg q)

def sq (p : Sparse) : Sparse := mul p p

def var (index : ℕ) : Sparse := [(List.replicate index 0 ++ [1],1)]

theorem eval_monomial_single {R : Type*} [CommRing R] (x : ℕ → R) (index : ℕ) :
    Exponents.eval x (List.replicate index 0 ++ [1]) = x index := by
  induction index generalizing x with
  | zero => simp [Exponents.eval]
  | succ n ih =>
    simp only [List.replicate_succ, List.cons_append, Exponents.eval, pow_zero, one_mul, ih]

@[simp] theorem eval_var {R : Type*} [CommRing R] (x : ℕ → R) (index : ℕ) :
    eval x (var index) = x index := by
  simp [var,Term.eval,eval_monomial_single]

@[simp] theorem eval_neg {R : Type*} [CommRing R] (x : ℕ → R) (p : Sparse) :
    eval x (neg p) = -eval x p := by
  simp [neg,eval_timesTerm,Term.eval,Exponents.eval]

@[simp] theorem eval_sub {R : Type*} [CommRing R] (x : ℕ → R) (p q : Sparse) :
    eval x (sub p q) = eval x p - eval x q := by
  simp [sub, sub_eq_add_neg]

@[simp] theorem eval_sq {R : Type*} [CommRing R] (x : ℕ → R) (p : Sparse) :
    eval x (sq p) = eval x p ^ 2 := by
  simp [sq, pow_two]

def product (q : List Sparse) : Sparse := q.foldr mul (c 1)

@[simp] theorem eval_product {R : Type*} [CommRing R] (x : ℕ → R) (ps : List Sparse) :
    eval x (product ps) = (ps.map (eval x)).prod := by
  induction ps with
  | nil => simp [product]
  | cons a ps ih =>
    change eval x (mul a (product ps)) = ((a::ps).map (eval x)).prod
    simp [ih]

theorem exists_zero_of_eval_product_eq_zero {x : ℕ → ℝ} {ps : List Sparse}
    (h : eval x (product ps) = 0) : ∃ p ∈ ps, eval x p = 0 := by
  induction ps with
  | nil => simp at h
  | cons p ps ih =>
    have he : eval x p * eval x (product ps) = 0 := by simpa using h
    rcases mul_eq_zero.mp he with hp | hps
    · exact ⟨p,List.mem_cons_self,hp⟩
    · obtain ⟨q,hq,hz⟩ := ih hps
      exact ⟨q,List.mem_cons_of_mem _ hq,hz⟩


/-- Verification of a Bézout witness. Multipliers are data from an untrusted
generator; only the checked identity is used to propagate the zero. -/
theorem zero_of_bezout {p q elimination a b : Sparse}
    (cert : agrees (add (mul a p) (mul b q)) elimination = true)
    (x : ℕ → ℝ) (hp : eval x p = 0) (hq : eval x q = 0) :
    eval x elimination = 0 := by
  simpa [hp,hq] using (agrees_sound cert x).symm

/-- Verification of an excluded factor from a divisibility witness. -/
theorem factor_ne_zero {bad factor quotient : Sparse}
    (cert : agrees bad (mul factor quotient) = true)
    (x : ℕ → ℝ) (hn : eval x bad ≠ 0) : eval x factor ≠ 0 := by
  intro hf
  apply hn
  rw [agrees_sound cert x,eval_mul,hf,zero_mul]

/-- Soundness of a certificate ruling out a common zero altogether. -/
theorem no_common_zero {p q a b : Sparse} {k : ℤ} (hk : k ≠ 0)
    (cert : agrees (add (mul a p) (mul b q)) (c k) = true)
    (x : ℕ → ℝ) (hp : eval x p = 0) (hq : eval x q = 0) : False := by
  have h := zero_of_bezout cert x hp hq
  simp [hk] at h

/-- Elimination is sound under specialization, even when the specialized
leading coefficient vanishes. The degree hypotheses refer to the input
polynomials over the coefficient ring, before specialization. -/
theorem resultant_zero_at_common_root {R S : Type*} [CommRing R] [CommRing S]
    (φ : R →+* S) (f g : Polynomial R) (m n : ℕ)
    (hf : f.natDegree ≤ m) (hg : g.natDegree ≤ n) (hd : m ≠ 0 ∨ n ≠ 0)
    (x : S) (h₁ : f.eval₂ φ x = 0) (h₂ : g.eval₂ φ x = 0) :
    φ (f.resultant g m n) = 0 := by
  obtain ⟨a,b,_,_,h⟩ := Polynomial.exists_mul_add_mul_eq_C_resultant f g hf hg hd
  have he := congrArg (fun p : Polynomial R => p.eval₂ φ x) h
  simpa [Polynomial.eval₂_add, Polynomial.eval₂_mul, h₁, h₂] using he.symm

end E827.FiveAnchor.Certificate
