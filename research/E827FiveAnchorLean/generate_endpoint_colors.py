"""Two-color the saved point pairs, identifying the two charts of (15,-3)."""
from collections import deque
from pathlib import Path
from check_finite_endpoint_compatibility import HERE, ANCHORS, table


def coloring(vertices, rows):
    alias = vertices.index((16,2,0))
    keep = vertices.index((10,1,0))
    def merge(k):
        return keep if k==alias else k
    adj = [set() for _ in vertices]
    for i,j in rows:
        a,b=merge(i-len(ANCHORS)),merge(j-len(ANCHORS))
        adj[a].add(b)
        adj[b].add(a)
    color={}
    delta=0
    for i in range(len(vertices)):
        if i==alias or i in color:
            continue
        part={i:0}
        queue=deque([i])
        while queue:
            u=queue.popleft()
            for v in sorted(adj[u]):
                if v not in part:
                    part[v]=1-part[u]
                    queue.append(v)
                assert part[v]!=part[u]
        size=sum(1 if val else -1 for val in part.values())
        if abs(delta-size)<abs(delta+size):
            part={u:1-val for u,val in part.items()}
            size=-size
        color.update(part)
        delta+=size
    color[alias]=color[keep]
    return color


def emit(directory):
    vertices,rows=table()
    colors=coloring(vertices,rows)
    masks=[0]*18
    for i,(s,p,k) in enumerate(vertices):
        assert k<16
        if colors[i]:
            masks[s]|=1<<(16*p+k)
    lines=["module","","public import E827FiveAnchorLean.FiniteEndpointReduction","",
           "@[expose] public section","", "open scoped EuclideanGeometry","namespace E827.FiveAnchor","open Certificate.Dense",
           "set_option maxRecDepth 65536","set_option maxHeartbeats 0","",
           "def endpointColorMasks : Array ℕ := #[",",\n".join(f"  {m}" for m in masks)+"]","",
           "def endpointColor (v : PointRef) : Bool :=",
           "  (endpointColorMasks[v.support.val]!).testBit (16*v.polynomial+v.band)","",
           "theorem savedRows_opposite : pairRefs.all (fun r => endpointColor r.1 != endpointColor r.2) = true := by",
           "  decide +kernel","","theorem coincidence_same_color : endpointColor ⟨10,1,0⟩ = endpointColor ⟨16,2,0⟩ := by decide",
           "","theorem six_supported_of_color_separation (points : Finset ℝ²) (label : ℝ² → Fin 5)",
           "    (complete : ∀ a ∈ points, ∀ b ∈ points, a ≠ b → label a = label b →",
           "      ∃ r ∈ pairRefs, RowRealizes r a b)",
           "    (separate : ∀ u ∈ endpointVertices, ∀ v ∈ endpointVertices, endpointColor u = endpointColor v →",
           "      ∀ x ∈ points, ∀ y ∈ points, x ≠ y → RealizesVertex u x → RealizesVertex v y → False) :",
           "    points.card ≤ 6 := by",
           "  apply six_supported_of_row_compatibility points label complete",
           "  intro r mem v hv a ha b hb c hc ab ac bc pair third",
           "  obtain ⟨hu,hw⟩ := endpoints_mem mem",
           "  have diff : endpointColor r.1 ≠ endpointColor r.2 := by simpa using List.all_eq_true.mp savedRows_opposite r mem",
           "  have colors : endpointColor r.1 = endpointColor v ∨ endpointColor r.2 = endpointColor v := by",
           "    cases h : endpointColor r.1 <;> cases k : endpointColor r.2 <;> cases m : endpointColor v <;> simp_all",
           "  rcases pair with ⟨ua,wb⟩ | ⟨ub,wa⟩ <;> rcases colors with eq | eq",
           "  · exact separate _ hu _ hv eq a ha c hc ac ua third",
           "  · exact separate _ hw _ hv eq b hb c hc bc wb third",
           "  · exact separate _ hu _ hv eq b hb c hc bc ub third",
           "  · exact separate _ hw _ hv eq a ha c hc ac wa third",
           "", "end E827.FiveAnchor",""]
    (directory/"EndpointColors.lean").write_text("\n".join(lines))
    print("Color class sizes:",sum(colors.values()),len(vertices)-sum(colors.values()))

if __name__=="__main__":
    emit(HERE)
