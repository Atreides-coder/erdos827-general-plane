import Mathlib

/-! A five-point obstruction among the ten parameters ±2, ±3, ±4, ±5, ±e
of the hyperbola (t,1/t). A triple is identified by its unordered set of indices. -/
namespace Erdos827TenPointCertificate

def polynomial (e : ℝ) : ℝ := 106560 * e ^ 4 - 4700137 * e ^ 2 + 2960

noncomputable def fourRadiusSq (a b c : ℝ) : ℝ :=
  (1 + a^2*b^2) * (1 + b^2*c^2) * (1 + c^2*a^2) / (a*b*c)^2

theorem exists_parameter : ∃ e : ℝ, 6 < e ∧ e < 7 ∧ polynomial e = 0 := by
  have h : Continuous polynomial := by unfold polynomial; fun_prop
  obtain ⟨e, he, heq⟩ := intermediate_value_Ioo (show (6 : ℝ) ≤ 7 by norm_num)
    h.continuousOn (show (0 : ℝ) ∈ Set.Ioo (polynomial 6) (polynomial 7) by
      norm_num [polynomial])
  exact ⟨e, he.1, he.2, heq⟩

theorem special_radius {e : ℝ} (he : 6 < e) (h : polynomial e = 0) :
    fourRadiusSq 2 3 e = fourRadiusSq 2 4 5 := by
  have he0 : e ≠ 0 := by linarith
  unfold polynomial at h
  unfold fourRadiusSq
  field_simp
  nlinarith only [h]

abbrev Label := Fin 5 × Bool

def magnitude (e : ℝ) : Fin 5 → ℝ := ![2,3,4,5,e]

def param (e : ℝ) (x : Label) : ℝ :=
  if x.2 then magnitude e x.1 else -magnitude e x.1

theorem magnitude_pos {e : ℝ} (he : 6 < e) (i : Fin 5) : 0 < magnitude e i := by
  fin_cases i <;> norm_num [magnitude]
  linarith

theorem magnitude_injective {e : ℝ} (he : 6 < e) : Function.Injective (magnitude e) := by
  intro i j h
  fin_cases i <;> fin_cases j <;> norm_num [magnitude] at * <;> linarith

theorem param_injective {e : ℝ} (he : 6 < e) : Function.Injective (param e) := by
  rintro ⟨i, x⟩ ⟨j, y⟩ h
  have hi := magnitude_pos he i
  have hj := magnitude_pos he j
  cases x <;> cases y <;> simp [param] at h ⊢ <;>
    first | exact magnitude_injective he h | linarith

theorem radius_magnitudes (e : ℝ) (x y z : Label) :
    fourRadiusSq (param e x) (param e y) (param e z) =
      fourRadiusSq (magnitude e x.1) (magnitude e y.1) (magnitude e z.1) := by
  rcases x with ⟨i,xi⟩
  rcases y with ⟨j,yj⟩
  rcases z with ⟨k,zk⟩
  cases xi <;> cases yj <;> cases zk <;>
    simp [fourRadiusSq, param, mul_pow]

/-- The two unordered triples each have three positions, and their position sets differ. -/
def Collision (e : ℝ) (v : Fin 5 → Label) : Prop :=
  ∃ i j k p q r : Fin 5,
    ({i,j,k} : Finset _).card = 3 ∧ ({p,q,r} : Finset _).card = 3 ∧
    ({i,j,k} : Finset _) ≠ {p,q,r} ∧
    fourRadiusSq (param e (v i)) (param e (v j)) (param e (v k)) =
      fourRadiusSq (param e (v p)) (param e (v q)) (param e (v r))

