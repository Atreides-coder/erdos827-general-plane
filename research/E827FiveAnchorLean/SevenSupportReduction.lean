module

public import E827FiveAnchorLean.Finite

/-! With seven supported points in five blocks, an obstruction only has
to be checked against points that already participate in a same-block pair. -/

@[expose] public section

namespace E827.FiveAnchor

theorem same_block_pair_of_six {α : Type*} [DecidableEq α] (points : Finset α)
    (label : α → Fin 5) (big : 5 < points.card) :
    ∃ a ∈ points, ∃ b ∈ points, a ≠ b ∧ label a = label b := by
  classical
  by_contra! none
  have inj : Set.InjOn label (points : Set α) := by
    intro a ha b hb eq
    by_contra ne
    exact none a ha b hb ne eq
  have image := Finset.card_image_iff.mpr inj
  have bound := Finset.card_le_univ (points.image label)
  rw [image] at bound
  exact (not_lt_of_ge (by simpa using bound : points.card ≤ 5)) big

theorem seven_force_pair_and_covered_third {α : Type*} [DecidableEq α] (points : Finset α)
    (label : α → Fin 5) (big : 6 < points.card) :
    ∃ a ∈ points, ∃ b ∈ points, ∃ c ∈ points, ∃ d ∈ points,
      a ≠ b ∧ a ≠ c ∧ b ≠ c ∧ c ≠ d ∧ label a = label b ∧ label c = label d := by
  obtain ⟨a,ha,b,hb,ab,lab⟩ := same_block_pair_of_six points label (by omega)
  have six : 5 < (points.erase a).card := by rw [Finset.card_erase_of_mem ha]; omega
  obtain ⟨c,hc,d,hd,cd,lcd⟩ := same_block_pair_of_six (points.erase a) label six
  obtain ⟨ca,hc⟩ := Finset.mem_erase.mp hc
  obtain ⟨da,hd⟩ := Finset.mem_erase.mp hd
  by_cases bc : b = c
  · exact ⟨a,ha,b,hb,d,hd,c,hc,ab,da.symm,bc ▸ cd,cd.symm,lab,lcd.symm⟩
  · exact ⟨a,ha,b,hb,c,hc,d,hd,ab,ca.symm,bc,cd,lab,lcd⟩

theorem six_supported_of_finite_obstruction {α : Type*} [DecidableEq α] (points : Finset α)
    (label : α → Fin 5) (obstruction :
      ∀ a ∈ points, ∀ b ∈ points, ∀ c ∈ points, ∀ d ∈ points,
        a ≠ b → a ≠ c → b ≠ c → c ≠ d → label a = label b → label c = label d → False) :
    points.card ≤ 6 := by
  by_contra! big
  obtain ⟨a,ha,b,hb,c,hc,d,hd,ab,ac,bc,cd,lab,lcd⟩ := seven_force_pair_and_covered_third points label big
  exact obstruction a ha b hb c hc d hd ab ac bc cd lab lcd

end E827.FiveAnchor
