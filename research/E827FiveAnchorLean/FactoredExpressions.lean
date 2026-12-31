module

public import E827FiveAnchorLean.SupportPolynomials

/-! Exact arithmetic-circuit checks for the larger collision identities.
The coefficient bound is computed from the factors without expanding them. -/

@[expose] public section

namespace E827.FiveAnchor

open Certificate Certificate.Packed

inductive Expr where
  | literal (p : Sparse)
  | plus (a b : Expr)
  | times (a b : Expr)

instance : Add Expr := ⟨Expr.plus⟩
instance : Mul Expr := ⟨Expr.times⟩
instance : Sub Expr := ⟨fun a b => a + .literal (c (-1))*b⟩

def Expr.raw : Expr → Sparse
  | .literal p => p
  | .plus a b => a.raw ++ b.raw
  | .times a b => rawProduct a.raw b.raw

def Expr.value {R : Type*} [CommRing R] (env : ℕ → R) : Expr → R
  | .literal p => eval env p
  | .plus a b => a.value env + b.value env
  | .times a b => a.value env * b.value env

@[simp] theorem Expr.value_add {R : Type*} [CommRing R] (env : ℕ → R) (a b : Expr) :
    (a+b).value env = a.value env+b.value env := rfl

@[simp] theorem Expr.value_mul {R : Type*} [CommRing R] (env : ℕ → R) (a b : Expr) :
    (a*b).value env = a.value env*b.value env := rfl

@[simp] theorem Expr.value_sub {R : Type*} [CommRing R] (env : ℕ → R) (a b : Expr) :
    (a-b).value env = a.value env-b.value env := by
  change a.value env + eval env (c (-1))*b.value env = _
  simp [sub_eq_add_neg]

theorem Expr.eval_raw {R : Type*} [CommRing R] (env : ℕ → R) (e : Expr) :
    eval env e.raw = e.value env := by
  induction e with
  | literal p => rfl
  | plus a b ia ib => simp [Expr.raw,Expr.value,ia,ib]
  | times a b ia ib => simp [Expr.raw,Expr.value,eval_rawProduct,ia,ib]

def Expr.stride : Expr → ℕ
  | .literal p => width p
  | .plus a b => max a.stride b.stride
  | .times a b => a.stride+b.stride

theorem Expr.stride_pos (e : Expr) : 0 < e.stride := by
  induction e with
  | literal p => simp [Expr.stride,width]
  | plus a b ha hb => exact ha.trans_le (le_max_left _ _)
  | times a b ha hb => exact Nat.add_pos_left ha _

theorem Expr.firstDegree_lt_stride (e : Expr) {t : Term} (ht : t ∈ e.raw) :
    firstDegree t < e.stride := by
  induction e generalizing t with
  | literal p => exact first_lt_width p ht
  | plus a b ha hb =>
    rcases List.mem_append.mp ht with h | h
    · exact (ha h).trans_le (le_max_left _ _)
    · exact (hb h).trans_le (le_max_right _ _)
  | times a b ha hb =>
    obtain ⟨u,hu,v,hv,rfl⟩ := mem_rawProduct ht
    rw [firstDegree_mul]
    exact Nat.add_lt_add (ha hu) (hb hv)

def Expr.mass : Expr → ℕ
  | .literal p => budget p
  | .plus a b => a.mass+b.mass
  | .times a b => a.mass*b.mass

theorem Expr.budget_raw (e : Expr) : budget e.raw = e.mass := by
  induction e with
  | literal p => rfl
  | plus a b ha hb => simp [Expr.raw,Expr.mass,budget_append,ha,hb]
  | times a b ha hb => simp [Expr.raw,Expr.mass,budget_rawProduct,ha,hb]

def Expr.isBivariate : Expr → Bool
  | .literal p => bivariate p
  | .plus a b | .times a b => a.isBivariate && b.isBivariate

theorem Expr.raw_arity (e : Expr) (h : e.isBivariate = true) :
    ∀ t ∈ e.raw, t.1.length ≤ 2 := by
  induction e with
  | literal p => simpa only [Expr.raw,Expr.isBivariate,bivariate,List.all_eq_true,decide_eq_true_eq] using h
  | plus a b ha hb =>
    have h' : a.isBivariate = true ∧ b.isBivariate = true := by simpa [Expr.isBivariate] using h
    intro t ht
    exact (List.mem_append.mp ht).elim (ha h'.1 t) (hb h'.2 t)
  | times a b ha hb =>
    have h' : a.isBivariate = true ∧ b.isBivariate = true := by simpa [Expr.isBivariate] using h
    exact fun _ ht => arity_product (ha h'.1) (hb h'.2) ht

def Expr.checkZero (e : Expr) : Bool :=
  let base : ℤ := (e.mass + 2 : ℕ)
  e.isBivariate && decide (e.value (fun n => if n = 0 then base else base^e.stride) = 0)

