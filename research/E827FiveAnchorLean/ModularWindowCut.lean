module

public import E827FiveAnchorLean.WindowIntersection

/-! A modular Bézout certificate for two entire collections of univariate
factors. Integer packing verifies each product before reducing coefficients.
A degree test makes the resultant obstruction valid in characteristic zero. -/

@[expose] public section

namespace E827.FiveAnchor

open Certificate Certificate.Dense Polynomial

namespace WindowMod

def mass (p : Coeffs) : ℕ := (p.map Int.natAbs).sum

theorem mass_plus (p q : Coeffs) : mass (plus p q) ≤ mass p + mass q := by
  induction p generalizing q with
  | nil => simp [mass,plus]
  | cons a p ih =>
    cases q with
    | nil => simp [plus,mass]
    | cons b q =>
      change (a+b).natAbs + mass (plus p q) ≤ (a.natAbs+mass p)+(b.natAbs+mass q)
      have h := Int.natAbs_add_le a b
      have := ih q
      omega

theorem mass_scale (a : ℤ) (p : Coeffs) : mass (Dense.scale a p) = a.natAbs*mass p := by
  induction p with
  | nil => simp [mass,Dense.scale]
  | cons b p ih =>
    change (a*b).natAbs + mass (Dense.scale a p) = a.natAbs*(b.natAbs+mass p)
    rw [Int.natAbs_mul,ih,Nat.mul_add]

theorem value_mul_any {R : Type*} [CommRing R] (x : R) (p q : Coeffs) :
    value x (multiply p q) = value x p * value x q := by
  induction p with
  | nil => simp [multiply]
  | cons a p ih => simp [multiply,ih,add_mul,mul_assoc]

theorem mass_mul (p q : Coeffs) : mass (multiply p q) ≤ mass p * mass q := by
  induction p with
  | nil => simp [mass,multiply]
  | cons a p ih =>
    refine (mass_plus _ _).trans ?_
    rw [mass_scale]
    change a.natAbs*mass q + (0 + mass (multiply p q)) ≤ (a.natAbs+mass p)*mass q
    rw [Nat.add_mul,zero_add]
    omega

theorem packed_zero {B : ℤ} {p : Coeffs} (bounded : (mass p : ℤ) < B)
    (zero : value B p = 0) {R : Type*} [CommRing R] (x : R) : value x p = 0 := by
  induction p with
  | nil => rfl
  | cons a p ih =>
    change a + B*value B p = 0 at zero
    change ((a.natAbs + mass p : ℕ) : ℤ) < B at bounded
    have hB : 0 < B := by omega
    have ha : a = -(B*value B p) := by omega
    have tail : value B p = 0 := by
      by_contra hn
      have ge : 1 ≤ |value B p| := by have := abs_pos.mpr hn; omega
      have h := mul_le_mul_of_nonneg_left ge hB.le
      have ab := congrArg abs ha
      rw [abs_neg,abs_mul,abs_of_pos hB,← Int.natCast_natAbs] at ab
      omega
    have az : a = 0 := by simpa [tail] using zero
    have small : (mass p : ℤ) < B := by omega
    simp [az,ih small tail]

/-- In Z[X], verify a*b+c*d=e+m*w. -/
def identity (m : ℤ) (a b c d e w : Coeffs) : Bool :=
  let B : ℤ := (mass a*mass b + mass c*mass d + mass e + m.natAbs*mass w + 2 : ℕ)
  decide (value B a * value B b + value B c * value B d = value B e + m * value B w)

theorem identity_sound {m : ℤ} {a b c d e w : Coeffs} (h : identity m a b c d e w = true)
    {R : Type*} [CommRing R] (x : R) :
    value x a * value x b + value x c * value x d = value x e + (m : R) * value x w := by
  let B : ℤ := (mass a*mass b + mass c*mass d + mass e + m.natAbs*mass w + 2 : ℕ)
  let p := plus (plus (multiply a b) (multiply c d)) (plus (Dense.scale (-1) e) (Dense.scale (-m) w))
  have bound : (mass p : ℤ) < B := by
    have h₁ := mass_plus (plus (multiply a b) (multiply c d)) (plus (Dense.scale (-1) e) (Dense.scale (-m) w))
    have h₂ := mass_plus (multiply a b) (multiply c d)
    have h₃ := mass_plus (Dense.scale (-1) e) (Dense.scale (-m) w)
    rw [mass_scale,mass_scale,Int.natAbs_neg] at h₃
    have := mass_mul a b
    have := mass_mul c d
    dsimp only [B,p]
    simp only [Int.natAbs_neg,Int.natAbs_one,one_mul] at h₃
    omega
  have test := of_decide_eq_true h
  change value B a * value B b + value B c * value B d = value B e + m*value B w at test
  have v : value B p = 0 := by
    simp only [p,value_plus,value_mul_any,value_scale,Int.cast_id,neg_mul,one_mul]
    linarith
  have z := packed_zero bound v x
  simp only [p,value_plus,value_mul_any,value_scale,Int.cast_neg,Int.cast_one,neg_mul,one_mul] at z
  linear_combination z

