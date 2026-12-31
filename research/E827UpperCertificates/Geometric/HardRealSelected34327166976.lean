import HardUsed34327166976
import E827UpperPackedWindows

/-! Actual geometric interpretations for the constraints occurring in this chamber's certificate. -/
namespace E827Hard.M34327166976
set_option maxRecDepth 50000
set_option maxHeartbeats 5000000
private theorem four0124 {x : Fin 7 → ℝ} (matched : Matches x 34327166976) :
    L (realVars x) 0 + L (realVars x) 1 + L (realVars x) 2 + L (realVars x) 4 < 0 :=
  signLow matched 0 1 2 4 (by decide) (by decide) (by decide) (by decide)
private theorem four0134 {x : Fin 7 → ℝ} (matched : Matches x 34327166976) :
    L (realVars x) 0 + L (realVars x) 1 + L (realVars x) 3 + L (realVars x) 4 < 0 :=
  signLow matched 0 1 3 4 (by decide) (by decide) (by decide) (by decide)
private theorem four0136 {x : Fin 7 → ℝ} (matched : Matches x 34327166976) :
    L (realVars x) 0 + L (realVars x) 1 + L (realVars x) 3 + L (realVars x) 6 < 0 :=
  signLow matched 0 1 3 6 (by decide) (by decide) (by decide) (by decide)
private theorem four0145 {x : Fin 7 → ℝ} (matched : Matches x 34327166976) :
    L (realVars x) 0 + L (realVars x) 1 + L (realVars x) 4 + L (realVars x) 5 < 0 :=
  signLow matched 0 1 4 5 (by decide) (by decide) (by decide) (by decide)
private theorem four0156 {x : Fin 7 → ℝ} (matched : Matches x 34327166976) :
    L (realVars x) 0 + L (realVars x) 1 + L (realVars x) 5 + L (realVars x) 6 < 0 :=
  signLow matched 0 1 5 6 (by decide) (by decide) (by decide) (by decide)
private theorem four0234 {x : Fin 7 → ℝ} (matched : Matches x 34327166976) :
    L (realVars x) 0 + L (realVars x) 2 + L (realVars x) 3 + L (realVars x) 4 < 0 :=
  signLow matched 0 2 3 4 (by decide) (by decide) (by decide) (by decide)
private theorem four0235 {x : Fin 7 → ℝ} (matched : Matches x 34327166976) :
    L (realVars x) 0 + L (realVars x) 2 + L (realVars x) 3 + L (realVars x) 5 < 0 :=
  signLow matched 0 2 3 5 (by decide) (by decide) (by decide) (by decide)
private theorem four0245 {x : Fin 7 → ℝ} (matched : Matches x 34327166976) :
    L (realVars x) 0 + L (realVars x) 2 + L (realVars x) 4 + L (realVars x) 5 < 0 :=
  signLow matched 0 2 4 5 (by decide) (by decide) (by decide) (by decide)
private theorem four0256 {x : Fin 7 → ℝ} (matched : Matches x 34327166976) :
    L (realVars x) 0 + L (realVars x) 2 + L (realVars x) 5 + L (realVars x) 6 < 0 :=
  signLow matched 0 2 5 6 (by decide) (by decide) (by decide) (by decide)
private theorem four0345 {x : Fin 7 → ℝ} (matched : Matches x 34327166976) :
    0 < L (realVars x) 0 + L (realVars x) 3 + L (realVars x) 4 + L (realVars x) 5 :=
  signHigh matched 0 3 4 5 (by decide) (by decide) (by decide) (by decide)
private theorem four1234 {x : Fin 7 → ℝ} (matched : Matches x 34327166976) :
    L (realVars x) 1 + L (realVars x) 2 + L (realVars x) 3 + L (realVars x) 4 < 0 :=
  signLow matched 1 2 3 4 (by decide) (by decide) (by decide) (by decide)
private theorem four1235 {x : Fin 7 → ℝ} (matched : Matches x 34327166976) :
    L (realVars x) 1 + L (realVars x) 2 + L (realVars x) 3 + L (realVars x) 5 < 0 :=
  signLow matched 1 2 3 5 (by decide) (by decide) (by decide) (by decide)