theorem Expr.checkZero_sound {e : Expr} (h : e.checkZero = true) (x : ℕ → ℝ) : e.value x = 0 := by
  let base : ℤ := (e.mass + 2 : ℕ)
  have hh : e.isBivariate = true ∧ e.value (fun n => if n = 0 then base else base^e.stride) = 0 := by
    simpa [Expr.checkZero,base] using h
  rw [← e.eval_raw]
  refine eval_zero_of_bounded_pack e.stride_pos (show (budget e.raw : ℤ) < base by simp [base,e.budget_raw])
    (fun _ ht => e.firstDegree_lt_stride ht) (e.raw_arity hh.1) ?_ x
  simpa only [evalAt,e.eval_raw] using hh.2

abbrev HExpr := HPoint Expr

def HExpr.ofPoly (p : HPoly) : HExpr := ⟨.literal p.x,.literal p.y,.literal p.z⟩

def HExpr.value (env : ℕ → ℝ) (p : HExpr) : HPoint ℝ :=
  ⟨p.x.value env,p.y.value env,p.z.value env⟩

@[simp] theorem HExpr.value_ofPoly (env : ℕ → ℝ) (p : HPoly) :
    (HExpr.ofPoly p).value env = p.eval env := rfl

def HExpr.norm (p q : HExpr) : Expr :=
  let dx := q.x*p.z-p.x*q.z
  let dy := q.y*p.z-p.y*q.z
  dx*dx+dy*dy

def HExpr.area (p q r : HExpr) : Expr :=
  p.x*(q.y*r.z-r.y*q.z)-p.y*(q.x*r.z-r.x*q.z)+p.z*(q.x*r.y-r.x*q.y)

def HExpr.num (p q r : HExpr) : Expr := HExpr.norm p q*HExpr.norm q r*HExpr.norm p r

def HExpr.denom (p q r : HExpr) : Expr :=
  let d := HExpr.area p q r
  let z := p.z*q.z*r.z
  d*d*(z*z)

def HExpr.collision (a : Fin 5 → HExpr) (i j : Fin 10) : Expr :=
  let p := triple i
  let q := triple j
  HExpr.num (a p.1) (a p.2.1) (a p.2.2)*HExpr.denom (a q.1) (a q.2.1) (a q.2.2) -
    HExpr.num (a q.1) (a q.2.1) (a q.2.2)*HExpr.denom (a p.1) (a p.2.1) (a p.2.2)

@[simp] theorem HExpr.value_collision (e : ℕ → ℝ) (a : Fin 5 → HExpr) (i j : Fin 10) :
    (HExpr.collision a i j).value e = HPoint.collision (fun k => (a k).value e) i j := by
  simp [HExpr.collision,HExpr.num,HExpr.denom,HExpr.norm,HExpr.area,HExpr.value,
    HPoint.collision,HPoint.numerator,HPoint.denominator,HPoint.normNumerator,HPoint.determinant,pow_two]

def Expr.product (p : List Sparse) : Expr := p.foldr (fun f acc => .literal f*acc) (.literal (c 1))

@[simp] theorem Expr.value_product (e : ℕ → ℝ) (p : List Sparse) :
    (Expr.product p).value e = eval e (Certificate.product p) := by
  induction p with
  | nil => rfl
  | cons a p ih =>
    change eval e a * (Expr.product p).value e = eval e (mul a (Certificate.product p))
    rw [ih,eval_mul]

def PairFactorization.fastCheck (p q : HPoly) (w : Fin 10) (r : PairFactorization) : Bool :=
  let f := HExpr.collision (fun k => HExpr.ofPoly (HPoly.pairWindow w p q k)) r.first r.second
  decide (r.scale ≠ 0) && (f - Expr.literal (c r.scale) * Expr.product r.factors).checkZero

theorem PairFactorization.fast_factor_zero {p q : HPoly} {w : Fin 10} {r : PairFactorization}
    (check : r.fastCheck p q w = true) (env : ℕ → ℝ)
    (h : HPoint.collision (homogeneousPairWindow w (p.eval env) (q.eval env)) r.first r.second = 0) :
    ∃ f ∈ r.factors, eval env f = 0 := by
  let f := HExpr.collision (fun k => HExpr.ofPoly (HPoly.pairWindow w p q k)) r.first r.second
  have tests : r.scale ≠ 0 ∧ (f - Expr.literal (c r.scale)*Expr.product r.factors).checkZero = true := by
    simpa [PairFactorization.fastCheck,f] using check
  have e := Expr.checkZero_sound tests.2 env
  simp only [f,Expr.value_sub,HExpr.value_collision,HExpr.value_ofPoly,HPoly.eval_pairWindow,
    h,Expr.value_product,Expr.value,eval_c,zero_sub,neg_eq_zero] at e
  have hn : (r.scale : ℝ) ≠ 0 := by exact_mod_cast tests.1
  exact exists_zero_of_eval_product_eq_zero ((mul_eq_zero.mp e).resolve_left hn)

end E827.FiveAnchor
