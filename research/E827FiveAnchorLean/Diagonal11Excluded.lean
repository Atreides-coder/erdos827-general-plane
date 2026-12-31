module

public import E827FiveAnchorLean.Diagonal11Cut0
public import E827FiveAnchorLean.Diagonal11Cut1
public import E827FiveAnchorLean.Diagonal11Cut2
public import E827FiveAnchorLean.Diagonal11Cut3
public import E827FiveAnchorLean.Diagonal11Cut4
public import E827FiveAnchorLean.Diagonal11Cut5
public import E827FiveAnchorLean.Diagonal11Cut6
public import E827FiveAnchorLean.Diagonal11Cut7
public import E827FiveAnchorLean.Diagonal11Cut8
public import E827FiveAnchorLean.Diagonal11Cut9
public import E827FiveAnchorLean.Diagonal11Cut10
public import E827FiveAnchorLean.Diagonal11Cut11
public import E827FiveAnchorLean.Diagonal11Cut12
public import E827FiveAnchorLean.Diagonal11Cut13
public import E827FiveAnchorLean.Diagonal11Cut14
public import E827FiveAnchorLean.Diagonal11Cut15
public import E827FiveAnchorLean.Diagonal11Cut16
public import E827FiveAnchorLean.Diagonal11Cut17
public import E827FiveAnchorLean.Diagonal11Cut18
public import E827FiveAnchorLean.Diagonal11Cut19
public import E827FiveAnchorLean.Diagonal11Cut20
public import E827FiveAnchorLean.Diagonal11Cut21
public import E827FiveAnchorLean.Diagonal11Cut22
public import E827FiveAnchorLean.Diagonal11Cut23
public import E827FiveAnchorLean.Diagonal11Cut24
public import E827FiveAnchorLean.Diagonal11Cut25
public import E827FiveAnchorLean.Diagonal11Cut26
public import E827FiveAnchorLean.Diagonal11Cut27
public import E827FiveAnchorLean.Diagonal11Cut28
public import E827FiveAnchorLean.Diagonal11Cut29
public import E827FiveAnchorLean.Diagonal11Cut30
public import E827FiveAnchorLean.Diagonal11Cut31
public import E827FiveAnchorLean.Diagonal11Cut32
public import E827FiveAnchorLean.Diagonal11Cut33
public import E827FiveAnchorLean.Diagonal11Cut34
public import E827FiveAnchorLean.Diagonal11Cut35
public import E827FiveAnchorLean.Diagonal11Cut36
public import E827FiveAnchorLean.Diagonal11Cut37
public import E827FiveAnchorLean.Diagonal11Cut38
public import E827FiveAnchorLean.Diagonal11Cut39
public import E827FiveAnchorLean.Diagonal11Cut40
public import E827FiveAnchorLean.Diagonal11Cut41
public import E827FiveAnchorLean.Diagonal11Cut42
public import E827FiveAnchorLean.Diagonal11Cut43
public import E827FiveAnchorLean.Diagonal11Cut44
public import E827FiveAnchorLean.Diagonal11Cut45
public import E827FiveAnchorLean.Diagonal11Cut46
public import E827FiveAnchorLean.Diagonal11Cut47
public import E827FiveAnchorLean.Diagonal11Cut48
public import E827FiveAnchorLean.DiagonalElimination

@[expose] public section

open EuclideanGeometry
open scoped EuclideanGeometry
namespace E827.FiveAnchor
open Certificate Certificate.Dense
set_option maxHeartbeats 0
set_option maxRecDepth 65536

def diagonal11LineFactors : List Coeffs := [[-87,17],[-36,1],[-16,1],[-9,1],[-6,1],[-1,1],[6,1],[9,1],[11,1],[21,1],[162,13],[458352,-24660,-6264,185,37]]

