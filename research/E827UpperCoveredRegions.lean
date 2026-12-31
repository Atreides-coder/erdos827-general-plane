import E827UpperOrderChains
import E827UpperSignPatterns

/-! The sixteen order-chain proofs certify distinct scores on exactly 100
of the 352 enumerated upward-closed four-product sign patterns.
The finite computation and the application to positive real data share
the same table of signed hypotheses. -/
namespace E827.CoveredRegions

open SignPatterns E827Upper

/-- A region places strict signs on the indicated quadruple products. -/
structure Region where
  positive : List Quad
  negative : List Quad

/-- Row i gives the positive and negative arguments of chamber_chain_i. -/
def region : Fin 16 → Region := ![
  ⟨[(1,3,4,6), (2,3,4,5)],
   [(1,2,3,4), (1,2,3,6), (1,2,4,5), (1,2,5,6), (1,3,4,5)]⟩, -- 00
  ⟨[(1,2,5,6), (2,3,4,6), (2,3,5,6), (3,4,5,6)],
   [(1,2,3,6), (1,3,4,6), (2,3,4,5)]⟩, -- 01
  ⟨[(0,3,4,6), (2,3,4,5)],
   [(0,2,3,4), (0,2,3,6), (0,2,4,5), (0,2,5,6), (0,3,4,5)]⟩, -- 02
  ⟨[(0,3,4,6), (1,3,4,5)],
   [(0,1,3,4), (0,1,3,6), (0,1,4,5), (0,1,5,6), (0,3,4,5)]⟩, -- 03
  ⟨[(0,2,5,6), (2,3,4,6), (2,3,5,6), (3,4,5,6)],
   [(0,2,3,6), (0,3,4,6), (2,3,4,5)]⟩, -- 04
  ⟨[(0,2,5,6), (1,2,3,6), (2,3,4,5), (2,3,4,6), (2,3,5,6), (3,4,5,6)],
   [(0,2,3,6), (0,3,4,6), (1,2,3,4), (1,3,4,5)]⟩, -- 05
  ⟨[(0,2,4,6), (1,2,4,5)],
   [(0,1,2,4), (0,1,2,6), (0,1,4,5), (0,1,5,6), (0,2,4,5)]⟩, -- 06
  ⟨[(0,2,3,6), (1,2,3,5)],
   [(0,1,2,3), (0,1,2,6), (0,1,3,4), (0,1,3,5), (0,1,4,6), (0,2,3,4), (0,3,4,5), (1,2,3,4)]⟩, -- 07
  ⟨[(0,2,3,6), (1,2,3,4)],
   [(0,1,2,3), (0,1,2,6), (0,1,3,4), (0,1,4,6), (0,2,3,4)]⟩, -- 08
  ⟨[(0,2,3,6), (1,2,3,5)],
   [(0,1,2,3), (0,1,2,6), (0,1,3,5), (0,1,5,6), (0,2,3,5)]⟩, -- 09
  ⟨[(0,2,3,5), (1,2,3,4)],
   [(0,1,2,3), (0,1,2,5), (0,1,3,4), (0,1,4,5), (0,2,3,4)]⟩, -- 10
  ⟨[(0,1,5,6), (1,3,4,6), (1,3,5,6), (3,4,5,6)],
   [(0,1,3,6), (0,3,4,6), (1,3,4,5)]⟩, -- 11
  ⟨[(0,1,5,6), (1,2,4,6), (1,2,5,6), (2,4,5,6)],
   [(0,1,2,6), (0,2,4,6), (1,2,4,5)]⟩, -- 12
  ⟨[(0,1,5,6), (1,2,3,6), (1,2,5,6), (2,3,5,6)],
   [(0,1,2,6), (0,2,3,6), (1,2,3,5)]⟩, -- 13
  ⟨[(0,1,4,6), (1,2,3,6), (1,2,4,6), (2,3,4,6)],
   [(0,1,2,6), (0,2,3,6), (1,2,3,4)]⟩, -- 14
  ⟨[(0,1,4,5), (1,2,3,5), (1,2,4,5), (2,3,4,5)],
   [(0,1,2,5), (0,2,3,5), (1,2,3,4)]⟩] -- 15

/-- An order ideal is represented by the list of its positive quadruples. -/
def accepts (r : Region) (s : List Quad) : Bool :=
  r.positive.all (fun q => s.contains q) && r.negative.all (fun q => !s.contains q)

def coveredPatterns : List (List Quad) :=
  patterns.filter fun s => (List.finRange 16).any fun i => accepts (region i) s