noncomputable abbrev modPoly (prime : ℕ) (p : Coeffs) : Polynomial (ZMod prime) :=
  value (X : Polynomial (ZMod prime)) p

theorem map_value_poly {R S : Type*} [CommRing R] [CommRing S] (f : R →+* S) (p : Coeffs) :
    (value (X : Polynomial R) p).map f = value (X : Polynomial S) p := by
  induction p with
  | nil => simp
  | cons a p ih => simp [ih]

theorem eval_value_poly (p : Coeffs) (x : ℝ) :
    (value (X : Polynomial ℤ) p).eval₂ (Int.castRingHom ℝ) x = value x p := by
  induction p with
  | nil => simp
  | cons a p ih =>
    simp [eval₂_add,eval₂_mul,ih]
    rw [← map_intCast (C : ℤ →+* Polynomial ℤ) a, eval₂_C]
    simp

theorem degree_coeffs {R : Type*} [CommRing R] (p : Coeffs) :
    (value (X : Polynomial R) p).natDegree ≤ p.length - 1 := by
  induction p with
  | nil => simp
  | cons a p ih =>
    cases p with
    | nil => simp
    | cons b q =>
      apply (natDegree_add_le ..).trans
      apply max_le
      · simp
      · exact (natDegree_mul_le ..).trans (by have := @natDegree_X_le R _; simp at ih ⊢; omega)

theorem coeff_value_poly {R : Type*} [CommRing R] (p : Coeffs) (k : ℕ) :
    (value (X : Polynomial R) p).coeff k = (p.getD k 0 : ℤ) := by
  induction p generalizing k with
  | nil => simp
  | cons a p ih =>
    cases k with
    | zero => simp
    | succ k =>
      simp [ih]
      rw [← map_intCast (C : R →+* Polynomial R) a,coeff_C_succ]

def degreeOK (m : ℕ) (p : Coeffs) : Bool :=
  decide (1 < p.length) && decide (p.getD (p.length-1) 0 % (m : ℤ) ≠ 0)

theorem degree_mod {m : ℕ} {p : Coeffs} (h : degreeOK m p = true) :
    (modPoly m p).natDegree = p.length-1 ∧ 0 < p.length-1 := by
  obtain ⟨len,hn⟩ : 1 < p.length ∧ p.getD (p.length-1) 0 % (m : ℤ) ≠ 0 := by simpa [degreeOK] using h
  refine ⟨le_antisymm (degree_coeffs p) (le_natDegree_of_ne_zero ?_),by omega⟩
  rw [coeff_value_poly]
  simpa only [ne_eq,ZMod.intCast_zmod_eq_zero_iff_dvd,Int.dvd_iff_emod_eq_zero] using hn

