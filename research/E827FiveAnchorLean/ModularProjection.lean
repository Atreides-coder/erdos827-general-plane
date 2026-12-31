module

public import E827FiveAnchorLean.Elimination

/-! Modular rejection with a checked inverse of the Sylvester matrix.
The matrix uses the original degree bounds, so reduction of coefficients
cannot silently change the resultant whose nonvanishing is certified. -/

@[expose] public section

namespace E827.FiveAnchor.Certificate

open Polynomial

theorem resultant_ne_zero_of_sylvester_rightInverse {R S : Type*}
    [CommRing R] [CommRing S] [Nontrivial S] {f g : Polynomial R} {m n : ℕ}
    (φ : R →+* S) {inv : Matrix (Fin (m+n)) (Fin (m+n)) S}
    (h : (f.map φ).sylvester (g.map φ) m n * inv = 1) : f.resultant g m n ≠ 0 := by
  intro hz
  have hm : (f.map φ).resultant (g.map φ) m n = 0 := by simp [hz]
  have hdet := congrArg Matrix.det h
  rw [Matrix.det_mul,← Polynomial.resultant,hm,zero_mul,Matrix.det_one] at hdet
  exact zero_ne_one hdet

theorem no_real_common_root_of_sylvester_rightInverse {S : Type*} [CommRing S] [Nontrivial S]
    {f g : Polynomial ℤ} {m n : ℕ} (φ : ℤ →+* S)
    {inv : Matrix (Fin (m+n)) (Fin (m+n)) S}
    (h : (f.map φ).sylvester (g.map φ) m n * inv = 1)
    (hf : f.natDegree ≤ m) (hg : g.natDegree ≤ n) (hd : m ≠ 0 ∨ n ≠ 0)
    {x : ℝ} (hfx : f.eval₂ (Int.castRingHom ℝ) x = 0) (hgx : g.eval₂ (Int.castRingHom ℝ) x = 0) :
    False := by
  have hne := resultant_ne_zero_of_sylvester_rightInverse φ h
  have hz : (Int.castRingHom ℝ) (f.resultant g m n) = 0 :=
    resultant_zero_at_common_root (Int.castRingHom ℝ) f g m n hf hg hd x hfx hgx
  exact hne (Int.cast_eq_zero.mp hz)

noncomputable def Uni.intPoly (u : Uni) : Polynomial ℤ :=
  (u.map fun (n,a) => Polynomial.monomial n a).sum

def Uni.coefficient (u : Uni) (k : ℕ) : ℤ :=
  (u.map fun (n,a) => if n = k then a else 0).sum

theorem Uni.intPoly_coeff (u : Uni) (k : ℕ) : u.intPoly.coeff k = u.coefficient k := by
  induction u with
  | nil => simp [Uni.intPoly,Uni.coefficient]
  | cons a u ih =>
    rcases a with ⟨n,z⟩
    change (monomial n z + Uni.intPoly u).coeff k = (if n = k then z else 0) + Uni.coefficient u k
    rw [coeff_add,coeff_monomial,ih]

theorem Uni.eval₂_intPoly (u : Uni) (x : ℝ) :
    u.intPoly.eval₂ (Int.castRingHom ℝ) x = u.value x := by
  induction u with
  | nil => simp [Uni.intPoly,Uni.value]
  | cons a u ih =>
    rcases a with ⟨n,z⟩
    change (monomial n z + Uni.intPoly u).eval₂ (Int.castRingHom ℝ) x =
      (z : ℝ)*x^n + Uni.value u x
    simp [eval₂_add,eval₂_monomial,ih]

