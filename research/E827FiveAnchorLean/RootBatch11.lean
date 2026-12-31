module

public import E827FiveAnchorLean.RootIsolation

@[expose] public section

namespace E827.FiveAnchor.Certificate.Dense

set_option maxHeartbeats 0
set_option maxRecDepth 8192

def rootBatch11 : List (Coeffs × Cover) := [
  ([6023995,-2785184,23664,-1831962,-557919,14902,4152],⟨256,-3328,[⟨-3016,false⟩,⟨-3013,true⟩,⟨-987,false⟩,⟨-984,true⟩,⟨275,false⟩,⟨278,true⟩,⟨2938,false⟩,⟨2941,true⟩,⟨3328,false⟩]⟩),
  ([7701146,21286785,26439425,16370890,1662120,4358908,460320],⟨256,-2816,[⟨-2414,false⟩,⟨-2411,true⟩,⟨-177,false⟩,⟨-174,true⟩,⟨256,false⟩]⟩),
  ([8135522,-93389325,434123545,-1044071320,1355782970,-881894491,215865675],⟨256,-256,[⟨74,false⟩,⟨77,true⟩,⟨118,false⟩,⟨121,true⟩,⟨186,false⟩,⟨189,true⟩,⟨439,false⟩,⟨442,true⟩,⟨768,false⟩]⟩),
  ([20376423,-10329906,-87264,-5998562,-1654247,57844,13440],⟨256,-3328,[⟨-2962,false⟩,⟨-2959,true⟩,⟨-1059,false⟩,⟨-1056,true⟩,⟨271,false⟩,⟨274,true⟩,⟨2779,false⟩,⟨2782,true⟩,⟨3072,false⟩]⟩),
  ([27286483,-71978760,82282112,-55181045,21104922,-4054720,280608],⟨256,-256,[⟨245,false⟩,⟨248,true⟩,⟨626,false⟩,⟨1004,false⟩,⟨1760,false⟩,⟨1763,true⟩,⟨2048,false⟩]⟩),
  ([30226253,126800795,150806750,72624220,7368235,3154369,1560930],⟨256,-1024,[⟨-763,false⟩,⟨-760,true⟩,⟨-99,false⟩,⟨-96,true⟩,⟨256,false⟩]⟩),
  ([30453356,-430375485,1840764865,-3464326570,3160081830,-1375550633,259025085],⟨256,-256,[⟨29,false⟩,⟨32,true⟩,⟨111,false⟩,⟨114,true⟩,⟨213,false⟩,⟨313,false⟩,⟨512,false⟩]⟩),
  ([32986934,25263927,-309636995,-368424985,-202621405,277943792,34792896],⟨256,-2560,[⟨-2188,false⟩,⟨-2185,true⟩,⟨-87,false⟩,⟨-84,true⟩,⟨77,false⟩,⟨80,true⟩,⟨412,false⟩,⟨415,true⟩,⟨768,false⟩]⟩)]

theorem rootBatch11_checked : rootBatch11.all (fun row => row.2.check row.1) = true := by
  decide

end E827.FiveAnchor.Certificate.Dense
