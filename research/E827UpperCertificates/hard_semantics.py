"""Interpret the RUP clauses as actual real comparisons and geometric input rows.

The generator is untrusted. Its output uses ordinary Lean propositions, ordered-field
arithmetic and the prechecked signed Farkas sums.
"""
import argparse
import gzip
import json
from pathlib import Path
from functools import lru_cache
from check_hard import check_certificate
from export_hard_lean import real_form
from hard_inputs import model, lean, PAIRS


def family(name, m):
    return f"{name}{m}"

def header(modules, m):
    return "".join(f"import {x}\n" for x in modules)+f"""namespace E827Hard.M{m}
set_option maxRecDepth 30000
set_option maxHeartbeats 0
set_option linter.unusedVariables false
"""

def varterm(t):
    if t==0:return "0"
    op,*a=t
    if op=="W":return f"v {PAIRS.index(tuple(sorted(a)))}"
    if op=="L":return f"v {28+a[0]}"
    if op=="S":
        i,j,k=a
        return "("+ " + ".join(varterm(("W",*e)) for e in [(i,j),(i,k),(j,k)])+")"
    if op=="+":return "("+ " + ".join(varterm(k) for k in a)+")"
    raise ValueError(t)

def expr_lit(lit):
    return ("¬ " if lit<0 else "")+f"sem{abs(lit)} v"

def group(op,items):
    if len(items)==1:return items[0]
    return "("+(" ∧ " if op=="and" else " ∨ ").join(items)+")"

def projection(name,k,n):
    return name+".2"*k+(".1" if k<n-1 else "")

def inject(prop,k,n):
    if k<n-1:prop=f"(Or.inl {prop})"
    return "(Or.inr "*k+prop+")"*k

def refute(lit,h,p):
    return f"{h} ({p})" if lit>0 else f"({p}) {h}"

def sat_clause_types(data):
    entry=[None,("true",)]
    top=2*len(data["forms"])+1
    for g,(op,args) in enumerate(data["gates"],top+1):
        entry.extend(("gate",g,op,args,j) for j in range(len(args)+1))
    entry.extend(("input",j,l) for j,l in enumerate(data["inputs"]))
    entry.extend(("conflict",j,cs) for j,cs in enumerate(data["conflicts"]))
    entry.extend(("exclusive",i) for i in range(len(data["forms"])))
    return entry