private theorem four1245 {x : Fin 7 → ℝ} (matched : Matches x 34327166976) :
    L (realVars x) 1 + L (realVars x) 2 + L (realVars x) 4 + L (realVars x) 5 < 0 :=
  signLow matched 1 2 4 5 (by decide) (by decide) (by decide) (by decide)
private theorem four1246 {x : Fin 7 → ℝ} (matched : Matches x 34327166976) :
    L (realVars x) 1 + L (realVars x) 2 + L (realVars x) 4 + L (realVars x) 6 < 0 :=
  signLow matched 1 2 4 6 (by decide) (by decide) (by decide) (by decide)
private theorem four1256 {x : Fin 7 → ℝ} (matched : Matches x 34327166976) :
    0 < L (realVars x) 1 + L (realVars x) 2 + L (realVars x) 5 + L (realVars x) 6 :=
  signHigh matched 1 2 5 6 (by decide) (by decide) (by decide) (by decide)
theorem real_selected_inputs (x : Fin 7 → ℝ) (hp : ∀ i, 0 < x i) (ord : StrictMono x)
    (matched : Matches x 34327166976) (ng : ¬Good x) :
    ∀ i : Fin 74, Input (realVars x) (used i)
  | ⟨0, _⟩ => by
    apply geoSwap_negative x hp ord 4 5 0 0 (by decide)
    linarith only [four0145 matched, geoInc x hp ord (show (0 : Fin 7) < 1 by decide)]
  | ⟨1, _⟩ => by
    apply geoSwap_negative x hp ord 3 4 0 1 (by decide)
    linarith only [four0134 matched]
  | ⟨2, _⟩ => by
    apply geoSwap_negative x hp ord 3 4 0 2 (by decide)
    linarith only [four0234 matched]
  | ⟨3, _⟩ => by
    apply geoSwap_negative x hp ord 3 5 0 2 (by decide)
    linarith only [four0235 matched]
  | ⟨4, _⟩ => by
    apply geoSwap_negative x hp ord 4 5 0 2 (by decide)
    linarith only [four0245 matched]
  | ⟨5, _⟩ => by
    apply geoSwap_negative x hp ord 5 6 0 2 (by decide)
    linarith only [four0256 matched]
  | ⟨6, _⟩ => by
    apply (geoSwap x hp ord 4 5 0 3 (by decide)).1.mpr
    linarith only [four0345 matched]
  | ⟨7, _⟩ => by
    apply (geoSwap x hp ord 4 6 0 3 (by decide)).1.mpr
    linarith only [four0345 matched, geoInc x hp ord (show (5 : Fin 7) < 6 by decide)]
  | ⟨8, _⟩ => by
    apply (geoSwap x hp ord 5 6 0 3 (by decide)).1.mpr
    linarith only [four0345 matched, geoInc x hp ord (show (4 : Fin 7) < 5 by decide), geoInc x hp ord (show (5 : Fin 7) < 6 by decide)]
  | ⟨9, _⟩ => by
    apply geoSwap_negative x hp ord 0 1 0 4 (by decide)
    linarith only [four0124 matched, geoInc x hp ord (show (0 : Fin 7) < 1 by decide), geoInc x hp ord (show (1 : Fin 7) < 2 by decide)]
  | ⟨10, _⟩ => by
    apply (geoSwap x hp ord 4 5 0 4 (by decide)).1.mpr
    linarith only [four0345 matched, geoInc x hp ord (show (3 : Fin 7) < 4 by decide)]
  | ⟨11, _⟩ => by
    apply geoSwap_negative x hp ord 1 6 0 5 (by decide)
    linarith only [four0156 matched]
  | ⟨12, _⟩ => by
    apply (geoSwap x hp ord 3 4 0 5 (by decide)).1.mpr
    linarith only [four0345 matched]
  | ⟨13, _⟩ => by
    apply (geoSwap x hp ord 3 5 0 5 (by decide)).1.mpr
    linarith only [four0345 matched, geoInc x hp ord (show (4 : Fin 7) < 5 by decide)]
  | ⟨14, _⟩ => by
    apply geoSwap_negative x hp ord 1 3 0 6 (by decide)
    linarith only [four0136 matched]
  | ⟨15, _⟩ => by
    apply geoSwap_negative x hp ord 2 5 0 6 (by decide)
    linarith only [four0256 matched]
  | ⟨16, _⟩ => by
    apply (geoSwap x hp ord 3 4 0 6 (by decide)).1.mpr
    linarith only [four0345 matched, geoInc x hp ord (show (5 : Fin 7) < 6 by decide)]
  | ⟨17, _⟩ => by
    apply geoSwap_negative x hp ord 3 4 1 2 (by decide)
    linarith only [four1234 matched]
  | ⟨18, _⟩ => by
    apply geoSwap_negative x hp ord 4 6 1 2 (by decide)
    linarith only [four1246 matched]
  | ⟨19, _⟩ => by
    apply (geoSwap x hp ord 5 6 1 2 (by decide)).1.mpr
    linarith only [four1256 matched]
  | ⟨20, _⟩ => by
    apply (geoSwap x hp ord 4 5 1 3 (by decide)).1.mpr
    linarith only [four0345 matched, geoInc x hp ord (show (0 : Fin 7) < 1 by decide)]
  | ⟨21, _⟩ => by
    apply geoSwap_negative x hp ord 2 5 1 4 (by decide)
    linarith only [four1245 matched]
  | ⟨22, _⟩ => by
    apply (geoSwap x hp ord 2 6 1 5 (by decide)).1.mpr
    linarith only [four1256 matched]
  | ⟨23, _⟩ => by
    apply geoSwap_negative x hp ord 0 5 1 6 (by decide)
    linarith only [four0156 matched]
  | ⟨24, _⟩ => by
    apply geoSwap_negative x hp ord 2 4 1 6 (by decide)
    linarith only [four1246 matched]
  | ⟨25, _⟩ => by
    apply (geoSwap x hp ord 2 5 1 6 (by decide)).1.mpr
    linarith only [four1256 matched]
  | ⟨26, _⟩ => by
    apply geoSwap_negative x hp ord 1 2 3 5 (by decide)
    linarith only [four1235 matched]
  | ⟨27, _⟩ => by
    apply geoSwap_negative x hp ord 0 1 3 6 (by decide)
    linarith only [four0136 matched]
  | ⟨28, _⟩ => by
    apply (geoSwap x hp ord 0 3 4 5 (by decide)).1.mpr
    linarith only [four0345 matched]
  | ⟨29, _⟩ => by
    apply geoSwap_negative x hp ord 1 2 4 6 (by decide)
    linarith only [four1246 matched]
  | ⟨30, _⟩ => by
    apply geoSwap_negative x hp ord 0 2 5 6 (by decide)
    linarith only [four0256 matched]
  | ⟨31, _⟩ => by
    apply (geoSwap x hp ord 1 2 5 6 (by decide)).1.mpr
    linarith only [four1256 matched]
  | ⟨32, _⟩ => by
    exact geoMonge x hp ord 0 1 1 2 (by decide) (by decide)
  | ⟨33, _⟩ => by
    exact geoMonge x hp ord 0 1 2 3 (by decide) (by decide)
  | ⟨34, _⟩ => by
    exact geoMonge x hp ord 0 1 3 4 (by decide) (by decide)
  | ⟨35, _⟩ => by
    exact geoMonge x hp ord 0 1 4 5 (by decide) (by decide)
  | ⟨36, _⟩ => by
    exact geoMonge x hp ord 1 2 1 2 (by decide) (by decide)
  | ⟨37, _⟩ => by
    exact geoMonge x hp ord 1 2 2 3 (by decide) (by decide)
  | ⟨38, _⟩ => by
    exact geoMonge x hp ord 1 2 3 4 (by decide) (by decide)
  | ⟨39, _⟩ => by
    exact geoMonge x hp ord 1 2 5 6 (by decide) (by decide)
  | ⟨40, _⟩ => by
    exact geoMonge x hp ord 3 4 3 4 (by decide) (by decide)
  | ⟨41, _⟩ => by
    exact geoMonge x hp ord 3 4 4 5 (by decide) (by decide)
  | ⟨42, _⟩ => by
    exact geoMonge x hp ord 3 4 5 6 (by decide) (by decide)
  | ⟨43, _⟩ => by
    exact geoMonge x hp ord 4 5 4 5 (by decide) (by decide)
  | ⟨44, _⟩ => by
    exact geoMonge x hp ord 4 5 5 6 (by decide) (by decide)
  | ⟨45, _⟩ => by
    exact geoInc x hp ord (show (1 : Fin 7) < 2 by decide)
  | ⟨46, _⟩ => by
    exact geoInc x hp ord (show (5 : Fin 7) < 6 by decide)
  | ⟨47, _⟩ => by
    exact four0256 matched
  | ⟨48, _⟩ => by
    exact four0345 matched
  | ⟨49, _⟩ => by
    exact four1246 matched
  | ⟨50, _⟩ => by
    exact four1256 matched
  | ⟨51, _⟩ => by
    exact (geoSwap x hp ord 0 3 4 4 (by decide)).1
  | ⟨52, _⟩ => by
    exact (geoSwap x hp ord 1 2 5 5 (by decide)).1
  | ⟨53, _⟩ => by
    exact (geoSwap x hp ord 1 2 5 5 (by decide)).2
  | ⟨54, _⟩ => by
    exact (geoSwap x hp ord 2 3 4 4 (by decide)).1
  | ⟨55, _⟩ => by
    exact (geoSwap x hp ord 2 5 1 5 (by decide)).1
  | ⟨56, _⟩ => by
    exact (geoSwap x hp ord 2 5 1 5 (by decide)).2
  | ⟨57, _⟩ => by
    exact (geoSwap x hp ord 3 4 0 4 (by decide)).1
  | ⟨58, _⟩ => by
    exact (geoSwap x hp ord 3 4 2 4 (by decide)).1
  | ⟨59, _⟩ => by
    exact (geoSwap x hp ord 4 5 2 2 (by decide)).1
  | ⟨60, _⟩ => by
    exact (geoSwap x hp ord 4 5 2 2 (by decide)).2
  | ⟨61, _⟩ => by
    exact packed_window x hp ord matched ng ![0, 1, 2, 3, 4] (Fin.strictMono_iff_lt_succ.mpr (by decide))
  | ⟨62, _⟩ => by
    exact packed_window x hp ord matched ng ![0, 1, 2, 3, 5] (Fin.strictMono_iff_lt_succ.mpr (by decide))
  | ⟨63, _⟩ => by
    exact packed_window x hp ord matched ng ![0, 1, 2, 3, 6] (Fin.strictMono_iff_lt_succ.mpr (by decide))
  | ⟨64, _⟩ => by
    exact packed_window x hp ord matched ng ![0, 1, 2, 4, 5] (Fin.strictMono_iff_lt_succ.mpr (by decide))
  | ⟨65, _⟩ => by
    exact packed_window x hp ord matched ng ![0, 1, 2, 5, 6] (Fin.strictMono_iff_lt_succ.mpr (by decide))
  | ⟨66, _⟩ => by
    exact packed_window x hp ord matched ng ![0, 1, 3, 4, 5] (Fin.strictMono_iff_lt_succ.mpr (by decide))
  | ⟨67, _⟩ => by
    exact packed_window x hp ord matched ng ![0, 1, 3, 4, 6] (Fin.strictMono_iff_lt_succ.mpr (by decide))
  | ⟨68, _⟩ => by
    exact packed_window x hp ord matched ng ![0, 2, 3, 4, 5] (Fin.strictMono_iff_lt_succ.mpr (by decide))
  | ⟨69, _⟩ => by
    exact packed_window x hp ord matched ng ![0, 2, 3, 4, 6] (Fin.strictMono_iff_lt_succ.mpr (by decide))
  | ⟨70, _⟩ => by
    exact packed_window x hp ord matched ng ![0, 2, 3, 5, 6] (Fin.strictMono_iff_lt_succ.mpr (by decide))
  | ⟨71, _⟩ => by
    exact packed_window x hp ord matched ng ![0, 3, 4, 5, 6] (Fin.strictMono_iff_lt_succ.mpr (by decide))
  | ⟨72, _⟩ => by
    exact packed_window x hp ord matched ng ![1, 3, 4, 5, 6] (Fin.strictMono_iff_lt_succ.mpr (by decide))
  | ⟨73, _⟩ => by
    exact packed_window x hp ord matched ng ![2, 3, 4, 5, 6] (Fin.strictMono_iff_lt_succ.mpr (by decide))
  | ⟨_ + 74, h⟩ => by omega
end E827Hard.M34327166976