theorem diagonal11_line_candidates {s t : ℝ} (h : diagonal11Family.hits s t) : HasRoot t diagonal11LineFactors := by
  obtain ⟨f,hf,hz⟩ := h diagonal11Window7 (by simp [diagonal11Family,diagonal11Windows])
  have keys : diagonal11Window7.candidates diagonal11Guards = [diag11Cut0Base,diag11Cut1Base,diag11Cut2Base,diag11Cut3Base,diag11Cut4Base,diag11Cut5Base,diag11Cut6Base,diag11Cut7Base,diag11Cut8Base,diag11Cut9Base,diag11Cut10Base,diag11Cut11Base,diag11Cut12Base,diag11Cut13Base,diag11Cut14Base,diag11Cut15Base,diag11Cut16Base,diag11Cut17Base,diag11Cut18Base,diag11Cut19Base,diag11Cut20Base,diag11Cut21Base,diag11Cut22Base,diag11Cut23Base,diag11Cut24Base,diag11Cut25Base,diag11Cut26Base,diag11Cut27Base,diag11Cut28Base,diag11Cut29Base,diag11Cut30Base,diag11Cut31Base,diag11Cut32Base,diag11Cut33Base,diag11Cut34Base,diag11Cut35Base,diag11Cut36Base,diag11Cut37Base,diag11Cut38Base] := by decide
  change f ∈ diagonal11Window7.candidates diagonal11Guards at hf
  rw [keys] at hf
  simp only [List.mem_cons,List.not_mem_nil,or_false] at hf
  have inc {ps : List Coeffs} (z : HasRoot t ps) (ok : ps.all (fun p => diagonal11LineFactors.contains p) = true) : HasRoot t diagonal11LineFactors := by
    obtain ⟨p,hp,zp⟩ := z
    exact ⟨p,by simpa using List.all_eq_true.mp ok p hp,zp⟩
  rcases hf with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
  · exact inc (diag11Cut0_root hz h) (by decide)
  · exact inc (diag11Cut1_root hz h) (by decide)
  · exact inc (diag11Cut2_root hz h) (by decide)
  · exact inc (diag11Cut3_root hz h) (by decide)
  · exact inc (diag11Cut4_root hz h) (by decide)
  · exact inc (diag11Cut5_root hz h) (by decide)
  · exact inc (diag11Cut6_root hz h) (by decide)
  · exact inc (diag11Cut7_root hz h) (by decide)
  · exact inc (diag11Cut8_root hz h) (by decide)
  · exact inc (diag11Cut9_root hz h) (by decide)
  · exact inc (diag11Cut10_root hz h) (by decide)
  · exact inc (diag11Cut11_root hz h) (by decide)
  · exact inc (diag11Cut12_root hz h) (by decide)
  · exact inc (diag11Cut13_root hz h) (by decide)
  · exact inc (diag11Cut14_root hz h) (by decide)
  · exact inc (diag11Cut15_root hz h) (by decide)
  · exact inc (diag11Cut16_root hz h) (by decide)
  · exact inc (diag11Cut17_root hz h) (by decide)
  · exact inc (diag11Cut18_root hz h) (by decide)
  · exact inc (diag11Cut19_root hz h) (by decide)
  · exact inc (diag11Cut20_root hz h) (by decide)
  · exact inc (diag11Cut21_root hz h) (by decide)
  · exact inc (diag11Cut22_root hz h) (by decide)
  · exact inc (diag11Cut23_root hz h) (by decide)
  · exact inc (diag11Cut24_root hz h) (by decide)
  · exact inc (diag11Cut25_root hz h) (by decide)
  · exact inc (diag11Cut26_root hz h) (by decide)
  · exact inc (diag11Cut27_root hz h) (by decide)
  · exact inc (diag11Cut28_root hz h) (by decide)
  · exact inc (diag11Cut29_root hz h) (by decide)
  · exact inc (diag11Cut30_root hz h) (by decide)
  · exact inc (diag11Cut31_root hz h) (by decide)
  · exact inc (diag11Cut32_root hz h) (by decide)
  · exact inc (diag11Cut33_root hz h) (by decide)
  · exact inc (diag11Cut34_root hz h) (by decide)
  · exact inc (diag11Cut35_root hz h) (by decide)
  · exact inc (diag11Cut36_root hz h) (by decide)
  · exact inc (diag11Cut37_root hz h) (by decide)
  · exact inc (diag11Cut38_root hz h) (by decide)

