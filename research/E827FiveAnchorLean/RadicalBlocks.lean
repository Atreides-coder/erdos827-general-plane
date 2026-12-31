module

public import E827FiveAnchorLean.RadicalNorm
public import E827FiveAnchorLean.SupportPairs

/-! Each of the 31 starting support pairs shares a single radicand.
Only eight of the pairs have a nonzero radicand. -/

@[expose] public section

namespace E827.FiveAnchor

open Certificate

def nonrationalBlockPairs := sameBlockPairs.filter (fun ij => (supportEquation ij.1).1 != 0)

theorem nonrationalBlockPairs_count : nonrationalBlockPairs.length = 8 := by decide

theorem block_radicands_agree {i j : SupportID} (h : (i,j) ∈ sameBlockPairs) :
    (supportEquation i).1 = (supportEquation j).1 ∧
    (supportEquation i).1 ∈ ([0,61,211,4585] : List ℤ) := by
  have ok : sameBlockPairs.all (fun ij => decide ((supportEquation ij.1).1 = (supportEquation ij.2).1 ∧
      (supportEquation ij.1).1 ∈ ([0,61,211,4585] : List ℤ))) = true := by decide
  exact of_decide_eq_true (List.all_eq_true.mp ok (i,j) h)

theorem single_window_root {d : ℤ} {rows : List RadicalFactor} (checked : rows.all
    (RadicalFactor.singleCheck d) = true) {env : ℕ → ℝ} {r : ℝ} (hr : r^2 = d)
    (hit : ∃ g ∈ rows, g.value env r = 0) :
    ∃ p ∈ rows.flatMap RadicalFactor.factors, eval env p = 0 := by
  obtain ⟨g,hg,z⟩ := hit
  obtain ⟨p,hp,hz⟩ := g.single_root (List.all_eq_true.mp checked g hg) env hr z
  exact ⟨p,List.mem_flatMap.mpr ⟨g,hg,hp⟩,hz⟩

end E827.FiveAnchor
