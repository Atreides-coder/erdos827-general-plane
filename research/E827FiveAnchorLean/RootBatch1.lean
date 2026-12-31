module

public import E827FiveAnchorLean.RootIsolation

@[expose] public section

namespace E827.FiveAnchor.Certificate.Dense

set_option maxHeartbeats 0
set_option maxRecDepth 8192

def rootBatch1 : List (Coeffs × Cover) := [
  ([-2021,-1312,3483],⟨256,-512,[⟨-154,false⟩,⟨-151,true⟩,⟨248,false⟩,⟨251,true⟩,⟨512,false⟩]⟩),
  ([-1457,-758,187],⟨256,-768,[⟨-366,false⟩,⟨-363,true⟩,⟨1400,false⟩,⟨1403,true⟩,⟨1792,false⟩]⟩),
  ([-1313,2368,913],⟨256,-1280,[⟨-786,false⟩,⟨-783,true⟩,⟨119,false⟩,⟨122,true⟩,⟨512,false⟩]⟩),
  ([-149,-1569,34],⟨256,-512,[⟨-26,false⟩,⟨-23,true⟩,⟨11836,false⟩,⟨11839,true⟩,⟨12288,false⟩]⟩),
  ([113,339,170],⟨256,-768,[⟨-404,false⟩,⟨-401,true⟩,⟨-110,false⟩,⟨-107,true⟩,⟨256,false⟩]⟩),
  ([197,-1653,68],⟨256,-256,[⟨29,false⟩,⟨32,true⟩,⟨6191,false⟩,⟨6194,true⟩,⟨6656,false⟩]⟩),
  ([707,-17252,8343],⟨256,-256,[⟨9,false⟩,⟨12,true⟩,⟨517,false⟩,⟨520,true⟩,⟨1024,false⟩]⟩),
  ([1597,4791,1360],⟨256,-1280,[⟨-808,false⟩,⟨-805,true⟩,⟨-97,false⟩,⟨-94,true⟩,⟨256,false⟩]⟩)]

theorem rootBatch1_checked : rootBatch1.all (fun row => row.2.check row.1) = true := by
  decide

end E827.FiveAnchor.Certificate.Dense
