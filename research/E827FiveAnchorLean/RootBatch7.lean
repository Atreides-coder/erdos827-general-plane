module

public import E827FiveAnchorLean.RootIsolation

@[expose] public section

namespace E827.FiveAnchor.Certificate.Dense

set_option maxHeartbeats 0
set_option maxRecDepth 8192

def rootBatch7 : List (Coeffs × Cover) := [
  ([-1921416,-3546272,-1171761,-204650,-133656,26362,18369],⟨256,-1280,[⟨-779,false⟩,⟨-776,true⟩,⟨-562,false⟩,⟨-559,true⟩,⟨-178,false⟩,⟨-175,true⟩,⟨951,false⟩,⟨954,true⟩,⟨1280,false⟩]⟩),
  ([-1586062,21416561,39473322,35872164,15770388,4253075,348600],⟨256,-2304,[⟨-2028,false⟩,⟨-2025,true⟩,⟨-1005,false⟩,⟨-495,false⟩,⟨15,false⟩,⟨18,true⟩,⟨512,false⟩]⟩),
  ([-1356506,11886531,9717005,14944030,-2280590,3476512,417408],⟨256,-2816,[⟨-2383,false⟩,⟨-2380,true⟩,⟨-1178,false⟩,⟨25,false⟩,⟨28,true⟩,⟨512,false⟩]⟩),
  ([-992318,10844085,20444665,24200660,9725850,3117656,264000],⟨256,-2560,[⟨-2220,false⟩,⟨-2217,true⟩,⟨-1099,false⟩,⟨-540,false⟩,⟨19,false⟩,⟨22,true⟩,⟨512,false⟩]⟩),
  ([-963829,-3807447,-4858300,-3019790,-988365,-80363,33966],⟨256,-768,[⟨-425,false⟩,⟨-422,true⟩,⟨-388,false⟩,⟨-385,true⟩,⟨-116,false⟩,⟨-113,true⟩,⟨2007,false⟩,⟨2010,true⟩,⟨2304,false⟩]⟩),
  ([-900167,-2631085,1689345,3797635,-7200460,-942456,106560],⟨256,-1792,[⟨-1341,false⟩,⟨-1338,true⟩,⟨-118,false⟩,⟨-115,true⟩,⟨-101,false⟩,⟨-98,true⟩,⟨349,false⟩,⟨797,false⟩,⟨1692,false⟩,⟨3483,false⟩,⟨3486,true⟩,⟨3840,false⟩]⟩),
  ([-717716,118631385,-657465265,1298315770,-912228630,52663613,40515915],⟨256,-2048,[⟨-1540,false⟩,⟨-1537,true⟩,⟨0,false⟩,⟨3,true⟩,⟨90,false⟩,⟨178,false⟩,⟨181,true⟩,⟨798,false⟩,⟨801,true⟩,⟨1280,false⟩]⟩),
  ([-498659,720179,870152,148316,71603,18761,1360],⟨256,-3072,[⟨-1719,false⟩,⟨-365,false⟩,⟨-362,true⟩,⟨111,false⟩,⟨114,true⟩,⟨512,false⟩]⟩)]

theorem rootBatch7_checked : rootBatch7.all (fun row => row.2.check row.1) = true := by
  decide

end E827.FiveAnchor.Certificate.Dense
