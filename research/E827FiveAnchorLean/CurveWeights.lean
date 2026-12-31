module

public import E827FiveAnchorLean.CurveWeightData
public import E827FiveAnchorLean.Scale
public import Proof.Erdos827ScoreBridge

/-! A sixth point on the original hyperbola must have squared parameter in
the checked positive-root cover of the 45 score differences. -/

@[expose] public section

open scoped EuclideanGeometry

namespace E827.FiveAnchor

open Certificate.Dense

def multiply : Coeffs → Coeffs → Coeffs
  | [], _ => []
  | a::p, q => plus (scale a q) (0 :: multiply p q)

@[simp] theorem value_multiply (x : ℝ) (p q : Coeffs) :
    value x (multiply p q) = value x p * value x q := by
  induction p with
  | nil => simp [multiply]
  | cons a p ih => simp [multiply,ih,add_mul,mul_assoc]

def productCoeffs (ps : List Coeffs) : Coeffs := ps.foldr multiply [1]

@[simp] theorem value_productCoeffs (x : ℝ) (ps : List Coeffs) :
    value x (productCoeffs ps) = (ps.map (value x)).prod := by
  induction ps with
  | nil => simp [productCoeffs]
  | cons p ps ih =>
    change value x (multiply p (productCoeffs ps)) = value x p * (ps.map (value x)).prod
    rw [value_multiply,ih]

theorem value_zero_of_allZero (p : Coeffs) (h : p.all (· == 0) = true) (x : ℝ) :
    value x p = 0 := by
  induction p with
  | nil => rfl
  | cons a p ih =>
    have e : a = 0 ∧ p.all (· == 0) = true := by simpa using h
    simp [e.1,ih e.2]

def WeightComparison.check (r : WeightComparison) : Bool :=
  (plus (plus (curveScoreMass r.first) (Certificate.Dense.scale (-1) (curveScoreMass r.second)))
    (Certificate.Dense.scale (-r.scale) (productCoeffs r.factors))).all (· == 0)

theorem weightComparisons_checked : weightComparisons.all WeightComparison.check = true := by decide

theorem weightComparisons_keys :
    weightComparisons.map (fun r => (r.first,r.second)) =
      ((List.finRange 10).flatMap fun i => (List.finRange 10).map (i,·)).filter
        (fun r => decide (r.1 < r.2)) := by decide

theorem weightComparisons_lookup {i j : Fin 10} (h : i < j) :
    ∃ r ∈ weightComparisons, r.first = i ∧ r.second = j := by
  have key : (i,j) ∈ weightComparisons.map (fun r => (r.first,r.second)) := by
    rw [weightComparisons_keys]
    simp [h]
  obtain ⟨r,hr,he⟩ := List.mem_map.mp key
  exact ⟨r,hr,congrArg Prod.fst he,congrArg Prod.snd he⟩

theorem curveWeightCovers_checked : curveWeightCovers.all (fun r => r.2.check r.1) = true := by
  decide

theorem factors_in_curveWeightCovers (r : WeightComparison) (h : r ∈ weightComparisons)
    (p : Coeffs) (hp : p ∈ r.factors) :
    ∃ c, (p,c) ∈ curveWeightCovers := by
  have coverage : weightComparisons.all (fun row => row.factors.all
      (fun f => curveWeightCovers.any (fun rc => rc.1 == f))) = true := by decide
  have check := List.all_eq_true.mp (List.all_eq_true.mp coverage r h) p hp
  obtain ⟨⟨f,c⟩,hf,e⟩ := List.any_eq_true.mp check
  simp only [beq_iff_eq] at e
  subst f
  exact ⟨c,hf⟩

def positiveWeightBands : List (Coeffs × Cover × (ℤ × ℤ)) :=
  curveWeightCovers.flatMap fun (p,c) =>
    if p = [0,1] then [] else
      ((intervals c.start c.segments).filter fun b => decide (0 < b.2)).map (fun b => (p,c,b))

