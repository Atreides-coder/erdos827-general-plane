module

public import E827FiveAnchorLean.Pair0And5Cut0
public import E827FiveAnchorLean.Pair0And5Cut1
public import E827FiveAnchorLean.Pair0And5Cut2
public import E827FiveAnchorLean.Pair0And5Cut3
public import E827FiveAnchorLean.Pair0And5Cut4
public import E827FiveAnchorLean.Pair0And5Cut5
public import E827FiveAnchorLean.Pair0And5Cut6
public import E827FiveAnchorLean.Pair0And5Cut7
public import E827FiveAnchorLean.Pair0And5Cut8
public import E827FiveAnchorLean.Pair0And5Cut9
public import E827FiveAnchorLean.Pair0And5Cut10
public import E827FiveAnchorLean.Pair0And5Cut11
public import E827FiveAnchorLean.Pair0And5Cut12
public import E827FiveAnchorLean.Pair0And5Cut13
public import E827FiveAnchorLean.Pair0And5Cut14
public import E827FiveAnchorLean.Pair0And5Cut15
public import E827FiveAnchorLean.Pair0And5Cut16
public import E827FiveAnchorLean.Pair0And5Cut17
public import E827FiveAnchorLean.Pair0And5Cut18
public import E827FiveAnchorLean.Pair0And5Cut19
public import E827FiveAnchorLean.Pair0And5Cut20
public import E827FiveAnchorLean.Pair0And5Cut21
public import E827FiveAnchorLean.Pair0And5Cut22
public import E827FiveAnchorLean.Pair0And5Cut23
public import E827FiveAnchorLean.Pair0And5Cut24
public import E827FiveAnchorLean.Pair0And5Cut25
public import E827FiveAnchorLean.Pair0And5Cut26
public import E827FiveAnchorLean.Pair0And5Cut27
public import E827FiveAnchorLean.Pair0And5Cut28
public import E827FiveAnchorLean.Pair0And5Cut29
public import E827FiveAnchorLean.Pair0And5Cut30
public import E827FiveAnchorLean.Pair0And5Cut31
public import E827FiveAnchorLean.Pair0And5Cut32
public import E827FiveAnchorLean.Pair0And5Cut33
public import E827FiveAnchorLean.Pair0And5Cut34
public import E827FiveAnchorLean.Pair0And5Cut35
public import E827FiveAnchorLean.Pair0And5Cut36
public import E827FiveAnchorLean.Pair0And5Cut37
public import E827FiveAnchorLean.Pair0And5Cut38
public import E827FiveAnchorLean.Pair0And5Cut39
public import E827FiveAnchorLean.Pair0And5Cut40
public import E827FiveAnchorLean.Pair0And5Cut41
public import E827FiveAnchorLean.Pair0And5Cut42
public import E827FiveAnchorLean.Pair0And5Cut43
public import E827FiveAnchorLean.Pair0And5Cut44
public import E827FiveAnchorLean.Pair0And5Cut45
public import E827FiveAnchorLean.Pair0And5Cut46
public import E827FiveAnchorLean.Pair0And5Cut47
public import E827FiveAnchorLean.Pair0And5Cut48
public import E827FiveAnchorLean.Pair0And5Cut49
public import E827FiveAnchorLean.Pair0And5Cut50
public import E827FiveAnchorLean.Pair0And5Boxes
public import E827FiveAnchorLean.Pair0And5Translation
public import E827FiveAnchorLean.DiagonalElimination

@[expose] public section

open EuclideanGeometry
open scoped EuclideanGeometry
namespace E827.FiveAnchor
open Certificate Certificate.Dense
set_option maxHeartbeats 0
set_option maxRecDepth 65536

def pair05Factors : List Coeffs := [[-149,-1569,34],[-31,-63,10],[-4,3],[1,0,1],[1,3],[19,18,-36,3],[51,82,-24,7],[61,51,4],[113,339,170],[123,226,3,16],[187,1021,-482,1282,204],[197,-1653,68],[347,117,428],[1597,4791,1360],[3953,2217,-3914,381,35]]

