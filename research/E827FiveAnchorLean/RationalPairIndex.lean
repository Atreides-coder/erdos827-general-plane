module

public import E827FiveAnchorLean.RationalPair0And3
public import E827FiveAnchorLean.RationalPair0And4
public import E827FiveAnchorLean.RationalPair0And5
public import E827FiveAnchorLean.RationalPair3And4
public import E827FiveAnchorLean.RationalPair3And5
public import E827FiveAnchorLean.RationalPair4And5
public import E827FiveAnchorLean.RationalPair10And11
public import E827FiveAnchorLean.RationalPair10And12
public import E827FiveAnchorLean.RationalPair10And15
public import E827FiveAnchorLean.RationalPair10And16
public import E827FiveAnchorLean.RationalPair11And12
public import E827FiveAnchorLean.RationalPair11And15
public import E827FiveAnchorLean.RationalPair11And16
public import E827FiveAnchorLean.RationalPair12And15
public import E827FiveAnchorLean.RationalPair12And16
public import E827FiveAnchorLean.RationalPair15And15
public import E827FiveAnchorLean.RationalPair15And16
public import E827FiveAnchorLean.RationalPair15And17
public import E827FiveAnchorLean.RationalPair16And16
public import E827FiveAnchorLean.RationalPair16And17

@[expose] public section

open EuclideanGeometry
open scoped EuclideanGeometry
namespace E827.FiveAnchor
open Certificate

structure RationalPairEntry where
  left : SupportID
  right : SupportID
  data : PairWindowCatalogue

def rationalPairEntries : List RationalPairEntry := [
  ⟨0,3,rational0And3Family⟩,
  ⟨0,4,rational0And4Family⟩,
  ⟨0,5,rational0And5Family⟩,
  ⟨3,4,rational3And4Family⟩,
  ⟨3,5,rational3And5Family⟩,
  ⟨4,5,rational4And5Family⟩,
  ⟨10,11,rational10And11Family⟩,
  ⟨10,12,rational10And12Family⟩,
  ⟨10,15,rational10And15Family⟩,
  ⟨10,16,rational10And16Family⟩,
  ⟨11,12,rational11And12Family⟩,
  ⟨11,15,rational11And15Family⟩,
  ⟨11,16,rational11And16Family⟩,
  ⟨12,15,rational12And15Family⟩,
  ⟨12,16,rational12And16Family⟩,
  ⟨15,15,rational15And15Family⟩,
  ⟨15,16,rational15And16Family⟩,
  ⟨15,17,rational15And17Family⟩,
  ⟨16,16,rational16And16Family⟩,
  ⟨16,17,rational16And17Family⟩]

theorem rationalPairEntries_complete : rationalPairEntries.map (fun e => (e.left,e.right)) =
    sameBlockPairs.filter (fun ij => (supportEquation ij.1).1 == 0 &&
      !([(10,17),(11,17),(12,17)] : List (SupportID × SupportID)).contains ij) := by decide

theorem rationalPairEntries_count : rationalPairEntries.length = 20 := by decide

theorem rationalPairEntry_geometry {e : RationalPairEntry} (he : e ∈ rationalPairEntries) (s t : ℝ) :
    e.data.valid = true ∧ e.data.first.eval (coordinateAssignment s t) = supportChart e.left s ∧
    e.data.second.eval (coordinateAssignment s t) = supportChart e.right t := by
  simp only [rationalPairEntries,List.mem_cons,List.not_mem_nil,or_false] at he
  rcases he with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
  · exact ⟨rational0And3_valid,rationalChart0S_eval s t,rationalChart3T_eval s t⟩
  · exact ⟨rational0And4_valid,rationalChart0S_eval s t,rationalChart4T_eval s t⟩
  · exact ⟨rational0And5_valid,rationalChart0S_eval s t,rationalChart5T_eval s t⟩
  · exact ⟨rational3And4_valid,rationalChart3S_eval s t,rationalChart4T_eval s t⟩
  · exact ⟨rational3And5_valid,rationalChart3S_eval s t,rationalChart5T_eval s t⟩
  · exact ⟨rational4And5_valid,rationalChart4S_eval s t,rationalChart5T_eval s t⟩
  · exact ⟨rational10And11_valid,rationalChart10S_eval s t,rationalChart11T_eval s t⟩
  · exact ⟨rational10And12_valid,rationalChart10S_eval s t,rationalChart12T_eval s t⟩
  · exact ⟨rational10And15_valid,rationalChart10S_eval s t,rationalChart15T_eval s t⟩
  · exact ⟨rational10And16_valid,rationalChart10S_eval s t,rationalChart16T_eval s t⟩
  · exact ⟨rational11And12_valid,rationalChart11S_eval s t,rationalChart12T_eval s t⟩
  · exact ⟨rational11And15_valid,rationalChart11S_eval s t,rationalChart15T_eval s t⟩
  · exact ⟨rational11And16_valid,rationalChart11S_eval s t,rationalChart16T_eval s t⟩
  · exact ⟨rational12And15_valid,rationalChart12S_eval s t,rationalChart15T_eval s t⟩
  · exact ⟨rational12And16_valid,rationalChart12S_eval s t,rationalChart16T_eval s t⟩
  · exact ⟨rational15And15_valid,rationalChart15S_eval s t,rationalChart15T_eval s t⟩
  · exact ⟨rational15And16_valid,rationalChart15S_eval s t,rationalChart16T_eval s t⟩
  · exact ⟨rational15And17_valid,rationalChart15S_eval s t,rationalChart17T_eval s t⟩
  · exact ⟨rational16And16_valid,rationalChart16S_eval s t,rationalChart16T_eval s t⟩
  · exact ⟨rational16And17_valid,rationalChart16S_eval s t,rationalChart17T_eval s t⟩

theorem rationalPairEntry_hits {e : RationalPairEntry} (he : e ∈ rationalPairEntries) {s t : ℝ}
    (zp : (supportChart e.left s).z ≠ 0) (zq : (supportChart e.right t).z ≠ 0)
    {S : Finset ℝ²} (gp : InGeneralPosition (S : Set ℝ²)) (bad : Bad S) (ha : ∀ k, anchor k ∈ S)
    (hp : (supportChart e.left s).toPlane ∈ S) (hq : (supportChart e.right t).toPlane ∈ S)
    (hna : ∀ k, anchor k ≠ (supportChart e.left s).toPlane) (hnb : ∀ k, anchor k ≠ (supportChart e.right t).toPlane)
    (hne : (supportChart e.left s).toPlane ≠ (supportChart e.right t).toPlane)
    (op : (supportChart e.left s).toPlane 0 * (supportChart e.left s).toPlane 1 ≠ 36)
    (oq : (supportChart e.right t).toPlane 0 * (supportChart e.right t).toPlane 1 ≠ 36) : e.data.hits s t := by
  obtain ⟨valid,p,q⟩ := rationalPairEntry_geometry he s t
  exact PairWindowCatalogue.hits_of_bad valid p q zp zq gp bad ha hp hq hna hnb hne op oq

end E827.FiveAnchor
