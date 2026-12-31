import HardUsed34343976960
import E827UpperPackedWindows

/-! Actual geometric interpretations for the constraints occurring in this chamber's certificate. -/
namespace E827Hard.M34343976960
set_option maxRecDepth 50000
set_option maxHeartbeats 5000000
private theorem four0156 {x : Fin 7 → ℝ} (matched : Matches x 34343976960) :
    L (realVars x) 0 + L (realVars x) 1 + L (realVars x) 5 + L (realVars x) 6 < 0 :=
  signLow matched 0 1 5 6 (by decide) (by decide) (by decide) (by decide)
private theorem four0246 {x : Fin 7 → ℝ} (matched : Matches x 34343976960) :
    L (realVars x) 0 + L (realVars x) 2 + L (realVars x) 4 + L (realVars x) 6 < 0 :=
  signLow matched 0 2 4 6 (by decide) (by decide) (by decide) (by decide)
private theorem four0256 {x : Fin 7 → ℝ} (matched : Matches x 34343976960) :
    0 < L (realVars x) 0 + L (realVars x) 2 + L (realVars x) 5 + L (realVars x) 6 :=
  signHigh matched 0 2 5 6 (by decide) (by decide) (by decide) (by decide)
private theorem four0345 {x : Fin 7 → ℝ} (matched : Matches x 34343976960) :
    0 < L (realVars x) 0 + L (realVars x) 3 + L (realVars x) 4 + L (realVars x) 5 :=
  signHigh matched 0 3 4 5 (by decide) (by decide) (by decide) (by decide)
private theorem four1236 {x : Fin 7 → ℝ} (matched : Matches x 34343976960) :
    L (realVars x) 1 + L (realVars x) 2 + L (realVars x) 3 + L (realVars x) 6 < 0 :=
  signLow matched 1 2 3 6 (by decide) (by decide) (by decide) (by decide)
private theorem four1245 {x : Fin 7 → ℝ} (matched : Matches x 34343976960) :
    L (realVars x) 1 + L (realVars x) 2 + L (realVars x) 4 + L (realVars x) 5 < 0 :=
  signLow matched 1 2 4 5 (by decide) (by decide) (by decide) (by decide)
private theorem four1246 {x : Fin 7 → ℝ} (matched : Matches x 34343976960) :
    0 < L (realVars x) 1 + L (realVars x) 2 + L (realVars x) 4 + L (realVars x) 6 :=
  signHigh matched 1 2 4 6 (by decide) (by decide) (by decide) (by decide)
