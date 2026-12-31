import E827UpperCoveredRegions
import Erdos827UpperReduction

/-! The one hundred covered four-product sign patterns yield a five-element
order embedding and five actual Euclidean points of distinct circumradii. -/

namespace E827.CoveredRegions

open SignPatterns E827Upper
open scoped EuclideanGeometry

private theorem scores_agree (a b c : ℝ) : squaredScore a b c = score a b c := by
  unfold squaredScore score
  ring

private theorem quad_strict {q : Quad} (h : q ∈ quads) :
    q.1 < q.2.1 ∧ q.2.1 < q.2.2.1 ∧ q.2.2.1 < q.2.2.2 := by
  have checked : quads.all (fun q => decide
      (q.1 < q.2.1 ∧ q.2.1 < q.2.2.1 ∧ q.2.2.1 < q.2.2.2)) = true := by decide
  exact of_decide_eq_true (List.all_eq_true.mp checked q h)

/-- The selection conclusion of `SevenScoreSelection` for points whose
observed four-log sign pattern belongs to `coveredPatterns`. -/
theorem selection_of_covered (x : Fin 7 → ℝ) (pos : ∀ i, 0 < x i) (ord : StrictMono x)
    (gp : ∀ i j k l, i < j → j < k → k < l →
      Real.log (x i) + Real.log (x j) + Real.log (x k) + Real.log (x l) ≠ 0)
    (covered : positives (fun i => Real.log (x i)) ∈ coveredPatterns) :
    ∃ e : Fin 5 ↪o Fin 7, (fiveScores (fun i => x (e i))).Nodup := by
  have hprod (q : Quad) (hq : q ∈ quads) : product x q ≠ 1 := by
    intro h
    obtain ⟨h₁,h₂,h₃⟩ := quad_strict hq
    apply gp _ _ _ _ h₁ h₂ h₃
    have hlog := congrArg Real.log h
    simpa [product, Real.log_mul, (pos _).ne'] using hlog
  obtain ⟨a,b,c,d,e,hab,hbc,hcd,hde,hn⟩ := five_of_covered x pos ord hprod covered
  let v : Fin 5 → Fin 7 := ![a,b,c,d,e]
  have hv : StrictMono v := by
    apply Fin.strictMono_iff_lt_succ.mpr
    intro i
    fin_cases i
    · exact hab
    · exact hbc
    · exact hcd
    · exact hde
  refine ⟨OrderEmbedding.ofStrictMono v hv, ?_⟩
  change (fiveScores (fun i => x (v i))).Nodup
  have v₀ : v 0 = a := rfl
  have v₁ : v 1 = b := rfl
  have v₂ : v 2 = c := rfl
  have v₃ : v 3 = d := rfl
  have v₄ : v 4 = e := rfl
  simpa only [fiveScores, fiveScoreTriples, fiveTriples, List.map_cons, List.map_nil,
    tripleValue, scores_agree, v₀, v₁, v₂, v₃, v₄] using hn

/-- Geometric form on either branch: a covered sign pattern selects a
five-point subset of the seven original points, with ten distinct radii. -/
theorem good_five_of_covered_parameters (u : Fin 7 → ℝ)
    (hsign : (∀ i, 0 < u i) ∨ (∀ i, u i < 0))
    (ord : StrictMono (fun i => (u i)^2))
    (hg : EuclideanGeometry.InGeneralPosition (Set.range (fun i => point (u i))))
    (covered : positives (fun i => Real.log ((u i)^2)) ∈ coveredPatterns) :
    ∃ T ⊆ Finset.univ.image (fun i => point (u i)), T.card = 5 ∧
      Erdos827.HasDistinctCircumradii T := by
  classical
  have hn (i : Fin 7) : u i ≠ 0 := hsign.elim (fun h => (h i).ne') (fun h => (h i).ne)
  have hp (i : Fin 7) : 0 < (u i)^2 := sq_pos_of_ne_zero (hn i)
  have hu : Function.Injective u := fun _ _ h => ord.injective (congrArg (fun a : ℝ => a^2) h)
  have gp (i j k l : Fin 7) (hij : i < j) (hjk : j < k) (hkl : k < l) :
      Real.log ((u i)^2) + Real.log ((u j)^2) + Real.log ((u k)^2) + Real.log ((u l)^2) ≠ 0 := by
    intro hzero
    have ht : 0 < u i * u j * u k * u l := by
      rcases hsign with h | h
      · exact mul_pos (mul_pos (mul_pos (h i) (h j)) (h k)) (h l)
      · rw [mul_assoc (u i * u j)]
        exact mul_pos (mul_pos_of_neg_of_neg (h i) (h j)) (mul_pos_of_neg_of_neg (h k) (h l))
    apply four_square_product_ne_one hg ⟨i,rfl⟩ ⟨j,rfl⟩ ⟨k,rfl⟩ ⟨l,rfl⟩
      (hu.ne hij.ne) (hu.ne (hij.trans hjk).ne) (hu.ne ((hij.trans hjk).trans hkl).ne)
      (hu.ne hjk.ne) (hu.ne (hjk.trans hkl).ne) (hu.ne hkl.ne) ht
    apply Real.eq_one_of_pos_of_log_eq_zero (by positivity [hp i, hp j, hp k, hp l])
    simpa [Real.log_mul, (hp _).ne'] using hzero
  obtain ⟨e,he⟩ := selection_of_covered (fun i => (u i)^2) hp ord gp covered
  let v : Fin 5 → ℝ := fun i => u (e i)
  have hv : Function.Injective v := hu.comp e.injective
  refine ⟨Finset.univ.image (fun i => point (v i)), ?_, ?_,
    hasDistinctCircumradii_of_fiveScores v (fun i => hn (e i)) hv he⟩
  · intro p h
    obtain ⟨i, _, rfl⟩ := Finset.mem_image.mp h
    exact Finset.mem_image.mpr ⟨e i, Finset.mem_univ _, rfl⟩
  · have hpt : Function.Injective (fun i => point (v i)) := point_injective.comp hv
    rw [Finset.card_image_of_injective _ hpt]
    simp

end E827.CoveredRegions