theorem pair05_t_candidates {s t : ℝ} (h : rational0And5Family.hits s t) : HasRoot t pair05Factors := by
  obtain ⟨f,hf,z⟩ := h rational0And5Window1 (by simp [rational0And5Family,rational0And5Windows])
  have keys : rational0And5Window1.candidates rational0And5Guards = [pair05Cut0Base,pair05Cut1Base,pair05Cut2Base,pair05Cut3Base,pair05Cut4Base,pair05Cut5Base,pair05Cut6Base,pair05Cut7Base,pair05Cut8Base,pair05Cut9Base,pair05Cut10Base,pair05Cut11Base,pair05Cut12Base,pair05Cut13Base,pair05Cut14Base,pair05Cut15Base,pair05Cut16Base,pair05Cut17Base,pair05Cut18Base,pair05Cut19Base,pair05Cut20Base,pair05Cut21Base,pair05Cut22Base,pair05Cut23Base,pair05Cut24Base,pair05Cut25Base,pair05Cut26Base,pair05Cut27Base,pair05Cut28Base,pair05Cut29Base,pair05Cut30Base,pair05Cut31Base,pair05Cut32Base,pair05Cut33Base,pair05Cut34Base,pair05Cut35Base,pair05Cut36Base,pair05Cut37Base,pair05Cut38Base,pair05Cut39Base] := by decide
  change f ∈ rational0And5Window1.candidates rational0And5Guards at hf
  rw [keys] at hf
  simp only [List.mem_cons,List.not_mem_nil,or_false] at hf
  have inc {ps : List Coeffs} (z : HasRoot t ps) (ok : ps.all (fun p => pair05Factors.contains p) = true) : HasRoot t pair05Factors := by
    obtain ⟨p,hp,zp⟩ := z
    exact ⟨p,by simpa using List.all_eq_true.mp ok p hp,zp⟩
  rcases hf with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
  · exact inc (pair05Cut0_root z h) (by decide)
  · exact inc (pair05Cut1_root z h) (by decide)
  · exact inc (pair05Cut2_root z h) (by decide)
  · exact inc (pair05Cut3_root z h) (by decide)
  · exact inc (pair05Cut4_root z h) (by decide)
  · exact inc (pair05Cut5_root z h) (by decide)
  · exact inc (pair05Cut6_root z h) (by decide)
  · exact inc (pair05Cut7_root z h) (by decide)
  · exact inc (pair05Cut8_root z h) (by decide)
  · exact inc (pair05Cut9_root z h) (by decide)
  · exact inc (pair05Cut10_root z h) (by decide)
  · exact inc (pair05Cut11_root z h) (by decide)
  · exact inc (pair05Cut12_root z h) (by decide)
  · exact inc (pair05Cut13_root z h) (by decide)
  · exact inc (pair05Cut14_root z h) (by decide)
  · exact inc (pair05Cut15_root z h) (by decide)
  · exact inc (pair05Cut16_root z h) (by decide)
  · exact inc (pair05Cut17_root z h) (by decide)
  · exact inc (pair05Cut18_root z h) (by decide)
  · exact inc (pair05Cut19_root z h) (by decide)
  · exact inc (pair05Cut20_root z h) (by decide)
  · exact inc (pair05Cut21_root z h) (by decide)
  · exact inc (pair05Cut22_root z h) (by decide)
  · exact inc (pair05Cut23_root z h) (by decide)
  · exact inc (pair05Cut24_root z h) (by decide)
  · exact inc (pair05Cut25_root z h) (by decide)
  · exact inc (pair05Cut26_root z h) (by decide)
  · exact inc (pair05Cut27_root z h) (by decide)
  · exact inc (pair05Cut28_root z h) (by decide)
  · exact inc (pair05Cut29_root z h) (by decide)
  · exact inc (pair05Cut30_root z h) (by decide)
  · exact inc (pair05Cut31_root z h) (by decide)
  · exact inc (pair05Cut32_root z h) (by decide)
  · exact inc (pair05Cut33_root z h) (by decide)
  · exact inc (pair05Cut34_root z h) (by decide)
  · exact inc (pair05Cut35_root z h) (by decide)
  · exact inc (pair05Cut36_root z h) (by decide)
  · exact inc (pair05Cut37_root z h) (by decide)
  · exact inc (pair05Cut38_root z h) (by decide)
  · exact inc (pair05Cut39_root z h) (by decide)