theorem diagonal11_degenerate {s t : ℝ} (h : diagonal11Family.hits s t) : diagonalDegeneracy 11 s t := by
  obtain ⟨p,hp,z⟩ := diagonal11_line_candidates h
  simp only [diagonal11LineFactors,List.mem_cons,List.not_mem_nil,or_false] at hp
  rcases hp with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
  · have base := zero_of_dense_factor (s := s) (t := t) (second := true)
        (f := diag11Cut39Base) (p := [-87,17]) (by decide) z
    obtain ⟨q,hq,qs⟩ := diag11Cut39_root base h
    contradiction
  · have base := zero_of_dense_factor (s := s) (t := t) (second := true)
        (f := diag11Cut40Base) (p := [-36,1]) (by decide) z
    obtain ⟨q,hq,qs⟩ := diag11Cut40_root base h
    simp only [List.mem_singleton] at hq
    subst q
    right; left
    norm_num [value] at qs
    obtain rfl : s = 11/3 := by linarith
    exact circle11_at_eleven_thirds
  · have base := zero_of_dense_factor (s := s) (t := t) (second := true)
        (f := diag11Cut41Base) (p := [-16,1]) (by decide) z
    obtain ⟨q,hq,qs⟩ := diag11Cut41_root base h
    contradiction
  · have base := zero_of_dense_factor (s := s) (t := t) (second := true)
        (f := diag11Cut42Base) (p := [-9,1]) (by decide) z
    obtain ⟨q,hq,qs⟩ := diag11Cut42_root base h
    contradiction
  · left
    norm_num [value] at z
    obtain rfl : t = 6 := by linarith
    norm_num
  · have base := zero_of_dense_factor (s := s) (t := t) (second := true)
        (f := diag11Cut43Base) (p := [-1,1]) (by decide) z
    obtain ⟨q,hq,qs⟩ := diag11Cut43_root base h
    contradiction
  · left
    norm_num [value] at z
    obtain rfl : t = -6 := by linarith
    norm_num
  · have base := zero_of_dense_factor (s := s) (t := t) (second := true)
        (f := diag11Cut44Base) (p := [9,1]) (by decide) z
    obtain ⟨q,hq,qs⟩ := diag11Cut44_root base h
    simp only [List.mem_singleton] at hq
    subst q
    right; right
    norm_num [value] at qs z
    obtain rfl : s = 1/3 := by linarith
    obtain rfl : t = -9 := by linarith
    exact circle11_at_one_third
  · have base := zero_of_dense_factor (s := s) (t := t) (second := true)
        (f := diag11Cut45Base) (p := [11,1]) (by decide) z
    obtain ⟨q,hq,qs⟩ := diag11Cut45_root base h
    contradiction
  · have base := zero_of_dense_factor (s := s) (t := t) (second := true)
        (f := diag11Cut46Base) (p := [21,1]) (by decide) z
    obtain ⟨q,hq,qs⟩ := diag11Cut46_root base h
    contradiction
  · have base := zero_of_dense_factor (s := s) (t := t) (second := true)
        (f := diag11Cut47Base) (p := [162,13]) (by decide) z
    obtain ⟨q,hq,qs⟩ := diag11Cut47_root base h
    contradiction
  · have base := zero_of_dense_factor (s := s) (t := t) (second := true)
        (f := diag11Cut48Base) (p := [458352,-24660,-6264,185,37]) (by decide) z
    obtain ⟨q,hq,qs⟩ := diag11Cut48_root base h
    contradiction

theorem diagonal11_pair_impossible {S : Finset ℝ²} (gp : InGeneralPosition (S : Set ℝ²))
    (bad : Bad S) (ha : ∀ j, anchor j ∈ S) {x y u v : ℝ} (hp : xy x y ∈ S) (hq : xy u v ∈ S)
    (hna : ∀ j, anchor j ≠ xy x y) (hnb : ∀ j, anchor j ≠ xy u v) (hne : xy x y ≠ xy u v)
    (op : x*y ≠ 36) (oq : u*v ≠ 36) (sp : onSupport 11 x y) (sq : onSupport 17 u v) : False :=
  no_diagonal_pair_of_degeneracy diagonal11_valid diagonal11_eval diagonal11_degenerate
    gp bad ha hp hq hna hnb hne op oq sp sq

end E827.FiveAnchor
