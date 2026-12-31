module

public import E827FiveAnchorLean.SupportProjectionCover
public import E827FiveAnchorLean.CurveWeights

/-! Exact projection away from a fixed rational slope. The two window
constraints are incompatible if their complete projected root covers are disjoint. -/

@[expose] public section

namespace E827.FiveAnchor

open Certificate Certificate.Dense

def shiftedUni (n : ℕ) : Coeffs → Uni
  | [] => []
  | a::p => (n,a)::shiftedUni (n+1) p

theorem value_shiftedUni (n : ℕ) (p : Coeffs) (x : ℝ) :
    (shiftedUni n p).value x = x^n * value x p := by
  induction p generalizing n with
  | nil => simp [shiftedUni,Uni.value]
  | cons a p ih =>
    change (a : ℝ)*x^n + (shiftedUni (n+1) p).value x = x^n*((a : ℝ)+x*value x p)
    rw [ih,pow_succ]
    ring

structure RationalProjectionRow where
  factor : Sparse
  coefficients : Coeffs
  anchorMultiplier : Sparse
  factorMultiplier : Sparse
  nonzeroSample : ℤ
  unit : ℤ
  rootFactors : List Coeffs

def RationalProjectionRow.projection (r : RationalProjectionRow) : Projection :=
  ⟨shiftedUni 0 r.coefficients,r.anchorMultiplier,r.factorMultiplier,r.nonzeroSample⟩

def RationalProjectionRow.check (anchor : Sparse) (r : RationalProjectionRow) : Bool :=
  r.projection.compactValid anchor r.factor true &&
  decide (r.unit ≠ 0) &&
  (plus r.coefficients (scale (-r.unit) (productCoeffs r.rootFactors))).all (· == 0)

theorem RationalProjectionRow.factor_zero {anchor : Sparse} {r : RationalProjectionRow}
    (h : r.check anchor = true) {s t : ℝ}
    (hs : eval (coordinateAssignment s t) anchor = 0)
    (ht : eval (coordinateAssignment s t) r.factor = 0) :
    ∃ p ∈ r.rootFactors, value t p = 0 := by
  have h' : r.projection.compactValid anchor r.factor true = true ∧
    r.unit ≠ 0 ∧
    (plus r.coefficients (scale (-r.unit) (productCoeffs r.rootFactors))).all (· == 0) = true := by
    simpa [RationalProjectionRow.check,and_assoc] using h
  have ze := (r.projection.compactSound h'.1 s t hs ht).1
  have he : value t r.coefficients = 0 := by
    simpa [RationalProjectionRow.projection,Polynomial.IsRoot,Uni.eval_poly,value_shiftedUni] using ze
  have eq := value_zero_of_allZero _ h'.2.2 t
  simp only [value_plus,he,value_scale,Int.cast_neg,neg_mul,zero_add,neg_eq_zero,value_productCoeffs] at eq
  have hu : (r.unit : ℝ) ≠ 0 := by exact_mod_cast h'.2.1
  exact List.mem_map.mp (List.prod_eq_zero_iff.mp ((mul_eq_zero.mp eq).resolve_left hu))

abbrev Bands := List (ℤ × ℤ × ℤ)

def AllBands (covers : List (Coeffs × Cover)) : Bands :=
  covers.flatMap fun (_,c) =>
    (intervals c.start c.segments).map fun (a,b) => (c.denominator,a,b)

def inBand (b : ℤ × ℤ × ℤ) (x : ℝ) : Prop :=
  x ∈ Set.Icc ((b.2.1 : ℝ)/(b.1 : ℝ)) ((b.2.2 : ℝ)/(b.1 : ℝ))

def Bands.separated (aa bb : Bands) : Bool :=
  aa.all fun a => bb.all fun b => decide (0 < a.1 ∧ 0 < b.1 ∧
    (a.2.2*b.1 < b.2.1*a.1 ∨ b.2.2*a.1 < a.2.1*b.1))

theorem Bands.no_shared_point {aa bb : Bands} {a b : ℤ × ℤ × ℤ}
    (h : aa.separated bb = true) (ha : a ∈ aa) (hb : b ∈ bb) {x : ℝ}
    (ha' : inBand a x) (hb' : inBand b x) : False := by
  obtain ⟨da,db,disj⟩ := of_decide_eq_true (List.all_eq_true.mp (List.all_eq_true.mp h a ha) b hb)
  have da' : 0 < (a.1 : ℝ) := by exact_mod_cast da
  have db' : 0 < (b.1 : ℝ) := by exact_mod_cast db
  rcases disj with sep | sep
  · have less : (a.2.2 : ℝ)/(a.1 : ℝ) < (b.2.1 : ℝ)/(b.1 : ℝ) :=
      (div_lt_div_iff₀ da' db').2 (by exact_mod_cast sep)
    exact less.not_ge (hb'.1.trans ha'.2)
  · have less : (b.2.2 : ℝ)/(b.1 : ℝ) < (a.2.1 : ℝ)/(a.1 : ℝ) :=
      (div_lt_div_iff₀ db' da').2 (by exact_mod_cast sep)
    exact less.not_ge (ha'.1.trans hb'.2)

structure RationalWindow where
  rows : List RationalProjectionRow
  covers : List (Coeffs × Cover)

def RationalWindow.check (a : Sparse) (gs : List Sparse) (w : RationalWindow) : Bool :=
  decide (w.rows.map RationalProjectionRow.factor = gs) &&
  w.rows.all (RationalProjectionRow.check a) &&
  w.covers.all (fun r => r.2.check r.1) &&
  w.rows.all (fun r => r.rootFactors.all (fun p => w.covers.any (fun row => row.1 == p)))

theorem RationalWindow.projected_band {w : RationalWindow} {a : Sparse} {gs : List Sparse}
    (h : w.check a gs = true) {s t : ℝ} (ha : eval (coordinateAssignment s t) a = 0)
    {g : Sparse} (hg : g ∈ gs) (hit : eval (coordinateAssignment s t) g = 0) :
    ∃ b ∈ AllBands w.covers, inBand b t := by
  have tests : w.rows.map RationalProjectionRow.factor = gs ∧
      w.rows.all (RationalProjectionRow.check a) = true ∧ w.covers.all (fun r => r.2.check r.1) = true ∧
      w.rows.all (fun r => r.rootFactors.all (fun p => w.covers.any (fun row => row.1 == p))) = true := by
    simpa [RationalWindow.check,and_assoc] using h
  obtain ⟨r,hr,rfl⟩ := List.mem_map.mp (tests.1.symm ▸ hg)
  obtain ⟨p,hp,hz⟩ := r.factor_zero (List.all_eq_true.mp tests.2.1 r hr) ha hit
  obtain ⟨⟨q,c⟩,hc,he⟩ := List.any_eq_true.mp (List.all_eq_true.mp
    (List.all_eq_true.mp tests.2.2.2 r hr) p hp)
  have eq : q = p := beq_iff_eq.mp he
  subst q
  obtain ⟨b,hb,ht⟩ := Cover.covers (List.all_eq_true.mp tests.2.2.1 (p,c) hc) hz
  exact ⟨(c.denominator,b.1,b.2),List.mem_flatMap.mpr ⟨(p,c),hc,List.mem_map.mpr ⟨b,hb,rfl⟩⟩,ht⟩

end E827.FiveAnchor