theorem no_common {m : ℕ} [Fact m.Prime] {p q : Coeffs}
    (hp : degreeOK m p = true) (hq : degreeOK m q = true)
    (coprime : IsCoprime (modPoly m p) (modPoly m q)) {x : ℝ} (zp : value x p = 0) (zq : value x q = 0) :
    False := by
  let a := value (X : Polynomial ℤ) p
  let b := value (X : Polynomial ℤ) q
  have dp := degree_mod hp
  have dq := degree_mod hq
  have hz := resultant_zero_at_common_root (Int.castRingHom ℝ) a b (p.length-1) (q.length-1)
    (degree_coeffs p) (degree_coeffs q) (Or.inl dp.2.ne') x
    ((eval_value_poly p x).trans zp) ((eval_value_poly q x).trans zq)
  have iz : a.resultant b (p.length-1) (q.length-1) = 0 := Int.cast_eq_zero.mp hz
  have z := congrArg (Int.castRingHom (ZMod m)) iz
  simp only [← Polynomial.resultant_map_map,map_zero,a,b] at z
  rw [map_value_poly (Int.castRingHom (ZMod m)) p,map_value_poly (Int.castRingHom (ZMod m)) q] at z
  apply (Polynomial.resultant_ne_zero _ _ coprime)
  simpa only [dp.1,dq.1] using z


/-- Little-endian blocks of signed coefficient digits. All decoded values are
checked against the polynomial identities and the original factor pools. -/
def unpackBlock (bits : ℕ) : ℕ → ℕ → Coeffs
  | 0, _ => []
  | n+1, v =>
    let z := v &&& (2^bits-1)
    let a : ℤ := (z >>> 1 : ℕ)
    (if z % 2 = 0 then a else -a-1) :: unpackBlock bits n (v >>> bits)

def unpack (blocks : List (ℕ × ℕ × ℕ)) : Coeffs :=
  blocks.flatMap fun (n,b,v) => unpackBlock b n v

inductive ProductTree where
  | leaf (p : Coeffs)
  | node (left right : ProductTree) (out quotient : Coeffs)

def ProductTree.output : ProductTree → Coeffs
  | .leaf p => p
  | .node _ _ p _ => p

def ProductTree.inputs : ProductTree → List Coeffs
  | .leaf p => [p]
  | .node a b _ _ => a.inputs ++ b.inputs

def ProductTree.valid (m : ℕ) : ProductTree → Bool
  | .leaf p => degreeOK m p
  | .node a b p w => a.valid m && b.valid m && identity m a.output b.output [] [] p w

theorem zero_modulus (m : ℕ) : ((m : ℤ) : Polynomial (ZMod m)) = 0 := by
  simp

theorem ProductTree.spec {m : ℕ} {tree : ProductTree} (h : tree.valid m = true)
    {p : Coeffs} (hp : p ∈ tree.inputs) : degreeOK m p = true ∧ modPoly m p ∣ modPoly m tree.output := by
  induction tree with
  | leaf q =>
    obtain rfl : p = q := by simpa [inputs] using hp
    exact ⟨h,dvd_refl _⟩
  | node a b out w ia ib =>
    obtain ⟨ha,hb,hi⟩ : a.valid m = true ∧ b.valid m = true ∧
        identity (m : ℤ) a.output b.output [] [] out w = true := by simpa [valid,and_assoc] using h
    have eq := identity_sound hi (X : Polynomial (ZMod m))
    simp only [value_nil,zero_mul,add_zero,zero_modulus,zero_mul] at eq
    change degreeOK m p = true ∧ modPoly m p ∣ modPoly m out
    change modPoly m a.output * modPoly m b.output = modPoly m out at eq
    rw [← eq]
    rcases List.mem_append.mp hp with left | right
    · obtain ⟨deg,dvd⟩ := ia ha left
      exact ⟨deg,dvd_mul_of_dvd_left dvd _⟩
    · obtain ⟨deg,dvd⟩ := ib hb right
      exact ⟨deg,dvd_mul_of_dvd_right dvd _⟩

structure Separation where
  deleted : ProductTree
  others : ProductTree
  a : Coeffs
  b : Coeffs
  quotient : Coeffs

def Separation.valid (m : ℕ) (r : Separation) (prior other keep : List Coeffs) : Bool :=
  prior.all (fun p => keep.contains p || r.deleted.inputs.contains p) &&
  other.all (fun q => r.others.inputs.contains q) &&
  r.deleted.valid m && r.others.valid m &&
  identity m r.a r.deleted.output r.b r.others.output [1] r.quotient

theorem Separation.narrow {m : ℕ} [Fact m.Prime] {r : Separation} {prior other keep : List Coeffs}
    (ok : r.valid m prior other keep = true) {x : ℝ} (h₁ : HasRoot x prior) (h₂ : HasRoot x other) :
    HasRoot x keep := by
  obtain ⟨hk,ho,hl,hr,bez⟩ :
      prior.all (fun p => keep.contains p || r.deleted.inputs.contains p) = true ∧
      other.all (fun q => r.others.inputs.contains q) = true ∧
      r.deleted.valid m = true ∧ r.others.valid m = true ∧
      identity (m : ℤ) r.a r.deleted.output r.b r.others.output [1] r.quotient = true := by
    simpa [valid,and_assoc] using ok
  obtain ⟨p,hp,zp⟩ := h₁
  obtain ⟨q,hq,zq⟩ := h₂
  rcases Bool.or_eq_true_iff.mp (List.all_eq_true.mp hk p hp) with yes | no
  · exact ⟨p,by simpa using yes,zp⟩
  obtain ⟨dp,left⟩ := ProductTree.spec hl (by simpa using no : p ∈ r.deleted.inputs)
  obtain ⟨dq,right⟩ := ProductTree.spec hr (by simpa using List.all_eq_true.mp ho q hq : q ∈ r.others.inputs)
  obtain ⟨u,hu⟩ := left
  obtain ⟨v,hv⟩ := right
  have eq := identity_sound bez (X : Polynomial (ZMod m))
  change modPoly m r.a * modPoly m r.deleted.output + modPoly m r.b * modPoly m r.others.output = _ at eq
  rw [hu,hv] at eq
  apply False.elim (no_common dp dq ?_ zp zq)
  refine ⟨modPoly m r.a*u,modPoly m r.b*v,?_⟩
  simp only [zero_modulus,zero_mul,add_zero,value_cons,value_nil,Int.cast_one,mul_zero] at eq
  linear_combination eq

end WindowMod
end E827.FiveAnchor
