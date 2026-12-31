module

public import E827FiveAnchorLean.RootIsolation

@[expose] public section

namespace E827.FiveAnchor.Certificate.Dense

set_option maxHeartbeats 0
set_option maxRecDepth 8192

def rootBatch2 : List (Coeffs × Cover) := [
  ([2447,-1186,104],⟨256,256,[⟨691,false⟩,⟨694,true⟩,⟨2225,false⟩,⟨2228,true⟩,⟨2560,false⟩]⟩),
  ([-4771,-18427,-54617,3895],⟨256,-256,[⟨-134,false⟩,⟨-11,false⟩,⟨235,false⟩,⟨726,false⟩,⟨1709,false⟩,⟨3674,false⟩,⟨3677,true⟩,⟨4096,false⟩]⟩),
  ([-3409,-3433,3181,397],⟨256,-2560,[⟨-2274,false⟩,⟨-2271,true⟩,⟨-166,false⟩,⟨-163,true⟩,⟨384,false⟩,⟨387,true⟩,⟨768,false⟩]⟩),
  ([-1234,-18205,-13892,451],⟨256,-768,[⟨-306,false⟩,⟨-303,true⟩,⟨-20,false⟩,⟨-17,true⟩,⟨8207,false⟩,⟨8210,true⟩,⟨8704,false⟩]⟩),
  ([-802,-4915,-9752,2173],⟨256,-256,[⟨-66,false⟩,⟨125,false⟩,⟨506,false⟩,⟨1268,false⟩,⟨1271,true⟩,⟨1536,false⟩]⟩),
  ([-563,-2427,-2817,111],⟨256,-256,[⟨-148,false⟩,⟨-94,false⟩,⟨-39,false⟩,⟨179,false⟩,⟨614,false⟩,⟨1485,false⟩,⟨3227,false⟩,⟨6711,false⟩,⟨6714,true⟩,⟨7168,false⟩]⟩),
  ([77,-123,639,111],⟨256,-1792,[⟨-1528,false⟩,⟨-1525,true⟩,⟨-635,false⟩,⟨-190,false⟩,⟨33,false⟩,⟨256,false⟩]⟩),
  ([91,1156,659,62],⟨256,-2560,[⟨-2162,false⟩,⟨-2159,true⟩,⟨-541,false⟩,⟨-538,true⟩,⟨-23,false⟩,⟨-20,true⟩,⟨256,false⟩]⟩)]

theorem rootBatch2_checked : rootBatch2.all (fun row => row.2.check row.1) = true := by
  decide

end E827.FiveAnchor.Certificate.Dense
