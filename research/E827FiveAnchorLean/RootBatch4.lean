module

public import E827FiveAnchorLean.RootIsolation

@[expose] public section

namespace E827.FiveAnchor.Certificate.Dense

set_option maxHeartbeats 0
set_option maxRecDepth 8192

def rootBatch4 : List (Coeffs × Cover) := [
  ([-773,4549,23591,-8017,426],⟨256,-512,[⟨-74,false⟩,⟨-71,true⟩,⟨27,false⟩,⟨30,true⟩,⟨993,false⟩,⟨996,true⟩,⟨3866,false⟩,⟨3869,true⟩,⟨4352,false⟩]⟩),
  ([64,921,2581,-939,37],⟨256,-512,[⟨-60,false⟩,⟨-57,true⟩,⟨-26,false⟩,⟨-23,true⟩,⟨900,false⟩,⟨903,true⟩,⟨5677,false⟩,⟨5680,true⟩,⟨6144,false⟩]⟩),
  ([187,1021,-482,1282,204],⟨256,-2048,[⟨-1727,false⟩,⟨-1724,true⟩,⟨-44,false⟩,⟨-41,true⟩,⟨256,false⟩]⟩),
  ([206,1131,3413,-1221,71],⟨256,-256,[⟨-98,false⟩,⟨60,false⟩,⟨376,false⟩,⟨1009,false⟩,⟨1012,true⟩,⟨3471,false⟩,⟨3474,true⟩,⟨3840,false⟩]⟩),
  ([1141,285,1399,453,34],⟨256,-2560,[⟨-2203,false⟩,⟨-2200,true⟩,⟨-1227,false⟩,⟨-1224,true⟩,⟨-484,false⟩,⟨256,false⟩]⟩),
  ([63953,-18539,-57273,15849,7290],⟨256,-1280,[⟨-995,false⟩,⟨-992,true⟩,⟨-292,false⟩,⟨-289,true⟩,⟨319,false⟩,⟨322,true⟩,⟨406,false⟩,⟨409,true⟩,⟨768,false⟩]⟩),
  ([127565,104503,-86925,-29187,14580],⟨256,-768,[⟨-483,false⟩,⟨-480,true⟩,⟨-222,false⟩,⟨-219,true⟩,⟨489,false⟩,⟨492,true⟩,⟨722,false⟩,⟨725,true⟩,⟨1024,false⟩]⟩),
  ([18791563,-76203223,27893820,-4318578,187272],⟨256,-256,[⟨68,false⟩,⟨71,true⟩,⟨1934,false⟩,⟨3798,false⟩,⟨3801,true⟩,⟨4096,false⟩]⟩)]

theorem rootBatch4_checked : rootBatch4.all (fun row => row.2.check row.1) = true := by
  decide

end E827.FiveAnchor.Certificate.Dense
