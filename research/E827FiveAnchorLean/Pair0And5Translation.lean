module

public import E827FiveAnchorLean.PairBoxCoverage
public import E827FiveAnchorLean.RationalCharts

/-! Geometry of the ten stored circle 0 / circle 5 rows. -/

@[expose] public section

open scoped EuclideanGeometry
namespace E827.FiveAnchor
open Certificate Certificate.Dense

set_option maxHeartbeats 0
set_option maxRecDepth 32768

theorem pair05_same_indices :
    (pairRefs.filter (fun r => r.1.support == 0 && r.2.support == 5)).all
      (fun r => r.1.polynomial == r.2.polynomial && r.1.band == r.2.band) = true := by decide

theorem pair05_same_parameter {s t : ℝ} (h : TwoRefMatch 0 5 s t) : s = t := by
  obtain ⟨⟨a,b⟩,mem,ha,hb,⟨e,he,se,sz⟩,⟨f,hf,tf,tz⟩⟩ := h
  have both : (a,b) ∈ pairRefs.filter (fun r => r.1.support == 0 && r.2.support == 5) :=
    List.mem_filter.mpr ⟨mem,by simp_all⟩
  obtain ⟨p,idx⟩ : a.polynomial = b.polynomial ∧ a.band = b.band := by
    simpa using List.all_eq_true.mp pair05_same_indices (a,b) both
  have same : endpoint a = endpoint b := by simp [endpoint,p,idx]
  rw [← same,he] at hf
  obtain rfl := Option.some.inj hf
  exact (endpoint_unique he).unique ⟨se,sz⟩ ⟨tf,tz⟩

theorem pair05_chart_translate (s : ℝ) :
    (supportChart 5 s).toPlane 0 = (supportChart 0 s).toPlane 0 + 6 ∧
    (supportChart 5 s).toPlane 1 = (supportChart 0 s).toPlane 1 - 3 := by
  rw [← rationalChart5T_eval s s,← rationalChart0S_eval s s]
  have a : (0:ℝ) < 45*s^2+45 := by positivity
  have b : (0:ℝ) < 162*s^2+162 := by positivity
  norm_num [HPoint.toPlane,HPoly.eval,rationalChart0S,rationalChart5T,
    coordinateAssignment,Term.eval,Exponents.eval]
  constructor <;> field_simp <;> nlinarith [sq_nonneg s]

theorem pair05_refs_translate {s t : ℝ} (h : TwoRefMatch 0 5 s t) :
    (supportChart 5 t).toPlane 0 = (supportChart 0 s).toPlane 0 + 6 ∧
    (supportChart 5 t).toPlane 1 = (supportChart 0 s).toPlane 1 - 3 :=
  (pair05_same_parameter h) ▸ pair05_chart_translate s

end E827.FiveAnchor
