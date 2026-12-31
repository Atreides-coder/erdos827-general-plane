module

public import E827FiveAnchorLean.RootIsolation

@[expose] public section

namespace E827.FiveAnchor.Certificate.Dense

set_option maxHeartbeats 0
set_option maxRecDepth 8192

def rootBatch10 : List (Coeffs × Cover) := [
  ([84143,-518679,733096,-605866,378764,-116032,10176],⟨256,-256,[⟨55,false⟩,⟨58,true⟩,⟨309,false⟩,⟨312,true⟩,⟨600,false⟩,⟨603,true⟩,⟨1845,false⟩,⟨1848,true⟩,⟨2304,false⟩]⟩),
  ([104608,624011,319677,213196,52868,-34335,3159],⟨256,-768,[⟨-450,false⟩,⟨-447,true⟩,⟨-48,false⟩,⟨-45,true⟩,⟨1001,false⟩,⟨2048,false⟩]⟩),
  ([389699,-1314107,1269807,-874747,453964,-122760,10656],⟨256,-256,[⟨110,false⟩,⟨113,true⟩,⟨506,false⟩,⟨900,false⟩,⟨1687,false⟩,⟨1690,true⟩,⟨2048,false⟩]⟩),
  ([591136,-8164000,-16908150,183251885,187018270,457872147,109167240],⟨256,-1280,[⟨-991,false⟩,⟨-988,true⟩,⟨-56,false⟩,⟨-53,true⟩,⟨17,false⟩,⟨20,true⟩,⟨46,false⟩,⟨49,true⟩,⟨512,false⟩]⟩),
  ([613628,-4961465,9705465,-3110800,991120,-156639,449955],⟨256,-256,[⟨47,false⟩,⟨50,true⟩,⟨99,false⟩,⟨102,true⟩,⟨512,false⟩]⟩),
  ([748663,1118481,963472,463946,3663,-9355,21114],⟨256,-768,[⟨-405,false⟩,⟨-402,true⟩,⟨-396,false⟩,⟨-393,true⟩,⟨256,false⟩]⟩),
  ([3116628,-16636355,27659670,-20103710,8243040,-1922279,808830],⟨256,-256,[⟨83,false⟩,⟨86,true⟩,⟨189,false⟩,⟨192,true⟩,⟨512,false⟩]⟩),
  ([5769527,-11478819,8683268,-6615674,2729052,-695360,60096],⟨256,-256,[⟨189,false⟩,⟨192,true⟩,⟨1783,false⟩,⟨1786,true⟩,⟨2048,false⟩]⟩)]

theorem rootBatch10_checked : rootBatch10.all (fun row => row.2.check row.1) = true := by
  decide

end E827.FiveAnchor.Certificate.Dense
