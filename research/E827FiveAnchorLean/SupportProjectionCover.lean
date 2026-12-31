module

public import E827FiveAnchorLean.GuardedWindow

/-! A projection table for a support pair may use a different second window
for each factor of the first window. Each second window must be covered in full. -/

@[expose] public section

namespace E827.FiveAnchor

open Certificate

structure SupportProjectionBranch where
  otherFactor : Sparse
  first : Projection
  second : Projection

structure SupportProjectionFiber where
  factor : Sparse
  otherWindow : Nat
  branches : List SupportProjectionBranch

structure SupportProjectionTable where
  firstWindow : Nat
  fibers : List SupportProjectionFiber

def SupportProjectionBranch.check (f : Sparse) (b : SupportProjectionBranch) : Bool :=
  b.first.compactValid f b.otherFactor false && b.second.compactValid f b.otherFactor true

def SupportProjectionFiber.check (windows : List (List Sparse)) (r : SupportProjectionFiber) : Bool :=
  match windows[r.otherWindow]? with
  | none => false
  | some fs =>
    decide (r.branches.map SupportProjectionBranch.otherFactor = fs) &&
    r.branches.all (SupportProjectionBranch.check r.factor)

def SupportProjectionTable.check (windows : List (List Sparse)) (r : SupportProjectionTable) : Bool :=
  match windows[r.firstWindow]? with
  | none => false
  | some fs =>
    decide (r.fibers.map SupportProjectionFiber.factor = fs) &&
    r.fibers.all (SupportProjectionFiber.check windows)

noncomputable def SupportProjectionBranch.grid (r : SupportProjectionBranch) : Finset (ℝ × ℝ) := by
  classical
  exact r.first.output.poly.roots.toFinset ×ˢ r.second.output.poly.roots.toFinset

noncomputable def SupportProjectionTable.grid (r : SupportProjectionTable) : Finset (ℝ × ℝ) := by
  classical
  exact (r.fibers.flatMap SupportProjectionFiber.branches).toFinset.biUnion SupportProjectionBranch.grid

theorem SupportProjectionBranch.mem_grid {f : Sparse} {r : SupportProjectionBranch}
    (h : r.check f = true) {s t : ℝ}
    (hf : eval (coordinateAssignment s t) f = 0) (hg : eval (coordinateAssignment s t) r.otherFactor = 0) :
    (s,t) ∈ r.grid := by
  classical
  have checks : r.first.compactValid f r.otherFactor false = true ∧
      r.second.compactValid f r.otherFactor true = true := by
    simpa [SupportProjectionBranch.check] using h
  have a := Projection.compactSound checks.1 s t hf hg
  have b := Projection.compactSound checks.2 s t hf hg
  exact Finset.mem_product.mpr ⟨Multiset.mem_toFinset.mpr ((Polynomial.mem_roots a.2).mpr a.1),
    Multiset.mem_toFinset.mpr ((Polynomial.mem_roots b.2).mpr b.1)⟩

theorem SupportProjectionTable.mem_grid {windows : List (List Sparse)} {r : SupportProjectionTable}
    (check : r.check windows = true) {s t : ℝ}
    (hz : ∀ fs ∈ windows, ∃ f ∈ fs, eval (coordinateAssignment s t) f = 0) : (s,t) ∈ r.grid := by
  classical
  unfold SupportProjectionTable.check at check
  cases hi : windows[r.firstWindow]? with
  | none => simp [hi] at check
  | some fs =>
    have h : r.fibers.map SupportProjectionFiber.factor = fs ∧
        r.fibers.all (SupportProjectionFiber.check windows) = true := by simpa [hi] using check
    obtain ⟨f,hf,zf⟩ := hz fs (List.mem_of_getElem? hi)
    obtain ⟨fiber,hfiber,rfl⟩ := List.mem_map.mp (h.1.symm ▸ hf)
    have checkFiber := List.all_eq_true.mp h.2 fiber hfiber
    unfold SupportProjectionFiber.check at checkFiber
    cases hj : windows[fiber.otherWindow]? with
    | none => simp [hj] at checkFiber
    | some gs =>
      have c : fiber.branches.map SupportProjectionBranch.otherFactor = gs ∧
          fiber.branches.all (SupportProjectionBranch.check fiber.factor) = true := by
        simpa [hj] using checkFiber
      obtain ⟨g,hg,zg⟩ := hz gs (List.mem_of_getElem? hj)
      obtain ⟨b,hb,rfl⟩ := List.mem_map.mp (c.1.symm ▸ hg)
      have row := List.all_eq_true.mp c.2 b hb
      exact Finset.mem_biUnion.mpr ⟨b,List.mem_toFinset.mpr (List.mem_flatMap.mpr ⟨fiber,hfiber,hb⟩),
        b.mem_grid row zf zg⟩

end E827.FiveAnchor