theorem pair05_t_exception {t : ℝ} (ht : t = 4/3 ∨ t = -1/3) :
    (supportChart 5 t).toPlane 0 * (supportChart 5 t).toPlane 1 = 36 := by
  rw [← rationalChart5T_eval 0 t]
  rcases ht with rfl | rfl <;>
    norm_num [rationalChart5T,HPoly.eval,HPoint.toPlane,coordinateAssignment,eval,Term.eval,Exponents.eval]

theorem pair05_match {s t : ℝ} (h : rational0And5Family.hits s t)
    (offq : (supportChart 5 t).toPlane 0 * (supportChart 5 t).toPlane 1 ≠ 36) : TwoRefMatch 0 5 s t := by
  obtain ⟨p,hp,z⟩ := pair05_t_candidates h
  simp only [pair05Factors,List.mem_cons,List.not_mem_nil,or_false] at hp
  rcases hp with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
  · have base := zero_of_dense_factor (s := s) (t := t) (second := true)
        (f := pair05Cut40Base) (p := [-149,-1569,34]) (by decide) z
    obtain ⟨q,hq,qs⟩ := pair05Cut40_root base h
    simp only [List.mem_singleton] at hq
    subst q
    exact pair05_match11 h qs z
  · have base := zero_of_dense_factor (s := s) (t := t) (second := true)
        (f := pair05Cut41Base) (p := [-31,-63,10]) (by decide) z
    obtain ⟨q,hq,qs⟩ := pair05Cut41_root base h
    contradiction
  · norm_num [value] at z
    exact (offq (pair05_t_exception (Or.inl (by linarith)))).elim
  · norm_num [value] at z
    exfalso
    nlinarith [sq_nonneg t]
  · norm_num [value] at z
    exact (offq (pair05_t_exception (Or.inr (by linarith)))).elim
  · have base := zero_of_dense_factor (s := s) (t := t) (second := true)
        (f := pair05Cut42Base) (p := [19,18,-36,3]) (by decide) z
    obtain ⟨q,hq,qs⟩ := pair05Cut42_root base h
    contradiction
  · have base := zero_of_dense_factor (s := s) (t := t) (second := true)
        (f := pair05Cut43Base) (p := [51,82,-24,7]) (by decide) z
    obtain ⟨q,hq,qs⟩ := pair05Cut43_root base h
    contradiction
  · have base := zero_of_dense_factor (s := s) (t := t) (second := true)
        (f := pair05Cut44Base) (p := [61,51,4]) (by decide) z
    obtain ⟨q,hq,qs⟩ := pair05Cut44_root base h
    contradiction
  · have base := zero_of_dense_factor (s := s) (t := t) (second := true)
        (f := pair05Cut45Base) (p := [113,339,170]) (by decide) z
    obtain ⟨q,hq,qs⟩ := pair05Cut45_root base h
    simp only [List.mem_singleton] at hq
    subst q
    exact pair05_match12 h qs z
  · have base := zero_of_dense_factor (s := s) (t := t) (second := true)
        (f := pair05Cut46Base) (p := [123,226,3,16]) (by decide) z
    obtain ⟨q,hq,qs⟩ := pair05Cut46_root base h
    contradiction
  · have base := zero_of_dense_factor (s := s) (t := t) (second := true)
        (f := pair05Cut47Base) (p := [187,1021,-482,1282,204]) (by decide) z
    obtain ⟨q,hq,qs⟩ := pair05Cut47_root base h
    simp only [List.mem_singleton] at hq
    subst q
    exact pair05_match34 h qs z
  · have base := zero_of_dense_factor (s := s) (t := t) (second := true)
        (f := pair05Cut48Base) (p := [197,-1653,68]) (by decide) z
    obtain ⟨q,hq,qs⟩ := pair05Cut48_root base h
    simp only [List.mem_singleton] at hq
    subst q
    exact pair05_match13 h qs z
  · norm_num [value] at z
    exfalso
    nlinarith [sq_nonneg (856*t+117)]
  · have base := zero_of_dense_factor (s := s) (t := t) (second := true)
        (f := pair05Cut49Base) (p := [1597,4791,1360]) (by decide) z
    obtain ⟨q,hq,qs⟩ := pair05Cut49_root base h
    simp only [List.mem_singleton] at hq
    subst q
    exact pair05_match15 h qs z
  · have base := zero_of_dense_factor (s := s) (t := t) (second := true)
        (f := pair05Cut50Base) (p := [3953,2217,-3914,381,35]) (by decide) z
    obtain ⟨q,hq,qs⟩ := pair05Cut50_root base h
    contradiction