theorem every_five_collide {e : ℝ} (he : 6 < e) (h : polynomial e = 0) (v : Fin 5 → Label) :
    Collision e v := by
  classical
  let m : Fin 5 → Fin 5 := fun i => (v i).1
  by_cases hm : Function.Injective m
  · let b := Equiv.ofBijective m ⟨hm, Finite.surjective_of_injective hm⟩
    let w : Fin 5 → Fin 5 := b.symm
    have hw (i : Fin 5) : (v (w i)).1 = i := b.apply_symm_apply i
    have wi := b.symm.injective
    change Function.Injective w at wi
    refine ⟨w 0, w 1, w 4, w 0, w 2, w 3, ?_, ?_, ?_, ?_⟩
    · simp [wi.eq_iff]
    · simp [wi.eq_iff]
    · intro hset
      have hmem : w 1 ∈ ({w 0, w 2, w 3} : Finset _) := by
        rw [← hset]; simp
      simp [wi.eq_iff] at hmem
    · rw [radius_magnitudes, radius_magnitudes, hw, hw, hw, hw, hw]
      exact special_radius he h
  · simp only [Function.Injective] at hm
    push Not at hm
    obtain ⟨i,j,hij,hn⟩ := hm
    have free : ∀ i j : Fin 5, i ≠ j → ∃ k l : Fin 5,
        k ≠ l ∧ k ≠ i ∧ k ≠ j ∧ l ≠ i ∧ l ≠ j := by decide
    obtain ⟨k,l,hkl,hki,hkj,hli,hlj⟩ := free i j hn
    refine ⟨i,k,l,j,k,l,?_,?_,?_,?_⟩
    · simp [hki.symm, hli.symm, hkl]
    · simp [hkj.symm, hlj.symm, hkl]
    · intro hset
      have hmem : i ∈ ({j,k,l} : Finset _) := by rw [← hset]; simp
      simp [hn, hki.symm, hli.symm] at hmem
    · rw [radius_magnitudes, radius_magnitudes]
      change (v i).1 = (v j).1 at hij
      rw [hij]

/-- Every five-element subset of the ten *actual real parameters* contains two
different unordered triangles whose fourfold squared circumradii coincide. -/
theorem ten_parameters_certificate :
    ∃ (e : ℝ) (X : Finset ℝ), 6 < e ∧ e < 7 ∧ polynomial e = 0 ∧
      X = Finset.univ.image (param e) ∧ X.card = 10 ∧
      ∀ Y ⊆ X, Y.card = 5 → ∃ a b c u v w : ℝ,
        ({a,b,c} : Finset ℝ) ⊆ Y ∧ ({u,v,w} : Finset ℝ) ⊆ Y ∧
        ({a,b,c} : Finset ℝ).card = 3 ∧ ({u,v,w} : Finset ℝ).card = 3 ∧
        ({a,b,c} : Finset ℝ) ≠ {u,v,w} ∧ fourRadiusSq a b c = fourRadiusSq u v w := by
  classical
  obtain ⟨e, he, he', root⟩ := exists_parameter
  refine ⟨e, Finset.univ.image (param e), he, he', root, rfl, ?_, ?_⟩
  · rw [Finset.card_image_of_injective _ (param_injective he)]
    decide
  intro Y hY hcard
  let b := Fintype.equivFinOfCardEq (α := Y) (n := 5) (by simpa using hcard)
  let g : Fin 5 ↪ ℝ := ⟨fun i => (b.symm i).val, Subtype.val_injective.comp b.symm.injective⟩
  have hg (i : Fin 5) : g i ∈ Y := (b.symm i).property
  have hp (i : Fin 5) : ∃ x : Label, param e x = g i := by
    obtain ⟨x, -, hx⟩ := Finset.mem_image.mp (hY (hg i))
    exact ⟨x, hx⟩
  choose f hf using hp
  obtain ⟨i,j,k,l,m,n, h1,h2,hne,heq⟩ := every_five_collide he root f
  have mapped (i j k : Fin 5) : ({i,j,k} : Finset _).map g = {g i,g j,g k} := by simp
  refine ⟨g i,g j,g k,g l,g m,g n, ?_, ?_, ?_, ?_, ?_, ?_⟩
  · simp [Finset.insert_subset_iff, hg]
  · simp [Finset.insert_subset_iff, hg]
  · rwa [← mapped, Finset.card_map]
  · rwa [← mapped, Finset.card_map]
  · exact fun heq => hne (Finset.map_injective g (by simpa [mapped] using heq))
  · simpa only [hf] using heq

end Erdos827TenPointCertificate
