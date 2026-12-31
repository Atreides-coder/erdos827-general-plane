module

public import E827FiveAnchorLean.AnchorWindowUse

/-! Transport between the original anchors and the integer-coordinate
normalization used by the polynomial claims. -/

@[expose] public section

open EuclideanGeometry
open scoped EuclideanGeometry

namespace E827.FiveAnchor

noncomputable def scaleEmbedding (k : ℝ) (hk : 0 < k) : ℝ² ↪ ℝ² :=
  ⟨(k • ·), smul_right_injective _ hk.ne'⟩

theorem area_scale (k : ℝ) (a b c : ℝ²) :
    area (k • a) (k • b) (k • c) = k^2 * area a b c := by
  simp [area]
  ring

theorem generalPosition_scale {S : Set ℝ²} {k : ℝ} (hk : 0 < k)
    (gp : InGeneralPosition S) : InGeneralPosition ((k • ·) '' S) := by
  constructor
  · rintro _ ⟨a,ha,rfl⟩ _ ⟨b,hb,rfl⟩ _ ⟨c,hc,rfl⟩ hab hbc hac co
    have h := area_eq_zero_of_collinear co
    rw [area_scale] at h
    have ab : a ≠ b := fun e => hab (congrArg (k • ·) e)
    have bc : b ≠ c := fun e => hbc (congrArg (k • ·) e)
    have ac : a ≠ c := fun e => hac (congrArg (k • ·) e)
    exact area_ne_zero_of_generalPosition gp ha hb hc ab ac bc
      ((mul_eq_zero.mp h).resolve_left (pow_ne_zero _ hk.ne'))
  · intro U hU hcard sphere
    let f : ℝ² ↪ ℝ² := scaleEmbedding k hk
    let V := f ⁻¹' U
    have e : f '' V = U := Set.image_preimage_eq_of_subset (fun u hu => by
      obtain ⟨p,_,hp⟩ := hU hu
      exact ⟨p,hp⟩)
    have hV : V ⊆ S := by
      intro p hp
      obtain ⟨q,hq,eq⟩ := hU hp
      exact (f.injective eq) ▸ hq
    have hc : V.ncard = 4 := (Set.ncard_image_of_injective V f.injective).symm.trans (e ▸ hcard)
    obtain ⟨o,r,hr⟩ := sphere
    apply gp.2 V hV hc
    refine ⟨k⁻¹ • o,r/k,?_⟩
    intro p hp
    have e' : k • (k⁻¹ • o) = o := by rw [smul_smul,mul_inv_cancel₀ hk.ne',one_smul]
    have h := hr (f p) hp
    change dist (k • p) o = r at h
    rw [← e',dist_smul₀,Real.norm_eq_abs,abs_of_pos hk] at h
    exact (eq_div_iff hk.ne').2 (by linarith)

theorem onCircle_scale {S : Finset ℝ²} {r k : ℝ} (hk : 0 < k) (h : Erdos827.OnCircleOfRadius S r) :
    Erdos827.OnCircleOfRadius (S.map (scaleEmbedding k hk)) (k*r) := by
  obtain ⟨o,ho⟩ := h
  refine ⟨k • o,?_⟩
  intro q hq
  obtain ⟨p,hp,rfl⟩ := Finset.mem_map.mp hq
  change dist (k • p) (k • o) = _
  rw [dist_smul₀,Real.norm_eq_abs,abs_of_pos hk,ho p hp]

theorem bad_scale {S : Finset ℝ²} {k : ℝ} (hk : 0 < k) (bad : Bad S) :
    Bad (S.map (scaleEmbedding k hk)) := by
  classical
  let f := scaleEmbedding k hk
  intro T hT hc good
  let V := S.filter fun p => f p ∈ T
  have hmap : V.map f = T := by
    ext p
    constructor
    · intro h
      obtain ⟨q,hq,e⟩ := Finset.mem_map.mp h
      exact e ▸ (Finset.mem_filter.mp hq).2
    · intro hp
      obtain ⟨q,hq,rfl⟩ := Finset.mem_map.mp (hT hp)
      exact Finset.mem_map.mpr ⟨q,Finset.mem_filter.mpr ⟨hq,hp⟩,rfl⟩
  have hVc : V.card = 5 := by simpa using (congrArg Finset.card hmap).trans hc
  have n := bad V (Finset.filter_subset _ _) hVc
  apply n
  intro A hA B hB hAc hBc hne r ha hb
  have subA : A.map f ⊆ T := by rw [← hmap]; exact Finset.map_subset_map.mpr hA
  have subB : B.map f ⊆ T := by rw [← hmap]; exact Finset.map_subset_map.mpr hB
  exact good _ subA _ subB (by simpa) (by simpa)
    (fun e => hne (Finset.map_injective f e)) (k*r) (onCircle_scale hk ha) (onCircle_scale hk hb)

noncomputable def anchorParameter (i : Fin 5) : ℝ := ![1/2,1,2,3,-3] i

theorem prescribed_parameter (i : Fin 5) : E827.point (anchorParameter i) ∈ prescribed := by
  fin_cases i <;> simp [anchorParameter,prescribed]

theorem scaledAnchor_parameter (i : Fin 5) :
    (6 : ℝ) • E827.point (anchorParameter i) = anchor i := by
  apply PiLp.ext
  intro j
  fin_cases i <;> fin_cases j <;> norm_num [anchorParameter,E827.point,anchor,anchorCoords,xy]

theorem scaledAnchors_subset {S : Finset ℝ²} (ha : prescribed ⊆ S) :
    scaledAnchors ⊆ S.map (scaleEmbedding 6 (by norm_num)) := by
  intro p hp
  obtain ⟨i,_,rfl⟩ := Finset.mem_map.mp hp
  refine Finset.mem_map.mpr ⟨E827.point (anchorParameter i),ha (prescribed_parameter i),?_⟩
  exact scaledAnchor_parameter i

theorem scaled_good_of_card_bound
    (bounded : ∀ S : Finset ℝ², scaledAnchors ⊆ S → InGeneralPosition (S : Set ℝ²) →
      Bad S → S.card ≤ 12) : FiveAnchorThirteen := by
  intro S hc ha gp
  by_contra! bad
  have sb : Bad (S.map (scaleEmbedding 6 (by norm_num))) :=
    bad_scale (by norm_num) (fun T hT hcard hgood => bad T hT hcard hgood)
  have sg : InGeneralPosition (↑(S.map (scaleEmbedding 6 (by norm_num))) : Set ℝ²) := by
    rw [Finset.coe_map]
    exact generalPosition_scale (by norm_num) gp
  have bound := bounded _ (scaledAnchors_subset ha) sg sb
  simp [hc] at bound

end E827.FiveAnchor
