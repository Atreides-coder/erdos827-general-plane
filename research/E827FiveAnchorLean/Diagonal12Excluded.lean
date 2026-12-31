module

public import E827FiveAnchorLean.Diagonal12Cut0
public import E827FiveAnchorLean.Diagonal12Cut1
public import E827FiveAnchorLean.Diagonal12Cut2
public import E827FiveAnchorLean.Diagonal12Cut3
public import E827FiveAnchorLean.Diagonal12Cut4
public import E827FiveAnchorLean.Diagonal12Cut5
public import E827FiveAnchorLean.Diagonal12Cut6
public import E827FiveAnchorLean.Diagonal12Cut7
public import E827FiveAnchorLean.Diagonal12Cut8
public import E827FiveAnchorLean.Diagonal12Cut9
public import E827FiveAnchorLean.Diagonal12Cut10
public import E827FiveAnchorLean.Diagonal12Cut11
public import E827FiveAnchorLean.Diagonal12Cut12
public import E827FiveAnchorLean.Diagonal12Cut13
public import E827FiveAnchorLean.Diagonal12Cut14
public import E827FiveAnchorLean.Diagonal12Cut15
public import E827FiveAnchorLean.Diagonal12Cut16
public import E827FiveAnchorLean.Diagonal12Cut17
public import E827FiveAnchorLean.Diagonal12Cut18
public import E827FiveAnchorLean.Diagonal12Cut19
public import E827FiveAnchorLean.Diagonal12Cut20
public import E827FiveAnchorLean.Diagonal12Cut21
public import E827FiveAnchorLean.Diagonal12Cut22
public import E827FiveAnchorLean.Diagonal12Cut23
public import E827FiveAnchorLean.Diagonal12Cut24
public import E827FiveAnchorLean.Diagonal12Cut25
public import E827FiveAnchorLean.Diagonal12Cut26
public import E827FiveAnchorLean.Diagonal12Cut27
public import E827FiveAnchorLean.Diagonal12Cut28
public import E827FiveAnchorLean.Diagonal12Cut29
public import E827FiveAnchorLean.Diagonal12Cut30
public import E827FiveAnchorLean.Diagonal12Cut31
public import E827FiveAnchorLean.Diagonal12Cut32
public import E827FiveAnchorLean.Diagonal12Cut33
public import E827FiveAnchorLean.Diagonal12Cut34
public import E827FiveAnchorLean.Diagonal12Cut35
public import E827FiveAnchorLean.Diagonal12Cut36
public import E827FiveAnchorLean.Diagonal12Cut37
public import E827FiveAnchorLean.Diagonal12Cut38
public import E827FiveAnchorLean.Diagonal12Cut39
public import E827FiveAnchorLean.Diagonal12Cut40
public import E827FiveAnchorLean.Diagonal12Cut41
public import E827FiveAnchorLean.Diagonal12Cut42
public import E827FiveAnchorLean.Diagonal12Cut43
public import E827FiveAnchorLean.Diagonal12Cut44
public import E827FiveAnchorLean.Diagonal12Cut45
public import E827FiveAnchorLean.Diagonal12Cut46
public import E827FiveAnchorLean.Diagonal12Cut47
public import E827FiveAnchorLean.DiagonalElimination

@[expose] public section

open EuclideanGeometry
open scoped EuclideanGeometry
namespace E827.FiveAnchor
open Certificate Certificate.Dense
set_option maxHeartbeats 0
set_option maxRecDepth 65536

def diagonal12LineFactors : List Coeffs := [[-174,11],[-168,17],[-36,1],[-24,1],[-6,1],[1,1],[4,1],[6,1],[16,1],[21,1],[317952,-79380,12036,-1295,37]]