set_option maxRecDepth 50000 in
set_option maxHeartbeats 20000000 in
theorem coveredPatterns_count : coveredPatterns.length = 100 := by decide

private theorem mem_from_suffix (pre qs s : List Quad) (hs : s ∈ enumerate pre qs) :
    ∀ q ∈ s, q ∈ qs := by
  induction qs generalizing pre s with
  | nil =>
    have he : s = [] := by simpa [enumerate] using hs
    subst s
    simp
  | cons a qs ih =>
    have pos : ∀ t ∈ (enumerate (a :: pre) qs).map (a :: ·), ∀ q ∈ t, q ∈ a :: qs := by
      intro t ht q hq
      obtain ⟨r,hr,rfl⟩ := List.mem_map.mp ht
      rcases List.mem_cons.mp hq with h | h
      · simp [h]
      · exact List.mem_cons_of_mem _ (ih _ _ hr q h)
    unfold enumerate at hs
    split at hs
    · exact pos s hs
    · rcases List.mem_append.mp hs with h | h
      · exact fun q hq => List.mem_cons_of_mem _ (ih _ _ h q hq)
      · exact pos s h

private theorem enumerate_nodup (pre qs : List Quad) (hqs : qs.Nodup) :
    (enumerate pre qs).Nodup := by
  induction qs generalizing pre with
  | nil => simp [enumerate]
  | cons a qs ih =>
    obtain ⟨ha,hn⟩ := List.nodup_cons.mp hqs
    have pos : ((enumerate (a :: pre) qs).map (a :: ·)).Nodup :=
      List.Nodup.map (fun _ _ h => (List.cons.inj h).2) (ih _ hn)
    rw [enumerate]
    split
    · exact pos
    · apply List.Nodup.append (ih _ hn) pos
      intro s hs ht
      obtain ⟨r,hr,rfl⟩ := List.mem_map.mp ht
      exact ha (mem_from_suffix pre qs _ hs a (by simp))

/-- Distinct entries of the enumeration are distinct positive sign patterns. -/
theorem coveredPatterns_nodup : coveredPatterns.Nodup :=
  (enumerate_nodup [] quads (by decide)).filter _

/-- Cardinality after forgetting the enumeration order. -/
theorem coveredPatterns_card : coveredPatterns.toFinset.card = 100 :=
  (List.toFinset_card_of_nodup coveredPatterns_nodup).trans coveredPatterns_count

private theorem region_valid : ∀ i : Fin 16,
    ((region i).positive ++ (region i).negative).all (fun q => quads.contains q) = true := by
  decide

/-- Product of the four indexed squared magnitudes. -/
noncomputable def product (x : Fin 7 → ℝ) (q : Quad) : ℝ :=
  x q.1 * x q.2.1 * x q.2.2.1 * x q.2.2.2

