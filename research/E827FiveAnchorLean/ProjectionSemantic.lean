module

public import E827FiveAnchorLean.ProjectionCompact
public import E827FiveAnchorLean.AnchorWindowUse

/-! Transport verified arithmetic projection data back into the planar
problem. This module is independent of the size of the certificate table. -/

@[expose] public section

open EuclideanGeometry
open scoped EuclideanGeometry
open E827.FiveAnchor.Certificate

namespace E827.FiveAnchor

abbrev ProjectionRow := FactorID × FactorID × Projection × Projection

def rowCheck (r : ProjectionRow) : Bool :=
  r.2.2.1.compactValid (factor r.1) (factor r.2.1) false &&
  r.2.2.2.compactValid (factor r.1) (factor r.2.1) true

def CoversFactorPairs (rs : List ProjectionRow) : Prop :=
  ∀ i ∈ allowed false, ∀ j ∈ allowed true, i ≠ j →
    ∃ r ∈ rs, r.1 = i ∧ r.2.1 = j

noncomputable def projectedGrid (rows : List ProjectionRow) : Finset (ℝ × ℝ) := by
  classical
  exact rows.toFinset.biUnion fun row =>
    row.2.2.1.output.poly.roots.toFinset ×ˢ row.2.2.2.output.poly.roots.toFinset

theorem mem_projectedGrid_of_distinctZeros {rs : List ProjectionRow}
    (checked : rs.all rowCheck = true) (covers : CoversFactorPairs rs)
    {i j : FactorID} (hi : i ∈ allowed false) (hj : j ∈ allowed true) (hne : i ≠ j)
    (x y : ℝ) (hx : eval (coordinateAssignment x y) (factor i) = 0)
    (hy : eval (coordinateAssignment x y) (factor j) = 0) :
    (x,y) ∈ projectedGrid rs := by
  classical
  obtain ⟨r,hr,hi',hj'⟩ := covers i hi j hj hne
  rcases r with ⟨i',j',first,second⟩
  dsimp at hi' hj'
  subst i'
  subst j'
  have both := List.all_eq_true.mp checked _ hr
  have tests :
      first.compactValid (factor i) (factor j) false = true ∧
      second.compactValid (factor i) (factor j) true = true := by
    simpa [rowCheck] using both
  obtain ⟨r₁,n₁⟩ := Projection.compactSound tests.1 x y hx hy
  obtain ⟨r₂,n₂⟩ := Projection.compactSound tests.2 x y hx hy
  exact Finset.mem_biUnion.mpr ⟨(i,j,first,second),List.mem_toFinset.mpr hr,
    Finset.mem_product.mpr ⟨Multiset.mem_toFinset.mpr (Polynomial.mem_roots n₁ |>.mpr r₁),
      Multiset.mem_toFinset.mpr (Polynomial.mem_roots n₂ |>.mpr r₂)⟩⟩

theorem bad_window_support_or_projectedGrid {rs : List ProjectionRow}
    (checked : rs.all rowCheck = true) (covers : CoversFactorPairs rs)
    {S : Finset ℝ²} (gp : InGeneralPosition (S : Set ℝ²)) (bad : Bad S)
    (ha : ∀ i, anchor i ∈ S) {x y : ℝ} (hp : xy x y ∈ S)
    (hn : ∀ i, anchor i ≠ xy x y) :
    (∃ i, onSupport i x y) ∨ (x,y) ∈ projectedGrid rs := by
  classical
  by_cases hex : ∃ f ∈ common, eval (coordinateAssignment x y) (factor f) = 0
  · obtain ⟨f,hf,hz⟩ := hex
    exact Or.inl (on_support_of_common_zero hf hz)
  · apply Or.inr
    obtain ⟨f,hf,g,hg,hne,hz,hz'⟩ := zero_distinctFactors_off_common gp ha hp hn
      (bad_window_collision bad ha hp hn false) (bad_window_collision bad ha hp hn true)
      (fun f hf he => hex ⟨f,hf,he⟩)
    exact mem_projectedGrid_of_distinctZeros checked covers hf hg hne x y hz hz'

end E827.FiveAnchor
