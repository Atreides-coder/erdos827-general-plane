module

public import E827FiveAnchorLean.RootIsolation

@[expose] public section

namespace E827.FiveAnchor.Certificate.Dense

set_option maxHeartbeats 0
set_option maxRecDepth 8192

def rootBatch5 : List (Coeffs × Cover) := [
  ([24343659,-25335180,-9361982,712820,249259],⟨256,-1792,[⟨-1491,false⟩,⟨-1488,true⟩,⟨-955,false⟩,⟨-952,true⟩,⟨194,false⟩,⟨197,true⟩,⟨1513,false⟩,⟨1516,true⟩,⟨1792,false⟩]⟩),
  ([244172729,5815498476,-590211554,-968079780,99473265],⟨256,-1024,[⟨-624,false⟩,⟨-621,true⟩,⟨-12,false⟩,⟨-9,true⟩,⟨634,false⟩,⟨637,true⟩,⟨2487,false⟩,⟨2490,true⟩,⟨2816,false⟩]⟩),
  ([260346493,59611740,-645279490,6939900,317594925],⟨256,-768,[⟨-338,false⟩,⟨-335,true⟩,⟨-170,false⟩,⟨-167,true⟩,⟨239,false⟩,⟨242,true⟩,⟨257,false⟩,⟨260,true⟩,⟨768,false⟩]⟩),
  ([283214677,518735628,-118607938,-44325492,8813205],⟨256,-1280,[⟨-861,false⟩,⟨-858,true⟩,⟨-130,false⟩,⟨-127,true⟩,⟨936,false⟩,⟨939,true⟩,⟨1336,false⟩,⟨1339,true⟩,⟨1792,false⟩]⟩),
  ([358758244,-295610089,-411141489,-20750335,16813285],⟨256,-1280,[⟨-944,false⟩,⟨-941,true⟩,⟨-400,false⟩,⟨-397,true⟩,⟨162,false⟩,⟨165,true⟩,⟨1492,false⟩,⟨1495,true⟩,⟨1792,false⟩]⟩),
  ([1044353354,-3192582756,-574237319,35161380,7006140],⟨256,-2304,[⟨-1908,false⟩,⟨-1905,true⟩,⟨-1805,false⟩,⟨-1802,true⟩,⟨78,false⟩,⟨81,true⟩,⟨2344,false⟩,⟨2347,true⟩,⟨2816,false⟩]⟩),
  ([2133315523,-2290327020,-1892980654,24568980,10072323],⟨256,-4096,[⟨-3677,false⟩,⟨-3674,true⟩,⟨-467,false⟩,⟨-464,true⟩,⟨157,false⟩,⟨160,true⟩,⟨3356,false⟩,⟨3359,true⟩,⟨3840,false⟩]⟩),
  ([2407131958,56383320,-666466675,11270700,35030700],⟨256,-1536,[⟨-1044,false⟩,⟨-1041,true⟩,⟨-528,false⟩,⟨-525,true⟩,⟨618,false⟩,⟨621,true⟩,⟨865,false⟩,⟨868,true⟩,⟨1280,false⟩]⟩)]

theorem rootBatch5_checked : rootBatch5.all (fun row => row.2.check row.1) = true := by
  decide

end E827.FiveAnchor.Certificate.Dense
