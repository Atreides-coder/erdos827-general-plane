module

public import E827FiveAnchorLean.SevenSupportReduction
public import E827FiveAnchorLean.PairBoxCoverage

/-! Reduce the compatibility step for the thirteen-point target to tests
between endpoints of the original list. Each point receives one support label,
even when geometrically it belongs to several supports. -/

@[expose] public section

open scoped EuclideanGeometry
namespace E827.FiveAnchor
open Certificate.Dense

def endpointVertices : Finset PointRef :=
  (pairRefs.flatMap (fun r => [r.1,r.2])).toFinset

set_option maxHeartbeats 0 in
set_option maxRecDepth 65536 in
theorem endpointVertices_count : endpointVertices.card = 825 := by decide +kernel

theorem endpoints_mem {r : PointRef × PointRef} (hr : r ∈ pairRefs) :
    r.1 ∈ endpointVertices ∧ r.2 ∈ endpointVertices := by
  constructor <;>
    simp only [endpointVertices,List.mem_toFinset,List.mem_flatMap] <;>
    exact ⟨r,hr,by simp⟩

def RealizesVertex (v : PointRef) (x : ℝ²) : Prop :=
  ∃ t : ℝ, Represents v t ∧ (supportChart v.support t).toPlane = x

theorem realized_vertex_unique {v : PointRef} {a b : ℝ²}
    (ha : RealizesVertex v a) (hb : RealizesVertex v b) : a = b := by
  obtain ⟨s,⟨e,he,hs,zs⟩,aEq⟩ := ha
  obtain ⟨t,⟨f,hf,ht,zt⟩,bEq⟩ := hb
  rw [he] at hf
  obtain rfl := Option.some.inj hf
  have st : s = t := (endpoint_unique he).unique ⟨hs,zs⟩ ⟨ht,zt⟩
  subst t
  exact aEq.symm.trans bEq

def RowRealizes (r : PointRef × PointRef) (a b : ℝ²) : Prop :=
  RealizesVertex r.1 a ∧ RealizesVertex r.2 b ∨ RealizesVertex r.1 b ∧ RealizesVertex r.2 a

theorem row_endpoints_are_vertices {r : PointRef × PointRef} (mem : r ∈ pairRefs)
    {a b : ℝ²} (h : RowRealizes r a b) : ∃ v ∈ endpointVertices, RealizesVertex v a := by
  obtain ⟨u,v⟩ := endpoints_mem mem
  rcases h with ab | ba
  · exact ⟨r.1,u,ab.1⟩
  · exact ⟨r.2,v,ba.2⟩

theorem six_supported_of_row_compatibility (points : Finset ℝ²) (label : ℝ² → Fin 5)
    (complete : ∀ a ∈ points, ∀ b ∈ points, a ≠ b → label a = label b →
      ∃ r ∈ pairRefs, RowRealizes r a b)
    (obstruction : ∀ r ∈ pairRefs, ∀ v ∈ endpointVertices, ∀ a ∈ points,
      ∀ b ∈ points, ∀ c ∈ points, a ≠ b → a ≠ c → b ≠ c →
        RowRealizes r a b → RealizesVertex v c → False) : points.card ≤ 6 := by
  classical
  apply six_supported_of_finite_obstruction points label
  intro a ha b hb c hc d hd ab ac bc cd lab lcd
  obtain ⟨r,hr,hab⟩ := complete a ha b hb ab lab
  obtain ⟨w,hw,hcd⟩ := complete c hc d hd cd lcd
  obtain ⟨v,hv,vc⟩ := row_endpoints_are_vertices hw hcd
  exact obstruction r hr v hv a ha b hb c hc ab ac bc hab vc

end E827.FiveAnchor