theorem diagonal12_line_candidates {s t : ℝ} (h : diagonal12Family.hits s t) : HasRoot t diagonal12LineFactors := by
  obtain ⟨f,hf,hz⟩ := h diagonal12Window6 (by simp [diagonal12Family,diagonal12Windows])
  have keys : diagonal12Window6.candidates diagonal12Guards = [diag12Cut0Base,diag12Cut1Base,diag12Cut2Base,diag12Cut3Base,diag12Cut4Base,diag12Cut5Base,diag12Cut6Base,diag12Cut7Base,diag12Cut8Base,diag12Cut9Base,diag12Cut10Base,diag12Cut11Base,diag12Cut12Base,diag12Cut13Base,diag12Cut14Base,diag12Cut15Base,diag12Cut16Base,diag12Cut17Base,diag12Cut18Base,diag12Cut19Base,diag12Cut20Base,diag12Cut21Base,diag12Cut22Base,diag12Cut23Base,diag12Cut24Base,diag12Cut25Base,diag12Cut26Base,diag12Cut27Base,diag12Cut28Base,diag12Cut29Base,diag12Cut30Base,diag12Cut31Base,diag12Cut32Base,diag12Cut33Base,diag12Cut34Base,diag12Cut35Base,diag12Cut36Base,diag12Cut37Base,diag12Cut38Base] := by decide
  change f ∈ diagonal12Window6.candidates diagonal12Guards at hf
  rw [keys] at hf
  simp only [List.mem_cons,List.not_mem_nil,or_false] at hf
  have inc {ps : List Coeffs} (z : HasRoot t ps) (ok : ps.all (fun p => diagonal12LineFactors.contains p) = true) : HasRoot t diagonal12LineFactors := by
    obtain ⟨p,hp,zp⟩ := z
    exact ⟨p,by simpa using List.all_eq_true.mp ok p hp,zp⟩
  rcases hf with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
  · exact inc (diag12Cut0_root hz h) (by decide)
  · exact inc (diag12Cut1_root hz h) (by decide)
  · exact inc (diag12Cut2_root hz h) (by decide)
  · exact inc (diag12Cut3_root hz h) (by decide)
  · exact inc (diag12Cut4_root hz h) (by decide)
  · exact inc (diag12Cut5_root hz h) (by decide)
  · exact inc (diag12Cut6_root hz h) (by decide)
  · exact inc (diag12Cut7_root hz h) (by decide)
  · exact inc (diag12Cut8_root hz h) (by decide)
  · exact inc (diag12Cut9_root hz h) (by decide)
  · exact inc (diag12Cut10_root hz h) (by decide)
  · exact inc (diag12Cut11_root hz h) (by decide)
  · exact inc (diag12Cut12_root hz h) (by decide)
  · exact inc (diag12Cut13_root hz h) (by decide)
  · exact inc (diag12Cut14_root hz h) (by decide)
  · exact inc (diag12Cut15_root hz h) (by decide)
  · exact inc (diag12Cut16_root hz h) (by decide)
  · exact inc (diag12Cut17_root hz h) (by decide)
  · exact inc (diag12Cut18_root hz h) (by decide)
  · exact inc (diag12Cut19_root hz h) (by decide)
  · exact inc (diag12Cut20_root hz h) (by decide)
  · exact inc (diag12Cut21_root hz h) (by decide)
  · exact inc (diag12Cut22_root hz h) (by decide)
  · exact inc (diag12Cut23_root hz h) (by decide)
  · exact inc (diag12Cut24_root hz h) (by decide)
  · exact inc (diag12Cut25_root hz h) (by decide)
  · exact inc (diag12Cut26_root hz h) (by decide)
  · exact inc (diag12Cut27_root hz h) (by decide)
  · exact inc (diag12Cut28_root hz h) (by decide)
  · exact inc (diag12Cut29_root hz h) (by decide)
  · exact inc (diag12Cut30_root hz h) (by decide)
  · exact inc (diag12Cut31_root hz h) (by decide)
  · exact inc (diag12Cut32_root hz h) (by decide)
  · exact inc (diag12Cut33_root hz h) (by decide)
  · exact inc (diag12Cut34_root hz h) (by decide)
  · exact inc (diag12Cut35_root hz h) (by decide)
  · exact inc (diag12Cut36_root hz h) (by decide)
  · exact inc (diag12Cut37_root hz h) (by decide)
  · exact inc (diag12Cut38_root hz h) (by decide)