theorem Uni.intPoly_degree_le (u : Uni) (m : ℕ)
    (h : u.all (fun a => decide (a.1 ≤ m)) = true) : u.intPoly.natDegree ≤ m := by
  induction u with
  | nil => simp [Uni.intPoly]
  | cons a u ih =>
    rcases a with ⟨n,z⟩
    have hh : n ≤ m ∧ u.all (fun a => decide (a.1 ≤ m)) = true := by simpa using h
    change (monomial n z + Uni.intPoly u).natDegree ≤ m
    exact (natDegree_add_le _ _).trans (max_le ((natDegree_monomial_le z).trans hh.1) (ih hh.2))

def modularSylvester (modulus : ℕ) (f g : Uni) (m n : ℕ) :
    Matrix (Fin (m+n)) (Fin (m+n)) (ZMod modulus) :=
  .of fun i j => j.addCases
    (fun j₁ => if (j₁ : ℕ) ≤ i ∧ (i : ℕ) ≤ j₁+n then (g.coefficient (i-j₁) : ZMod modulus) else 0)
    (fun j₁ => if (j₁ : ℕ) ≤ i ∧ (i : ℕ) ≤ j₁+m then (f.coefficient (i-j₁) : ZMod modulus) else 0)

theorem modularSylvester_eq (modulus : ℕ) (f g : Uni) (m n : ℕ) :
    modularSylvester modulus f g m n =
      (f.intPoly.map (Int.castRingHom (ZMod modulus))).sylvester
        (g.intPoly.map (Int.castRingHom (ZMod modulus))) m n := by
  ext i j
  induction j using Fin.addCases <;>
    simp [modularSylvester,Polynomial.sylvester,Uni.intPoly_coeff,Set.mem_Icc]

def inverseFromRows (modulus size : ℕ) (rows : List (List ℤ)) :
    Matrix (Fin size) (Fin size) (ZMod modulus) :=
  .of fun i j => ((rows[i.val]?.getD [])[j.val]?.getD 0 : ℤ)

def modularRejectCheck (modulus m n : ℕ) (f g : Uni) (rows : List (List ℤ)) : Bool :=
  f.all (fun a => decide (a.1 ≤ m)) &&
  g.all (fun a => decide (a.1 ≤ n)) &&
  decide (m ≠ 0 ∨ n ≠ 0) &&
  (List.finRange (m+n)).all (fun i => (List.finRange (m+n)).all (fun j =>
    decide ((modularSylvester modulus f g m n * inverseFromRows modulus (m+n) rows) i j =
    (1 : Matrix (Fin (m+n)) (Fin (m+n)) (ZMod modulus)) i j)
  ))

theorem modularRejectCheck_sound (modulus m n : ℕ) [Nontrivial (ZMod modulus)]
    {f g : Uni} {rows : List (List ℤ)}
    (h : modularRejectCheck modulus m n f g rows = true)
    {x : ℝ} (hf : f.value x = 0) (hg : g.value x = 0) : False := by
  have hh : f.all (fun a => decide (a.1 ≤ m)) = true ∧
      g.all (fun a => decide (a.1 ≤ n)) = true ∧ (m ≠ 0 ∨ n ≠ 0) ∧
      ∀ i j, (modularSylvester modulus f g m n * inverseFromRows modulus (m+n) rows) i j =
        (1 : Matrix (Fin (m+n)) (Fin (m+n)) (ZMod modulus)) i j := by
    simpa [modularRejectCheck,List.all_eq_true,and_assoc] using h
  have mat := Matrix.ext hh.2.2.2
  rw [modularSylvester_eq] at mat
  exact no_real_common_root_of_sylvester_rightInverse (Int.castRingHom (ZMod modulus)) mat
    (Uni.intPoly_degree_le f m hh.1) (Uni.intPoly_degree_le g n hh.2.1) hh.2.2.1
    (by rwa [Uni.eval₂_intPoly]) (by rwa [Uni.eval₂_intPoly])

theorem modularRejectCheck_example :
    modularRejectCheck 5 1 1 [(0,-1),(1,1)] [(0,-2),(1,1)] [[4,4],[1,2]] = true := by
  decide

end E827.FiveAnchor.Certificate