def specialized(mask, data, ids, blocks, out, old_farkas=False):
    m=mask; suffix="" if old_farkas else str(m)
    namespace=f"E827Upper.Hard{m}"
    top=2*len(data['forms'])+1
    gates={k:(op,tuple(args)) for k,(op,args) in enumerate(data["gates"],top+1)}
    _,clauses,_=check_certificate(data); tag=sat_clause_types(data)
    assert len(clauses)+1==len(tag)
    used=set(abs(x) for k in ids for x in clauses[k-1])
    stack=list(used)
    while stack:
        n=stack.pop()
        if n in gates:
            for j in gates[n][1]:
                if abs(j) not in used:used.add(abs(j));stack.append(abs(j))
    mod=f"HardSem{m}"
    with (out/f"{mod}.lean").open("w") as f:
        f.write(header(["HardKernelVars",f"HardForms{suffix}"],m))
        for n in sorted(used):
            if n<top:
                form=f"{namespace}.form{(n-1)//2} v"
                ex=f"{form} < 0" if n%2 else f"0 < {form}"
            elif n==top:ex="True"
            else:
                op,a=gates[n];ex=group(op,[expr_lit(l) for l in a])
            f.write(f"def sem{n} (v : Vars) : Prop := {ex}\n")
        # A balanced lookup tree keeps closed-index reductions short.
        used0=sorted({abs(x)-1 for k in ids for x in clauses[k-1]})
        groups={}
        for i in used0:groups.setdefault(i//32,[]).append(i)
        for b,indices in groups.items():
            f.write(f"def vblock{b} (v : Vars) : Nat → Prop\n")
            for i in indices:f.write(f"  | {i%32} => sem{i+1} v\n")
            f.write("  | _ => False\n")
        def tree(bs):
            if len(bs)==1:return f"vblock{bs[0]} v (i%32)"
            mid=len(bs)//2
            return f"(if i < {bs[mid]*32} then {tree(bs[:mid])} else {tree(bs[mid:])})"
        f.write(f"def valuation (v : Vars) (i : Nat) : Prop := {tree(sorted(groups))}\nend E827Hard.M{m}\n")
    primitive={};needed_input={}
    def gate(lit,op):
        assert lit in gates and gates[lit][0]==op,(lit,op,gates.get(lit))
        return gates[lit][1]
    def connect(expr,lit):
        op,*a=expr
        if op in ("<","="):
            if op=="=" and lit!=top:
                p,q=gate(lit,"and");assert p<0 and q<0 and (abs(p)-1)//2==(abs(q)-1)//2
            elif op=="<":assert abs(lit)<=top
            key=expr,lit
            if key not in primitive:primitive[key]=len(primitive)
            return f"(atomBridge{primitive[key]} v)"
        if op=="iff":
            p,q=gate(lit,"and");u,w=gate(p,"or")
            assert gate(q,"or")==(-u,-w)
            return f"(iffGate {connect(a[0],-u)} {connect(a[1],w)})"
        aa=gate(lit,op); assert len(aa)==len(a)
        proofs=[connect(e,l) for e,l in zip(a,aa)]
        fn="and_congr" if op=="and" else "or_congr"
        h=proofs[-1]
        for p in reversed(proofs[:-1]):h=f"({fn} {p} {h})"
        return h
    rows=model(m)
    for cid in ids:
        k=tag[cid]
        if k[0]=="input":
            _,j,lit=k;needed_input[j]=connect(rows[j][1],lit)
    print("reachable raw input rows",len(needed_input),"unique primitive bridges",len(primitive),flush=True)
    atommods=[];items=list(primitive.items())
    for start in range(0,len(items),120):
        module=f"HardAtoms{m}x{start//120}";atommods.append(module)
        with (out/f"{module}.lean").open("w") as f:
            f.write(header([mod,"Mathlib.Tactic.Linarith"],m))
            for ((expr,lit),idx) in items[start:start+120]:
                op,a,b=expr;left=varterm(a);right=varterm(b)
                def canon(i):
                    if abs(i)==top:return "True" if i>0 else "False"
                    form="("+real_form(data['forms'][(abs(i)-1)//2]).replace('x ','v ')+")"
                    atom=f"({form} < 0)" if abs(i)%2 else f"(0 < {form})"
                    return ("¬ " if i<0 else "")+atom
                f.write(f"theorem atomBridge{idx} (v : Vars) : {lean(expr)} ↔ {expr_lit(lit)} := by\n")
                if abs(lit)==top:
                    f.write(f"  change ({left} {op} {right}) ↔ "+("True" if lit>0 else "¬ True")+"\n  constructor <;> intro h <;> first | trivial | linarith\n")
                elif op=="<":
                    f.write(f"  change ({left} < {right}) ↔ {canon(lit)}\n  constructor <;> intro h <;> linarith only [h]\n")
                else:
                    p,q=gate(lit,"and")
                    f.write(f"  change ({left} = {right}) ↔ {canon(p)} ∧ {canon(q)}\n  constructor\n  · intro h\n    constructor <;> intro n <;> linarith only [h,n]\n  · rintro ⟨n,p⟩\n    have h1 := le_of_not_gt n\n    have h2 := le_of_not_gt p\n    linarith only [h1,h2]\n")
            f.write(f"end E827Hard.M{m}\n")
    mraw=f"HardRaw{m}"
    with (out/f"{mraw}.lean").open('w') as f:
        f.write(header([f"HardInput{m}",*atommods,"Mathlib.Tactic.Tauto"],m))
        f.write("private theorem iffGate {A B C D : Prop} (h : A ↔ C) (k : B ↔ D) : (A ↔ B) ↔ ((¬ C ∨ D) ∧ (C ∨ ¬ D)) := by tauto\n")
        for j,proof in needed_input.items():
            lit=data["inputs"][j]
            f.write(f"theorem input{j} (v : Vars) (h : Input v {j}) : {expr_lit(lit)} := ({proof}).mp h\n")
        f.write(f"end E827Hard.M{m}\n")
    clausemods=[]
    for start in range(0,len(ids),110):
        module=f"HardClause{m}x{start//110}";clausemods.append(module)
        this=ids[start:start+110]
        fk=sorted({tag[i][1]//100 for i in this if tag[i][0]=="conflict"})
        with (out/f"{module}.lean").open('w') as f:
            f.write(header([mraw,f"HardSAT{m}",*(f"HardFarkas{suffix}{k:02d}" for k in fk)],m))
            for cid in this:
                kind,*p=tag[cid];c=clauses[cid-1];h=[f"h{j}" for j in range(len(c))]
                arg=" (inp : ∀ i, Input v i)" if kind=="input" else ""
                f.write(f"theorem valid{cid} (v : Vars){arg} : C{cid} (valuation v) := by\n  intro "+" ".join(h)+"\n")
                if kind=="true":t="h0 trivial"
                if kind=="input":
                    j,l=p;t=f"input{j} v (inp {j})"
                    if l>0:t=f"h0 ({t})"
                    else:t=f"({t}) h0"
                if kind=="exclusive":t="lt_asymm h0 h1"
                if kind=="conflict":
                    j,(cl,cert)=p
                    hy=[h[c.index(l)] if l<0 else f"(le_of_not_gt {h[c.index(l)]})" for l,k in cert]
                    t=f"{namespace}.conflict{j} v "+" ".join(hy)
                if kind=="gate":
                    g,op,aa,k=p;n=len(aa)
                    if op=="and" and k<n:t=refute(aa[k],"h1",projection("h0",k,n))
                    if op=="and" and k==n:t="h0 "+("⟨"+", ".join(h[1:])+"⟩" if n>1 else "h1")
                    if op=="or" and k<n:t="h0 "+inject("h1",k,n)
                    if op=="or" and k==n:
                        t=refute(aa[-1],h[-1],f"e{n-1}")
                        for j in reversed(range(n-1)):
                            base="h0" if j==0 else f"e{j}"
                            t=f"Or.elim {base} (fun pos => {refute(aa[j],h[j+1],'pos')}) (fun e{j+1} => {t})"
                        if n==1:t=refute(aa[0],"h1","h0")
                f.write(f"  exact {t}\n")
            f.write(f"end E827Hard.M{m}\n")
    final=f"HardKernel{m}"
    with (out/f"{final}.lean").open('w') as f:
        f.write(header(clausemods,m))
        f.write("theorem no_inputs (v : Vars) (h : ∀ i, Input v i) : False := by\n  apply no_assignment (valuation v)\n")
        for b in blocks:
            hs=[f"valid{i} v"+(" h" if tag[i][0]=="input" else "") for i in b]
            f.write("  · exact "+("⟨"+", ".join(hs)+"⟩" if len(b)>1 else hs[0])+"\n")
        f.write(f"#print axioms no_inputs\nend E827Hard.M{m}\n")
    selected=write_selected(m,tag,ids,blocks,out)
    return [[mod],atommods,[mraw],clausemods,[final,f"HardUsed{m}"],[selected]]


def write_selected(m,tag,ids,blocks,out):
    module=f"HardSelected{m}"
    rows=sorted(tag[i][1] for i in ids if tag[i][0]=="input")
    if rows!=sorted(set(rows)):raise ValueError("Duplicated input unit in the RUP dependencies")
    positions={j:k for k,j in enumerate(rows)}
    (out/f"HardUsed{m}.json").write_text(json.dumps(rows))
    with (out/f"HardUsed{m}.lean").open("w") as f:
        f.write(header([f"HardInput{m}"],m))
        f.write(f"def used : Fin {len(rows)} → Nat := !["+", ".join(map(str,rows))+"]\n")
        f.write(f"end E827Hard.M{m}\n")
    with (out/f"{module}.lean").open("w") as f:
        f.write(header([f"HardKernel{m}",f"HardUsed{m}"],m))
        f.write(f"theorem no_selected_inputs (v : Vars) (h : ∀ i : Fin {len(rows)}, Input v (used i)) : False := by\n")
        for j in rows:
            f.write(f"  have raw{j} : Input v {j} := h {positions[j]}\n")
        f.write("  apply no_assignment (valuation v)\n")
        for block in blocks:
            hs=[]
            for i in block:
                if tag[i][0]=="input":
                    _,j,lit=tag[i]
                    evidence=f"input{j} v raw{j}"
                    h=f"(fun contra => contra ({evidence}))" if lit>0 else evidence
                else:
                    h=f"valid{i} v"
                hs.append(h)
            f.write("  · exact "+("⟨"+", ".join(hs)+"⟩" if len(hs)>1 else hs[0])+"\n")
        f.write(f"#print axioms no_selected_inputs\nend E827Hard.M{m}\n")
    return module

if __name__=="__main__":
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('certificate',type=Path);ap.add_argument('used',type=Path);ap.add_argument('output',type=Path);ap.add_argument('--old-farkas',action='store_true')
    a=ap.parse_args();data=json.loads(gzip.decompress(a.certificate.read_bytes()));ids,blocks=json.loads(a.used.read_text());a.output.mkdir(parents=True,exist_ok=True)
    stages=specialized(data['mask'],data,ids,blocks,a.output,a.old_farkas)
    (a.output/'stages.json').write_text(json.dumps(stages))