theorem positiveWeightBands_count : positiveWeightBands.length = 24 := by decide

theorem positiveWeight_mem_bands {i j : Fin 10} {w : ℝ} (hw : 0 < w) (hij : i < j)
    (he : value w (curveScoreMass i) = value w (curveScoreMass j)) :
    ∃ r ∈ positiveWeightBands, value w r.1 = 0 ∧
      w ∈ Set.Icc ((r.2.2.1 : ℝ)/(r.2.1.denominator : ℝ))
        ((r.2.2.2 : ℝ)/(r.2.1.denominator : ℝ)) := by
  obtain ⟨c,hc,rfl,rfl⟩ := weightComparisons_lookup hij
  have eq := value_zero_of_allZero _ (List.all_eq_true.mp weightComparisons_checked c hc) w
  simp only [value_plus,value_scale,value_productCoeffs,Int.cast_neg,Int.cast_one,neg_mul,one_mul,he,
    add_neg_cancel,zero_add,neg_eq_zero] at eq
  have hn : (c.scale : ℝ) ≠ 0 := by
    have checks : weightComparisons.all (fun r => decide (r.scale ≠ 0)) = true := by decide
    exact_mod_cast of_decide_eq_true (List.all_eq_true.mp checks c hc)
  obtain ⟨p,hp,hz⟩ := List.mem_map.mp
    (List.prod_eq_zero_iff.mp ((mul_eq_zero.mp eq).resolve_left hn))
  obtain ⟨cover,hcover⟩ := factors_in_curveWeightCovers c hc p hp
  have check := List.all_eq_true.mp curveWeightCovers_checked (p,cover) hcover
  obtain ⟨b,hb,hbw⟩ := Cover.covers check hz
  have hd : 0 < cover.denominator := by
    have e : 0 < cover.denominator ∧ lowerTail p cover.start cover.denominator = true ∧
        chainCheck p cover.denominator cover.start cover.segments = true := by
      simpa [Cover.check,and_assoc] using check
    exact e.1
  have hb' : 0 < b.2 := by
    have dp : 0 < (cover.denominator : ℝ) := by exact_mod_cast hd
    exact_mod_cast (div_pos_iff_of_pos_right dp).mp (hw.trans_le hbw.2)
  refine ⟨(p,cover,b),List.mem_flatMap.mpr ⟨(p,cover),hcover,?_⟩,hz,hbw⟩
  have hnonzero : p ≠ [0,1] := by
    rintro rfl
    simp [hw.ne'] at hz
  simp only [ite_eq_right hnonzero]
  exact List.mem_map.mpr ⟨b,by simp [hb,hb'],rfl⟩

noncomputable def curveWindowParam (t : ℝ) (i : Fin 5) : ℝ :=
  if i = 4 then t else anchorParameter i

theorem anchorParameter_injective : Function.Injective anchorParameter := by
  intro i j he
  fin_cases i <;> fin_cases j <;> first | rfl | norm_num [anchorParameter] at he

theorem curveWindowParam_injective {t : ℝ} (hn : ∀ i : Fin 5, i ≠ 4 → t ≠ anchorParameter i) :
    Function.Injective (curveWindowParam t) := by
  intro i j h
  by_cases hi : i = 4 <;> by_cases hj : j = 4
  · exact hi.trans hj.symm
  · exact (hn j hj (by simpa [curveWindowParam,hi,hj] using h)).elim
  · exact (hn i hi (by simpa [curveWindowParam,hi,hj] using h.symm)).elim
  · exact anchorParameter_injective (by simpa [curveWindowParam,hi,hj] using h)

theorem curveWindowParam_ne_zero (t : ℝ) (ht : t ≠ 0) (i : Fin 5) :
    curveWindowParam t i ≠ 0 := by
  fin_cases i <;> norm_num [curveWindowParam,anchorParameter,ht]

theorem curveScoreMass_eval {t : ℝ} (ht : t ≠ 0) (i : Fin 10) :
    value (t^2) (curveScoreMass i) = (weightScale : ℝ)*t^2 *
      E827.score (curveWindowParam t (triple i).1 ^ 2)
        (curveWindowParam t (triple i).2.1 ^ 2) (curveWindowParam t (triple i).2.2 ^ 2) := by
  fin_cases i <;> norm_num [curveScoreMass,weightScale,triple,curveWindowParam,anchorParameter,E827.score] <;>
    field_simp <;> ring

theorem point_has_positive_weight_band {S : Finset ℝ²} (ha : prescribed ⊆ S) (bad : Bad S)
    {t : ℝ} (ht : t ≠ 0) (hmem : E827.point t ∈ S)
    (hout : E827.point t ∉ prescribed) :
    ∃ r ∈ positiveWeightBands, value (t^2) r.1 = 0 ∧
      t^2 ∈ Set.Icc ((r.2.2.1 : ℝ)/(r.2.1.denominator : ℝ))
        ((r.2.2.2 : ℝ)/(r.2.1.denominator : ℝ)) := by
  classical
  let u := curveWindowParam t
  have ui : Function.Injective u := curveWindowParam_injective (fun i _ e =>
    hout (e.symm ▸ prescribed_parameter i))
  have E : ¬ (E827.fiveScores (fun i => (u i)^2)).Nodup := by
    intro nd
    let T := Finset.univ.image (fun i => E827.point (u i))
    have hT : T ⊆ S := by
      intro p hp
      obtain ⟨i,_,rfl⟩ := Finset.mem_image.mp hp
      unfold u curveWindowParam
      split
      · exact hmem
      · exact ha (prescribed_parameter i)
    have hc : T.card = 5 := by
      change (Finset.univ.image (E827.point ∘ u)).card = 5
      rw [Finset.card_image_of_injective _ (E827.point_injective.comp ui)]
      simp
    exact bad T hT hc (E827.hasDistinctCircumradii_of_fiveScores u (curveWindowParam_ne_zero t ht) ui nd)
  by_contra! hn
  apply E
  apply List.nodup_iff_eq_of_getElem_eq.mpr
  intro a b ha' hb' eq
  let scores := E827.fiveScores (fun i => (u i)^2)
  have len : scores.length = 10 := by rfl
  change a < scores.length at ha'
  change b < scores.length at hb'
  have evalScore (k : ℕ) (h : k < scores.length) :
      value (t^2) (curveScoreMass ⟨k,len ▸ h⟩) = (weightScale : ℝ)*t^2 * scores[k] := by
    rw [curveScoreMass_eval ht]
    congr 1
    have tuple_eq (l : Fin 10) : E827.fiveScoreTriples[l.val]'(l.isLt)
        = triple l := by revert l; decide
    simp only [scores,E827.fiveScores,List.getElem_map,u]
    rw [← tuple_eq ⟨k,len ▸ h⟩]
    rfl
  have eql := (evalScore a ha').trans ((congrArg ((weightScale : ℝ)*t^2*·) eq).trans (evalScore b hb').symm)
  rcases lt_trichotomy a b with lt | rfl | gt
  · obtain ⟨r,hr,hz,hm⟩ := positiveWeight_mem_bands (sq_pos_of_ne_zero ht)
      (i := ⟨a,len ▸ ha'⟩) (j := ⟨b,len ▸ hb'⟩) lt eql
    exact (hn r hr hz hm).elim
  · rfl
  · obtain ⟨r,hr,hz,hm⟩ := positiveWeight_mem_bands (sq_pos_of_ne_zero ht)
      (i := ⟨b,len ▸ hb'⟩) (j := ⟨a,len ▸ ha'⟩) gt eql.symm
    exact (hn r hr hz hm).elim

abbrev WeightBand := Coeffs × Cover × (ℤ × ℤ)

def InWeightBand (r : WeightBand) (w : ℝ) : Prop :=
  w ∈ Set.Icc ((r.2.2.1 : ℝ)/(r.2.1.denominator : ℝ))
    ((r.2.2.2 : ℝ)/(r.2.1.denominator : ℝ)) ∧ value w r.1 = 0

theorem weightBand_unique {r : WeightBand} (h : r ∈ positiveWeightBands) :
    ∃! w, InWeightBand r w := by
  obtain ⟨⟨p,c⟩,hc,hm⟩ := List.mem_flatMap.mp h
  by_cases hp : p = [0,1]
  · simp [hp] at hm
  · simp only [ite_eq_right hp] at hm
    obtain ⟨b,hb,rfl⟩ := List.mem_map.mp hm
    exact Cover.isolates (List.all_eq_true.mp curveWeightCovers_checked (p,c) hc) b
      (List.mem_filter.mp hb).1

noncomputable def weightOfBand (r : {r : WeightBand // r ∈ positiveWeightBands}) : ℝ :=
  Classical.choose (weightBand_unique r.property).exists

theorem weightOfBand_eq {r : WeightBand} (hr : r ∈ positiveWeightBands) {w : ℝ}
    (h : InWeightBand r w) : w = weightOfBand ⟨r,hr⟩ := by
  exact (weightBand_unique hr).unique h (Classical.choose_spec (weightBand_unique hr).exists)

theorem eta_point_of_hyperbola {p : ℝ²} (h : p 0*p 1 = 1) :
    E827.point (p 0) = p := by
  have hne : p 0 ≠ 0 := fun e => by simp [e] at h
  apply PiLp.ext
  intro i
  fin_cases i
  · rfl
  · change (p 0)⁻¹ = p 1
    rw [← one_div,div_eq_iff hne]
    exact h.symm.trans (mul_comm _ _)

/-- A single list of at most 48 points covers all additional points on the
original hyperbola of every bad set containing the prescribed anchors. -/
theorem bad_sets_curve_candidates :
    ∃ candidates : Finset ℝ², candidates.card ≤ 48 ∧
      ∀ S : Finset ℝ², prescribed ⊆ S → Bad S → ∀ p ∈ S,
        p ∉ prescribed → p 0*p 1 = 1 → p ∈ candidates := by
  classical
  let weights := positiveWeightBands.attach.map weightOfBand
  let candidates := weights.flatMap fun w => [E827.point (Real.sqrt w),E827.point (-Real.sqrt w)]
  have hw : weights.length = 24 := by simp [weights,positiveWeightBands_count]
  have hcard : candidates.length = 48 := by simp [candidates,hw,List.length_flatMap]
  refine ⟨candidates.toFinset,(List.toFinset_card_le _).trans hcard.le,?_⟩
  intro S ha hb p hp hn hxy
  have e := eta_point_of_hyperbola hxy
  have hne : p 0 ≠ 0 := fun zero => by simp [zero] at hxy
  obtain ⟨r,hr,hz,hm⟩ := point_has_positive_weight_band ha hb hne (e.symm ▸ hp) (e.symm ▸ hn)
  have h := weightOfBand_eq hr ⟨hm,hz⟩
  have hs : Real.sqrt (weightOfBand ⟨r,hr⟩) = |p 0| := by rw [← h,Real.sqrt_sq_eq_abs]
  apply List.mem_toFinset.mpr
  apply List.mem_flatMap.mpr
  refine ⟨weightOfBand ⟨r,hr⟩,List.mem_map.mpr ⟨⟨r,hr⟩,by simp,rfl⟩,?_⟩
  rw [hs]
  by_cases hp' : 0 ≤ p 0
  · rw [abs_of_nonneg hp',e]
    exact List.mem_cons_self
  · simp [abs_of_neg (lt_of_not_ge hp'),e]

end E827.FiveAnchor
