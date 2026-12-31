"""Dyadic coordinate enclosures for the 825 references in the 499 rows."""
from argparse import ArgumentParser
from pathlib import Path
from check_finite_endpoint_compatibility import HERE, ANCHORS, table, coordinates


def header(modules):
    return ["module","",*[f"public import E827FiveAnchorLean.{m}" for m in modules],
            "","@[expose] public section","","namespace E827.FiveAnchor","open Certificate Certificate.Dense",
            "set_option maxHeartbeats 0","set_option maxRecDepth 65536",""]


def emit(directory):
    vertices,_=table()
    proof=[]
    coords=coordinates(vertices,proof)[len(ANCHORS):]
    records=[f"⟨⟨{i},{p},{k}⟩,{t},{rad},{x[0]},{y[0]}⟩" for (i,p,k),(t,rad),(x,y) in zip(vertices,proof,coords)]
    modules=[]
    for start in range(0,len(vertices),25):
        k=start//25
        mod=f"EndpointBoxBatch{k}"
        name=f"endpointBoxBatch{k}"
        modules.append(mod)
        src=header(["EndpointBounds"])
        src.extend([f"def {name} : List EndpointBox := [",",\n".join("  "+s for s in records[start:start+25])+"]",
                    f"theorem {name}_valid : {name}.all EndpointBox.valid = true := by decide +kernel",
                    "", "end E827.FiveAnchor",""])
        (directory/(mod+".lean")).write_text("\n".join(src))
    names=[f"endpointBoxBatch{k}" for k in range(len(modules))]
    src=header(modules+["FiniteEndpointReduction"])
    src.extend([f"def allEndpointBoxes : List EndpointBox := [{','.join(names)}].flatten","",
                "theorem endpointBoxes_valid : allEndpointBoxes.all EndpointBox.valid = true := by",
                f"  simp [allEndpointBoxes,{','.join(n+'_valid' for n in names)},List.all_flatten]","",
                "theorem endpointBoxes_cover : endpointVertices = (allEndpointBoxes.map EndpointBox.ref).toFinset := by decide +kernel","",
                "theorem endpoint_vertex_in_box {v : PointRef} (hv : v ∈ endpointVertices) {x : ℝ²} (rep : RealizesVertex v x) :",
                "    ∃ b ∈ allEndpointBoxes, b.ref = v ∧ b.x.contains (x 0) ∧ b.y.contains (x 1) := by",
                "  rw [endpointBoxes_cover] at hv",
                "  obtain ⟨b,mem,eq⟩ := List.mem_map.mp (List.mem_toFinset.mp hv)",
                "  obtain ⟨t,ht,hx⟩ := rep", "  subst v", "  rw [← hx]",
                "  exact ⟨b,mem,rfl,b.encloses (List.all_eq_true.mp endpointBoxes_valid b mem) ht⟩","",
                "end E827.FiveAnchor",""])
    src.insert(src.index("namespace E827.FiveAnchor"),"open scoped EuclideanGeometry")
    (directory/"EndpointBoxCatalogue.lean").write_text("\n".join(src))

if __name__=="__main__":
    parser=ArgumentParser(description=__doc__)
    parser.add_argument("--directory",type=Path,default=HERE)
    emit(parser.parse_args().directory)