private theorem mem_positives_iff {x : Fin 7 → ℝ} (pos : ∀ i, 0 < x i)
    {q : Quad} (hq : q ∈ quads) :
    q ∈ positives (fun i => Real.log (x i)) ↔ 1 < product x q := by
  have log_eq : total (fun i => Real.log (x i)) q = Real.log (product x q) := by
    unfold total product
    simp [Real.log_mul, (pos _).ne']
  have nonneg : 0 ≤ product x q :=
    mul_nonneg (mul_nonneg (mul_nonneg (pos _).le (pos _).le) (pos _).le) (pos _).le
  simp [positives, hq, log_eq, Real.log_pos_iff nonneg]

/-- Every matched row supplies five strictly increasing indices and the
distinctness of all ten triangle scores. -/
theorem five_of_match (x : Fin 7 → ℝ) (pos : ∀ i, 0 < x i) (ord : StrictMono x)
    (gp : ∀ q ∈ quads, product x q ≠ 1) (i : Fin 16)
    (hit : accepts (region i) (positives (fun k => Real.log (x k))) = true) :
    ∃ a b c d e : Fin 7, a < b ∧ b < c ∧ c < d ∧ d < e ∧
      ((fiveTriples a b c d e).map (tripleValue x)).Nodup := by
  obtain ⟨above, belowOne⟩ := Bool.and_eq_true_iff.mp hit
  have yes (q : Quad) (hm : q ∈ (region i).positive) : 1 < product x q := by
    have hq := List.contains_iff_mem.mp (List.all_eq_true.mp (region_valid i) q
      (List.mem_append_left _ hm))
    exact (mem_positives_iff pos hq).mp (List.contains_iff_mem.mp (List.all_eq_true.mp above q hm))
  have no (q : Quad) (hm : q ∈ (region i).negative) : product x q < 1 := by
    have hq := List.contains_iff_mem.mp (List.all_eq_true.mp (region_valid i) q
      (List.mem_append_right _ hm))
    apply lt_of_le_of_ne _ (gp q hq)
    apply le_of_not_gt
    intro hp
    have hn := List.all_eq_true.mp belowOne q hm
    simp at hn
    exact hn ((mem_positives_iff pos hq).mpr hp)
  fin_cases i
  · refine ⟨1, 2, 3, 4, 5, by decide, by decide, by decide, by decide, ?_⟩
    exact chamber_chain_00 x pos ord
      (no (1,2,3,4) (by decide)) (no (1,2,3,6) (by decide))
      (no (1,2,4,5) (by decide)) (no (1,2,5,6) (by decide))
      (no (1,3,4,5) (by decide)) (yes (1,3,4,6) (by decide))
      (yes (2,3,4,5) (by decide))
  · refine ⟨2, 3, 4, 5, 6, by decide, by decide, by decide, by decide, ?_⟩
    exact chamber_chain_01 x pos ord
      (no (1,2,3,6) (by decide)) (yes (1,2,5,6) (by decide))
      (no (1,3,4,6) (by decide)) (no (2,3,4,5) (by decide))
      (yes (2,3,4,6) (by decide)) (yes (2,3,5,6) (by decide))
      (yes (3,4,5,6) (by decide))
  · refine ⟨0, 2, 3, 4, 5, by decide, by decide, by decide, by decide, ?_⟩
    exact chamber_chain_02 x pos ord
      (no (0,2,3,4) (by decide)) (no (0,2,3,6) (by decide))
      (no (0,2,4,5) (by decide)) (no (0,2,5,6) (by decide))
      (no (0,3,4,5) (by decide)) (yes (0,3,4,6) (by decide))
      (yes (2,3,4,5) (by decide))
  · refine ⟨0, 1, 3, 4, 5, by decide, by decide, by decide, by decide, ?_⟩
    exact chamber_chain_03 x pos ord
      (no (0,1,3,4) (by decide)) (no (0,1,3,6) (by decide))
      (no (0,1,4,5) (by decide)) (no (0,1,5,6) (by decide))
      (no (0,3,4,5) (by decide)) (yes (0,3,4,6) (by decide))
      (yes (1,3,4,5) (by decide))
  · refine ⟨2, 3, 4, 5, 6, by decide, by decide, by decide, by decide, ?_⟩
    exact chamber_chain_04 x pos ord
      (no (0,2,3,6) (by decide)) (yes (0,2,5,6) (by decide))
      (no (0,3,4,6) (by decide)) (no (2,3,4,5) (by decide))
      (yes (2,3,4,6) (by decide)) (yes (2,3,5,6) (by decide))
      (yes (3,4,5,6) (by decide))
  · refine ⟨2, 3, 4, 5, 6, by decide, by decide, by decide, by decide, ?_⟩
    exact chamber_chain_05 x pos ord
      (no (0,2,3,6) (by decide)) (yes (0,2,5,6) (by decide))
      (no (0,3,4,6) (by decide)) (no (1,2,3,4) (by decide))
      (yes (1,2,3,6) (by decide)) (no (1,3,4,5) (by decide))
      (yes (2,3,4,5) (by decide)) (yes (2,3,4,6) (by decide))
      (yes (2,3,5,6) (by decide)) (yes (3,4,5,6) (by decide))
  · refine ⟨0, 1, 2, 4, 5, by decide, by decide, by decide, by decide, ?_⟩
    exact chamber_chain_06 x pos ord
      (no (0,1,2,4) (by decide)) (no (0,1,2,6) (by decide))
      (no (0,1,4,5) (by decide)) (no (0,1,5,6) (by decide))
      (no (0,2,4,5) (by decide)) (yes (0,2,4,6) (by decide))
      (yes (1,2,4,5) (by decide))
  · refine ⟨0, 1, 2, 3, 4, by decide, by decide, by decide, by decide, ?_⟩
    exact chamber_chain_07 x pos ord
      (no (0,1,2,3) (by decide)) (no (0,1,2,6) (by decide))
      (no (0,1,3,4) (by decide)) (no (0,1,3,5) (by decide))
      (no (0,1,4,6) (by decide)) (no (0,2,3,4) (by decide))
      (yes (0,2,3,6) (by decide)) (no (0,3,4,5) (by decide))
      (no (1,2,3,4) (by decide)) (yes (1,2,3,5) (by decide))
  · refine ⟨0, 1, 2, 3, 4, by decide, by decide, by decide, by decide, ?_⟩
    exact chamber_chain_08 x pos ord
      (no (0,1,2,3) (by decide)) (no (0,1,2,6) (by decide))
      (no (0,1,3,4) (by decide)) (no (0,1,4,6) (by decide))
      (no (0,2,3,4) (by decide)) (yes (0,2,3,6) (by decide))
      (yes (1,2,3,4) (by decide))
  · refine ⟨0, 1, 2, 3, 5, by decide, by decide, by decide, by decide, ?_⟩
    exact chamber_chain_09 x pos ord
      (no (0,1,2,3) (by decide)) (no (0,1,2,6) (by decide))
      (no (0,1,3,5) (by decide)) (no (0,1,5,6) (by decide))
      (no (0,2,3,5) (by decide)) (yes (0,2,3,6) (by decide))
      (yes (1,2,3,5) (by decide))
  · refine ⟨0, 1, 2, 3, 4, by decide, by decide, by decide, by decide, ?_⟩
    exact chamber_chain_10 x pos ord
      (no (0,1,2,3) (by decide)) (no (0,1,2,5) (by decide))
      (no (0,1,3,4) (by decide)) (no (0,1,4,5) (by decide))
      (no (0,2,3,4) (by decide)) (yes (0,2,3,5) (by decide))
      (yes (1,2,3,4) (by decide))
  · refine ⟨1, 3, 4, 5, 6, by decide, by decide, by decide, by decide, ?_⟩
    exact chamber_chain_11 x pos ord
      (no (0,1,3,6) (by decide)) (yes (0,1,5,6) (by decide))
      (no (0,3,4,6) (by decide)) (no (1,3,4,5) (by decide))
      (yes (1,3,4,6) (by decide)) (yes (1,3,5,6) (by decide))
      (yes (3,4,5,6) (by decide))
  · refine ⟨1, 2, 4, 5, 6, by decide, by decide, by decide, by decide, ?_⟩
    exact chamber_chain_12 x pos ord
      (no (0,1,2,6) (by decide)) (yes (0,1,5,6) (by decide))
      (no (0,2,4,6) (by decide)) (no (1,2,4,5) (by decide))
      (yes (1,2,4,6) (by decide)) (yes (1,2,5,6) (by decide))
      (yes (2,4,5,6) (by decide))
  · refine ⟨1, 2, 3, 5, 6, by decide, by decide, by decide, by decide, ?_⟩
    exact chamber_chain_13 x pos ord
      (no (0,1,2,6) (by decide)) (yes (0,1,5,6) (by decide))
      (no (0,2,3,6) (by decide)) (no (1,2,3,5) (by decide))
      (yes (1,2,3,6) (by decide)) (yes (1,2,5,6) (by decide))
      (yes (2,3,5,6) (by decide))
  · refine ⟨1, 2, 3, 4, 6, by decide, by decide, by decide, by decide, ?_⟩
    exact chamber_chain_14 x pos ord
      (no (0,1,2,6) (by decide)) (yes (0,1,4,6) (by decide))
      (no (0,2,3,6) (by decide)) (no (1,2,3,4) (by decide))
      (yes (1,2,3,6) (by decide)) (yes (1,2,4,6) (by decide))
      (yes (2,3,4,6) (by decide))
  · refine ⟨1, 2, 3, 4, 5, by decide, by decide, by decide, by decide, ?_⟩
    exact chamber_chain_15 x pos ord
      (no (0,1,2,5) (by decide)) (yes (0,1,4,5) (by decide))
      (no (0,2,3,5) (by decide)) (no (1,2,3,4) (by decide))
      (yes (1,2,3,5) (by decide)) (yes (1,2,4,5) (by decide))
      (yes (2,3,4,5) (by decide))

/-- Coverage by the enumerated 100 patterns has a concrete geometric-score consequence. -/
theorem five_of_covered (x : Fin 7 → ℝ) (pos : ∀ i, 0 < x i) (ord : StrictMono x)
    (gp : ∀ q ∈ quads, product x q ≠ 1)
    (h : positives (fun k => Real.log (x k)) ∈ coveredPatterns) :
    ∃ a b c d e : Fin 7, a < b ∧ b < c ∧ c < d ∧ d < e ∧
      ((fiveTriples a b c d e).map (tripleValue x)).Nodup := by
  obtain ⟨i, _, hi⟩ := List.any_eq_true.mp (List.mem_filter.mp h).2
  exact five_of_match x pos ord gp i hi

end E827.CoveredRegions
