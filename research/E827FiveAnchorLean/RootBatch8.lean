module

public import E827FiveAnchorLean.RootIsolation

@[expose] public section

namespace E827.FiveAnchor.Certificate.Dense

set_option maxHeartbeats 0
set_option maxRecDepth 8192

def rootBatch8 : List (Coeffs × Cover) := [
  ([-449258,5030805,-20169185,36985490,-29376300,5853689,144855],⟨256,-12032,[⟨-11532,false⟩,⟨-11529,true⟩,⟨49,false⟩,⟨52,true⟩,⟨122,false⟩,⟨125,true⟩,⟨782,false⟩,⟨785,true⟩,⟨1280,false⟩]⟩),
  ([-239533,434551,-321419,-364907,-80186,-4934,68],⟨256,-2048,[⟨-722,false⟩,⟨-719,true⟩,⟨-2,false⟩,⟨356,false⟩,⟨715,false⟩,⟨2150,false⟩,⟨5019,false⟩,⟨10757,false⟩,⟨22233,false⟩,⟨22236,true⟩,⟨22528,false⟩]⟩),
  ([-171918,-381169,916758,-869569,582834,-153640,14208],⟨256,-512,[⟨-66,false⟩,⟨-63,true⟩,⟨284,false⟩,⟨287,true⟩,⟨911,false⟩,⟨1536,false⟩]⟩),
  ([-47552,-280936,-792006,-1343206,-1225361,-120228,120549],⟨256,-768,[⟨-512,false⟩,⟨-509,true⟩,⟨-115,false⟩,⟨82,false⟩,⟨279,false⟩,⟨1067,false⟩,⟨1070,true⟩,⟨1536,false⟩]⟩),
  ([-42259,-112529,-384092,-227492,-44525,-2483,68],⟨256,-2048,[⟨-1395,false⟩,⟨-741,false⟩,⟨-738,true⟩,⟨-309,false⟩,⟨-95,false⟩,⟨120,false⟩,⟨978,false⟩,⟨2694,false⟩,⟨6127,false⟩,⟨12992,false⟩,⟨12995,true⟩,⟨13312,false⟩]⟩),
  ([-36728,-361235,-983793,-937860,-323682,-17525,11583],⟨256,-768,[⟨-296,false⟩,⟨-293,true⟩,⟨-114,false⟩,⟨-111,true⟩,⟨-44,false⟩,⟨-41,true⟩,⟨1841,false⟩,⟨1844,true⟩,⟨2304,false⟩]⟩),
  ([-20384,217282312,1082619160,2298841235,2632467815,-763062253,79181739],⟨256,-512,[⟨-89,false⟩,⟨-86,true⟩,⟨-1,false⟩,⟨2,true⟩,⟨1024,false⟩]⟩),
  ([-11333,-132949,-106087,-28687,6578,3506,340],⟨256,-2048,[⟨-1543,false⟩,⟨-1290,false⟩,⟨-1037,false⟩,⟨-25,false⟩,⟨-22,true⟩,⟨849,false⟩,⟨852,true⟩,⟨1280,false⟩]⟩)]

theorem rootBatch8_checked : rootBatch8.all (fun row => row.2.check row.1) = true := by
  decide

end E827.FiveAnchor.Certificate.Dense
