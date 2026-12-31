module

public import E827FiveAnchorLean.RootIsolation

@[expose] public section

namespace E827.FiveAnchor.Certificate.Dense

set_option maxHeartbeats 0
set_option maxRecDepth 8192

def rootBatch3 : List (Coeffs × Cover) := [
  ([511,-2201,9149,1565],⟨256,-2048,[⟨-1559,false⟩,⟨-1556,true⟩,⟨-650,false⟩,⟨-197,false⟩,⟨29,false⟩,⟨256,false⟩]⟩),
  ([2051,-4384,5227,898],⟨256,-2048,[⟨-1694,false⟩,⟨-1691,true⟩,⟨-718,false⟩,⟨-231,false⟩,⟨12,false⟩,⟨256,false⟩]⟩),
  ([2101,9565,3215,287],⟨256,-2048,[⟨-1552,false⟩,⟨-1056,false⟩,⟨-63,false⟩,⟨-60,true⟩,⟨256,false⟩]⟩),
  ([-60671807,141878723,-47455938,-9522280,2427520],⟨256,-1536,[⟨-1089,false⟩,⟨-1086,true⟩,⟨134,false⟩,⟨137,true⟩,⟨498,false⟩,⟨501,true⟩,⟨1455,false⟩,⟨1458,true⟩,⟨1792,false⟩]⟩),
  ([-29430589,76784245,29559531,4230909,187272],⟨256,-3584,[⟨-3300,false⟩,⟨-3297,true⟩,⟨-1606,false⟩,⟨85,false⟩,⟨88,true⟩,⟨512,false⟩]⟩),
  ([-4929923,-703432980,-573905746,20263020,8287677],⟨256,-2816,[⟨-2320,false⟩,⟨-2317,true⟩,⟨-307,false⟩,⟨-304,true⟩,⟨-3,false⟩,⟨0,true⟩,⟨1998,false⟩,⟨2001,true⟩,⟨2304,false⟩]⟩),
  ([-310491,-4016820,-1450082,143180,65509],⟨256,-1280,[⟨-1005,false⟩,⟨-1002,true⟩,⟨-793,false⟩,⟨-790,true⟩,⟨-22,false⟩,⟨-19,true⟩,⟨1255,false⟩,⟨1258,true⟩,⟨1536,false⟩]⟩),
  ([-5516,-49451,-1807,4247,495],⟨256,-2304,[⟨-1840,false⟩,⟨-1837,true⟩,⟨-1133,false⟩,⟨-1130,true⟩,⟨-30,false⟩,⟨-27,true⟩,⟨800,false⟩,⟨803,true⟩,⟨1280,false⟩]⟩)]

theorem rootBatch3_checked : rootBatch3.all (fun row => row.2.check row.1) = true := by
  decide

end E827.FiveAnchor.Certificate.Dense
