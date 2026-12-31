import E827UpperOrderGlobalReal

/-! Count the ordinary chambers and state their five-score conclusion directly
in terms of the positive four-log sums of a real configuration. -/
namespace E827Upper.Ordinary
open E827.SignPatterns

def listedSigns (m : Nat) : List Quad :=
  quads.filter (fun q => m.testBit (quads.idxOf q))

def exceptionalPatterns : List (List Quad) := hardMasks.map listedSigns

def ordinaryPatterns : List (List Quad) :=
  patterns.filter (fun p => !(exceptionalPatterns.contains p))

set_option maxRecDepth 50000 in
set_option maxHeartbeats 0 in
theorem ordinaryPatterns_count : ordinaryPatterns.length = 342 := by decide +kernel

private theorem positives_of_matches {x : Fin 7 → ℝ} {m : Nat} (hm : E827Hard.Matches x m) :
    positives (fun i => Real.log (x i)) = listedSigns m := by
  apply List.filter_congr
  intro q hq
  obtain ⟨i,j,k,l⟩ := q
  have inc : quads.all (fun q => decide (q.1 < q.2.1 ∧ q.2.1 < q.2.2.1 ∧ q.2.2.1 < q.2.2.2)) = true := by decide
  obtain ⟨hij,hjk,hkl⟩ := of_decide_eq_true (List.all_eq_true.mp inc (i,j,k,l) hq)
  have h := hm i j k l hij hjk hkl
  unfold total
  cases hh : m.testBit (quads.idxOf (i,j,k,l)) <;> simp [hh] at h ⊢
  · exact le_of_lt h
  · exact h

theorem selection_of_ordinary_pattern (x : Fin 7 → ℝ) (pos : ∀ i, 0 < x i)
    (ord : StrictMono x) (gp : ∀ i j k l, i < j → j < k → k < l →
      Real.log (x i) + Real.log (x j) + Real.log (x k) + Real.log (x l) ≠ 0)
    (h : positives (fun i => Real.log (x i)) ∈ ordinaryPatterns) :
    ∃ e : Fin 5 ↪o Fin 7, (E827.fiveScores (fun i => x (e i))).Nodup := by
  apply selection_of_ordinary x pos ord gp
  intro m hm hmatch
  have hin : positives (fun i => Real.log (x i)) ∈ exceptionalPatterns :=
    List.mem_map.mpr ⟨m,hm,(positives_of_matches hmatch).symm⟩
  have hout := (List.mem_filter.mp h).2
  simp [hin] at hout

end E827Upper.Ordinary