theorem pair05_table_complete {S : Finset ℝ²} (gp : InGeneralPosition (S : Set ℝ²))
    (bad : Bad S) (ha : ∀ k, anchor k ∈ S) {x y u v : ℝ} (hp : xy x y ∈ S) (hq : xy u v ∈ S)
    (hna : ∀ k, anchor k ≠ xy x y) (hnb : ∀ k, anchor k ≠ xy u v) (hne : xy x y ≠ xy u v)
    (op : x*y ≠ 36) (oq : u*v ≠ 36) (sp : onSupport 0 x y) (sq : onSupport 5 u v) :
    ∃ s t, (supportChart 0 s).toPlane = xy x y ∧ (supportChart 5 t).toPlane = xy u v ∧ TwoRefMatch 0 5 s t := by
  obtain ⟨s,zp,ps⟩ := exists_supportChart 0 sp hna
  obtain ⟨t,zq,qt⟩ := exists_supportChart 5 sq hnb
  refine ⟨s,t,ps,qt,pair05_match ?_ ?_⟩
  · apply PairWindowCatalogue.hits_of_bad rational0And5_valid (rationalChart0S_eval s t) (rationalChart5T_eval s t) zp zq gp bad ha
    all_goals simpa only [ps,qt,xy_zero,xy_one]
  · simpa only [qt,xy_zero,xy_one] using oq

theorem pair05_table_count : (pairRefs.filter (fun r => r.1.support == 0 && r.2.support == 5)).length = 10 := by decide

theorem pair05_parallelogram {S : Finset ℝ²} (gp : InGeneralPosition (S : Set ℝ²))
    (bad : Bad S) (ha : ∀ k, anchor k ∈ S) {x y u v : ℝ} (hp : xy x y ∈ S) (hq : xy u v ∈ S)
    (hna : ∀ k, anchor k ≠ xy x y) (hnb : ∀ k, anchor k ≠ xy u v) (hne : xy x y ≠ xy u v)
    (op : x*y ≠ 36) (oq : u*v ≠ 36) (sp : onSupport 0 x y) (sq : onSupport 5 u v) :
    u = x+6 ∧ v = y-3 := by
  obtain ⟨s,t,ps,qt,matchRows⟩ := pair05_table_complete gp bad ha hp hq hna hnb hne op oq sp sq
  simpa only [ps,qt,xy_zero,xy_one] using pair05_refs_translate matchRows

end E827.FiveAnchor
