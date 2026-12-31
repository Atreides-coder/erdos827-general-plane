module

public import E827FiveAnchorLean.RootIsolation

@[expose] public section

namespace E827.FiveAnchor.Certificate.Dense

set_option maxHeartbeats 0
set_option maxRecDepth 8192

def rootBatch0 : List (Coeffs × Cover) := [
  ([-3,1],⟨256,256,[⟨767,false⟩,⟨770,true⟩,⟨1280,false⟩]⟩),
  ([3,1],⟨256,-1280,[⟨-769,false⟩,⟨-766,true⟩,⟨-256,false⟩]⟩),
  ([9,1],⟨256,-2816,[⟨-2305,false⟩,⟨-2302,true⟩,⟨-1792,false⟩]⟩),
  ([-67169,46156,5064],⟨256,-3072,[⟨-2662,false⟩,⟨-2659,true⟩,⟨325,false⟩,⟨328,true⟩,⟨768,false⟩]⟩),
  ([-27485,-1264,303],⟨256,-2304,[⟨-1964,false⟩,⟨-1961,true⟩,⟨3028,false⟩,⟨3031,true⟩,⟨3328,false⟩]⟩),
  ([-23681,-10394,711],⟨256,-1024,[⟨-514,false⟩,⟨-511,true⟩,⟨4254,false⟩,⟨4257,true⟩,⟨4608,false⟩]⟩),
  ([-13157,4258,8739],⟨256,-768,[⟨-384,false⟩,⟨-381,true⟩,⟨256,false⟩,⟨259,true⟩,⟨768,false⟩]⟩),
  ([-2594,721,184],⟨256,-2048,[⟨-1587,false⟩,⟨-1584,true⟩,⟨581,false⟩,⟨584,true⟩,⟨1024,false⟩]⟩)]

theorem rootBatch0_checked : rootBatch0.all (fun row => row.2.check row.1) = true := by
  decide

end E827.FiveAnchor.Certificate.Dense
