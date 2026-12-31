module

public import E827FiveAnchorLean.RootIsolation

@[expose] public section

namespace E827.FiveAnchor.Certificate.Dense

set_option maxHeartbeats 0
set_option maxRecDepth 8192

def rootBatch9 : List (Coeffs × Cover) := [
  ([-7172,-61930,-372874,251477,-20131,-10933,451],⟨256,-1792,[⟨-1446,false⟩,⟨-1443,true⟩,⟨-457,false⟩,⟨-211,false⟩,⟨-88,false⟩,⟨-26,false⟩,⟨36,false⟩,⟨529,false⟩,⟨2501,false⟩,⟨6446,false⟩,⟨6449,true⟩,⟨6912,false⟩]⟩),
  ([-4052,-116881,73673,251876,388652,-81067,3895],⟨256,-512,[⟨-10,false⟩,⟨-7,true⟩,⟨118,false⟩,⟨121,true⟩,⟨2366,false⟩,⟨2369,true⟩,⟨3112,false⟩,⟨3115,true⟩,⟨3584,false⟩]⟩),
  ([2836,6050,-4762,33455,25871,-17167,2173],⟨256,-512,[⟨-244,false⟩,⟨-241,true⟩,⟨-77,false⟩,⟨-74,true⟩,⟨206,false⟩,⟨486,false⟩,⟨1046,false⟩,⟨1049,true⟩,⟨1176,false⟩,⟨1179,true⟩,⟨1536,false⟩]⟩),
  ([10928,66523,99025,-107708,15544,649,287],⟨256,-256,[⟨-75,false⟩,⟨107,false⟩,⟨470,false⟩,⟨473,true⟩,⟨882,false⟩,⟨885,true⟩,⟨1280,false⟩]⟩),
  ([15120,699228,-1688694,472193,3710954,-1098283,63882],⟨256,-512,[⟨-205,false⟩,⟨-202,true⟩,⟨-7,false⟩,⟨-4,true⟩,⟨146,false⟩,⟨296,false⟩,⟨596,false⟩,⟨1197,false⟩,⟨1200,true⟩,⟨3203,false⟩,⟨3206,true⟩,⟨3584,false⟩]⟩),
  ([38587,-1569291,-1787488,-1011470,-307373,17641,17442],⟨256,-1280,[⟨-800,false⟩,⟨-797,true⟩,⟨-463,false⟩,⟨-460,true⟩,⟨5,false⟩,⟨8,true⟩,⟨1345,false⟩,⟨1348,true⟩,⟨1792,false⟩]⟩),
  ([50368,395416,1487920,3181001,3698765,1985153,374517],⟨256,-1024,[⟨-619,false⟩,⟨-616,true⟩,⟨-379,false⟩,⟨-376,true⟩,⟨-188,false⟩,⟨-94,false⟩,⟨0,false⟩]⟩),
  ([61296,279870,903276,535645,-33926,2575,15444],⟨256,-1024,[⟨-742,false⟩,⟨-739,true⟩,⟨-340,false⟩,⟨-337,true⟩,⟨-41,false⟩,⟨256,false⟩]⟩)]

theorem rootBatch9_checked : rootBatch9.all (fun row => row.2.check row.1) = true := by
  decide

end E827.FiveAnchor.Certificate.Dense