theorem diagonal12_degenerate {s t : ℝ} (h : diagonal12Family.hits s t) : diagonalDegeneracy 12 s t := by
  obtain ⟨p,hp,z⟩ := diagonal12_line_candidates h
  simp only [diagonal12LineFactors,List.mem_cons,List.not_mem_nil,or_false] at hp
  rcases hp with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
  · have base := zero_of_dense_factor (s := s) (t := t) (second := true)
        (f := diag12Cut39Base) (p := [-174,11]) (by decide) z
    obtain ⟨q,hq,qs⟩ := diag12Cut39_root base h
    contradiction
  · have base := zero_of_dense_factor (s := s) (t := t) (second := true)
        (f := diag12Cut40Base) (p := [-168,17]) (by decide) z
    obtain ⟨q,hq,qs⟩ := diag12Cut40_root base h
    contradiction
  · have base := zero_of_dense_factor (s := s) (t := t) (second := true)
        (f := diag12Cut41Base) (p := [-36,1]) (by decide) z
    obtain ⟨q,hq,qs⟩ := diag12Cut41_root base h
    contradiction
  · have base := zero_of_dense_factor (s := s) (t := t) (second := true)
        (f := diag12Cut42Base) (p := [-24,1]) (by decide) z
    obtain ⟨q,hq,qs⟩ := diag12Cut42_root base h
    simp only [List.mem_singleton] at hq
    subst q
    right; right
    norm_num [value] at qs z
    obtain rfl : s = 1/3 := by linarith
    obtain rfl : t = 24 := by linarith
    exact circle12_at_one_third
  · left
    norm_num [value] at z
    obtain rfl : t = 6 := by linarith
    norm_num
  · have base := zero_of_dense_factor (s := s) (t := t) (second := true)
        (f := diag12Cut43Base) (p := [1,1]) (by decide) z
    obtain ⟨q,hq,qs⟩ := diag12Cut43_root base h
    contradiction
  · have base := zero_of_dense_factor (s := s) (t := t) (second := true)
        (f := diag12Cut44Base) (p := [4,1]) (by decide) z
    obtain ⟨q,hq,qs⟩ := diag12Cut44_root base h
    contradiction
  · left
    norm_num [value] at z
    obtain rfl : t = -6 := by linarith
    norm_num
  · have base := zero_of_dense_factor (s := s) (t := t) (second := true)
        (f := diag12Cut45Base) (p := [16,1]) (by decide) z
    obtain ⟨q,hq,qs⟩ := diag12Cut45_root base h
    contradiction
  · have base := zero_of_dense_factor (s := s) (t := t) (second := true)
        (f := diag12Cut46Base) (p := [21,1]) (by decide) z
    obtain ⟨q,hq,qs⟩ := diag12Cut46_root base h
    contradiction
  · have base := zero_of_dense_factor (s := s) (t := t) (second := true)
        (f := diag12Cut47Base) (p := [317952,-79380,12036,-1295,37]) (by decide) z
    obtain ⟨q,hq,qs⟩ := diag12Cut47_root base h
    contradiction

theorem diagonal12_pair_impossible {S : Finset ℝ²} (gp : InGeneralPosition (S : Set ℝ²))
    (bad : Bad S) (ha : ∀ j, anchor j ∈ S) {x y u v : ℝ} (hp : xy x y ∈ S) (hq : xy u v ∈ S)
    (hna : ∀ j, anchor j ≠ xy x y) (hnb : ∀ j, anchor j ≠ xy u v) (hne : xy x y ≠ xy u v)
    (op : x*y ≠ 36) (oq : u*v ≠ 36) (sp : onSupport 12 x y) (sq : onSupport 17 u v) : False :=
  no_diagonal_pair_of_degeneracy diagonal12_valid diagonal12_eval diagonal12_degenerate
    gp bad ha hp hq hna hnb hne op oq sp sq

end E827.FiveAnchor