theorem real_selected_inputs (x : Fin 7 → ℝ) (hp : ∀ i, 0 < x i) (ord : StrictMono x)
    (matched : Matches x 34343976960) (ng : ¬Good x) :
    ∀ i : Fin 48, Input (realVars x) (used i)
  | ⟨0, _⟩ => by
    apply geoSwap_negative x hp ord 5 6 0 1 (by decide)
    linarith only [four0156 matched]
  | ⟨1, _⟩ => by
    apply geoSwap_negative x hp ord 4 6 0 2 (by decide)
    linarith only [four0246 matched]
  | ⟨2, _⟩ => by
    apply (geoSwap x hp ord 5 6 0 2 (by decide)).1.mpr
    linarith only [four0256 matched]
  | ⟨3, _⟩ => by
    apply (geoSwap x hp ord 4 5 0 3 (by decide)).1.mpr
    linarith only [four0345 matched]
  | ⟨4, _⟩ => by
    apply (geoSwap x hp ord 4 5 0 4 (by decide)).1.mpr
    linarith only [four0345 matched, geoInc x hp ord (show (3 : Fin 7) < 4 by decide)]
  | ⟨5, _⟩ => by
    apply (geoSwap x hp ord 2 6 0 5 (by decide)).1.mpr
    linarith only [four0256 matched]
  | ⟨6, _⟩ => by
    apply (geoSwap x hp ord 3 4 0 5 (by decide)).1.mpr
    linarith only [four0345 matched]
  | ⟨7, _⟩ => by
    apply geoSwap_negative x hp ord 1 5 0 6 (by decide)
    linarith only [four0156 matched]
  | ⟨8, _⟩ => by
    apply geoSwap_negative x hp ord 2 4 0 6 (by decide)
    linarith only [four0246 matched]
  | ⟨9, _⟩ => by
    apply (geoSwap x hp ord 2 5 0 6 (by decide)).1.mpr
    linarith only [four0256 matched]
  | ⟨10, _⟩ => by
    apply geoSwap_negative x hp ord 3 6 1 2 (by decide)
    linarith only [four1236 matched]
  | ⟨11, _⟩ => by
    apply geoSwap_negative x hp ord 4 5 1 2 (by decide)
    linarith only [four1245 matched]
  | ⟨12, _⟩ => by
    apply (geoSwap x hp ord 4 6 1 2 (by decide)).1.mpr
    linarith only [four1246 matched]
  | ⟨13, _⟩ => by
    apply geoSwap_negative x hp ord 2 4 1 5 (by decide)
    linarith only [four1245 matched]
  | ⟨14, _⟩ => by
    apply (geoSwap x hp ord 2 4 1 6 (by decide)).1.mpr
    linarith only [four1246 matched]
  | ⟨15, _⟩ => by
    apply geoSwap_negative x hp ord 1 2 3 6 (by decide)
    linarith only [four1236 matched]
  | ⟨16, _⟩ => by
    apply (geoSwap x hp ord 0 3 4 5 (by decide)).1.mpr
    linarith only [four0345 matched]
  | ⟨17, _⟩ => by
    apply geoSwap_negative x hp ord 1 2 4 5 (by decide)
    linarith only [four1245 matched]
  | ⟨18, _⟩ => by
    apply geoSwap_negative x hp ord 0 2 4 6 (by decide)
    linarith only [four0246 matched]
  | ⟨19, _⟩ => by
    apply (geoSwap x hp ord 1 2 4 6 (by decide)).1.mpr
    linarith only [four1246 matched]
  | ⟨20, _⟩ => by
    apply geoSwap_negative x hp ord 0 1 5 6 (by decide)
    linarith only [four0156 matched]
  | ⟨21, _⟩ => by
    apply (geoSwap x hp ord 0 2 5 6 (by decide)).1.mpr
    linarith only [four0256 matched]
  | ⟨22, _⟩ => by
    exact geoMonge x hp ord 0 1 0 1 (by decide) (by decide)
  | ⟨23, _⟩ => by
    exact geoMonge x hp ord 0 1 1 2 (by decide) (by decide)
  | ⟨24, _⟩ => by
    exact geoMonge x hp ord 0 1 3 4 (by decide) (by decide)
  | ⟨25, _⟩ => by
    exact geoMonge x hp ord 0 1 4 5 (by decide) (by decide)
  | ⟨26, _⟩ => by
    exact geoMonge x hp ord 1 2 1 2 (by decide) (by decide)
  | ⟨27, _⟩ => by
    exact geoMonge x hp ord 1 2 2 3 (by decide) (by decide)
  | ⟨28, _⟩ => by
    exact geoMonge x hp ord 3 4 4 5 (by decide) (by decide)
  | ⟨29, _⟩ => by
    exact geoMonge x hp ord 4 5 4 5 (by decide) (by decide)
  | ⟨30, _⟩ => by
    exact geoMonge x hp ord 4 5 5 6 (by decide) (by decide)
  | ⟨31, _⟩ => by
    exact geoMonge x hp ord 5 6 5 6 (by decide) (by decide)
  | ⟨32, _⟩ => by
    exact four0156 matched
  | ⟨33, _⟩ => by
    exact four0246 matched
  | ⟨34, _⟩ => by
    exact four0256 matched
  | ⟨35, _⟩ => by
    exact four0345 matched
  | ⟨36, _⟩ => by
    exact four1236 matched
  | ⟨37, _⟩ => by
    exact four1246 matched
  | ⟨38, _⟩ => by
    exact (geoSwap x hp ord 0 1 6 6 (by decide)).1
  | ⟨39, _⟩ => by
    exact (geoSwap x hp ord 0 6 1 6 (by decide)).1
  | ⟨40, _⟩ => by
    exact (geoSwap x hp ord 2 3 2 4 (by decide)).1
  | ⟨41, _⟩ => by
    exact (geoSwap x hp ord 2 3 2 4 (by decide)).2
  | ⟨42, _⟩ => by
    exact (geoSwap x hp ord 3 4 2 2 (by decide)).1
  | ⟨43, _⟩ => by
    exact (geoSwap x hp ord 3 4 2 2 (by decide)).2
  | ⟨44, _⟩ => by
    exact packed_window x hp ord matched ng ![0, 1, 2, 4, 5] (Fin.strictMono_iff_lt_succ.mpr (by decide))
  | ⟨45, _⟩ => by
    exact packed_window x hp ord matched ng ![0, 1, 2, 4, 6] (Fin.strictMono_iff_lt_succ.mpr (by decide))
  | ⟨46, _⟩ => by
    exact packed_window x hp ord matched ng ![0, 1, 4, 5, 6] (Fin.strictMono_iff_lt_succ.mpr (by decide))
  | ⟨47, _⟩ => by
    exact packed_window x hp ord matched ng ![1, 2, 4, 5, 6] (Fin.strictMono_iff_lt_succ.mpr (by decide))
  | ⟨_ + 48, h⟩ => by omega
end E827Hard.M34343976960
