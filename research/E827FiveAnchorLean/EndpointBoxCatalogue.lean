module

public import E827FiveAnchorLean.EndpointBoxBatch0
public import E827FiveAnchorLean.EndpointBoxBatch1
public import E827FiveAnchorLean.EndpointBoxBatch2
public import E827FiveAnchorLean.EndpointBoxBatch3
public import E827FiveAnchorLean.EndpointBoxBatch4
public import E827FiveAnchorLean.EndpointBoxBatch5
public import E827FiveAnchorLean.EndpointBoxBatch6
public import E827FiveAnchorLean.EndpointBoxBatch7
public import E827FiveAnchorLean.EndpointBoxBatch8
public import E827FiveAnchorLean.EndpointBoxBatch9
public import E827FiveAnchorLean.EndpointBoxBatch10
public import E827FiveAnchorLean.EndpointBoxBatch11
public import E827FiveAnchorLean.EndpointBoxBatch12
public import E827FiveAnchorLean.EndpointBoxBatch13
public import E827FiveAnchorLean.EndpointBoxBatch14
public import E827FiveAnchorLean.EndpointBoxBatch15
public import E827FiveAnchorLean.EndpointBoxBatch16
public import E827FiveAnchorLean.EndpointBoxBatch17
public import E827FiveAnchorLean.EndpointBoxBatch18
public import E827FiveAnchorLean.EndpointBoxBatch19
public import E827FiveAnchorLean.EndpointBoxBatch20
public import E827FiveAnchorLean.EndpointBoxBatch21
public import E827FiveAnchorLean.EndpointBoxBatch22
public import E827FiveAnchorLean.EndpointBoxBatch23
public import E827FiveAnchorLean.EndpointBoxBatch24
public import E827FiveAnchorLean.EndpointBoxBatch25
public import E827FiveAnchorLean.EndpointBoxBatch26
public import E827FiveAnchorLean.EndpointBoxBatch27
public import E827FiveAnchorLean.EndpointBoxBatch28
public import E827FiveAnchorLean.EndpointBoxBatch29
public import E827FiveAnchorLean.EndpointBoxBatch30
public import E827FiveAnchorLean.EndpointBoxBatch31
public import E827FiveAnchorLean.EndpointBoxBatch32
public import E827FiveAnchorLean.FiniteEndpointReduction

@[expose] public section

open scoped EuclideanGeometry
namespace E827.FiveAnchor
open Certificate Certificate.Dense
set_option maxHeartbeats 0
set_option maxRecDepth 65536

def allEndpointBoxes : List EndpointBox := [endpointBoxBatch0,endpointBoxBatch1,endpointBoxBatch2,endpointBoxBatch3,endpointBoxBatch4,endpointBoxBatch5,endpointBoxBatch6,endpointBoxBatch7,endpointBoxBatch8,endpointBoxBatch9,endpointBoxBatch10,endpointBoxBatch11,endpointBoxBatch12,endpointBoxBatch13,endpointBoxBatch14,endpointBoxBatch15,endpointBoxBatch16,endpointBoxBatch17,endpointBoxBatch18,endpointBoxBatch19,endpointBoxBatch20,endpointBoxBatch21,endpointBoxBatch22,endpointBoxBatch23,endpointBoxBatch24,endpointBoxBatch25,endpointBoxBatch26,endpointBoxBatch27,endpointBoxBatch28,endpointBoxBatch29,endpointBoxBatch30,endpointBoxBatch31,endpointBoxBatch32].flatten

theorem endpointBoxes_valid : allEndpointBoxes.all EndpointBox.valid = true := by
  simp [allEndpointBoxes,endpointBoxBatch0_valid,endpointBoxBatch1_valid,endpointBoxBatch2_valid,endpointBoxBatch3_valid,endpointBoxBatch4_valid,endpointBoxBatch5_valid,endpointBoxBatch6_valid,endpointBoxBatch7_valid,endpointBoxBatch8_valid,endpointBoxBatch9_valid,endpointBoxBatch10_valid,endpointBoxBatch11_valid,endpointBoxBatch12_valid,endpointBoxBatch13_valid,endpointBoxBatch14_valid,endpointBoxBatch15_valid,endpointBoxBatch16_valid,endpointBoxBatch17_valid,endpointBoxBatch18_valid,endpointBoxBatch19_valid,endpointBoxBatch20_valid,endpointBoxBatch21_valid,endpointBoxBatch22_valid,endpointBoxBatch23_valid,endpointBoxBatch24_valid,endpointBoxBatch25_valid,endpointBoxBatch26_valid,endpointBoxBatch27_valid,endpointBoxBatch28_valid,endpointBoxBatch29_valid,endpointBoxBatch30_valid,endpointBoxBatch31_valid,endpointBoxBatch32_valid,List.all_flatten]

theorem endpointBoxes_cover : endpointVertices = (allEndpointBoxes.map EndpointBox.ref).toFinset := by decide +kernel

theorem endpoint_vertex_in_box {v : PointRef} (hv : v ∈ endpointVertices) {x : ℝ²} (rep : RealizesVertex v x) :
    ∃ b ∈ allEndpointBoxes, b.ref = v ∧ b.x.contains (x 0) ∧ b.y.contains (x 1) := by
  rw [endpointBoxes_cover] at hv
  obtain ⟨b,mem,eq⟩ := List.mem_map.mp (List.mem_toFinset.mp hv)
  obtain ⟨t,ht,hx⟩ := rep
  subst v
  rw [← hx]
  exact ⟨b,mem,rfl,b.encloses (List.all_eq_true.mp endpointBoxes_valid b mem) ht⟩

end E827.FiveAnchor
