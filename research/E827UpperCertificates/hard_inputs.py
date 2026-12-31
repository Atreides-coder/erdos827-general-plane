"""Construct the unreduced geometric assertions, in exactly the discovery solver order."""
from itertools import combinations, combinations_with_replacement
from pathlib import Path
import json
from order_support import Q, FIVE, filtered

I = tuple(range(7))
PAIRS = list(combinations_with_replacement(I, 2))
TRIPLES = list(combinations_with_replacement(I, 3))

def term(kind, *indices):
    return (kind, *indices)

def edge(a,b): return term("W", *sorted((a,b)))
def log(a): return term("L", a)
def score(t,a,b): return term("S", *sorted((t,a,b)))
def add(*items): return ("+", *items)
def lt(a,b): return ("<", a,b)
def eq(a,b): return ("=", a,b)
def neg(a): return ("not",a)
def land(parts): return ("and", *parts)
def lor(parts): return ("or", *parts)
def iff(a,b): return ("iff",a,b)
def dominates(a,b): return all(i<=j for i,j in zip(a,b))

def model(mask):
    lines = []
    positive = [q for j,q in enumerate(Q) if mask>>j&1]
    negative = [q for j,q in enumerate(Q) if not(mask>>j&1)]
    def emit(mark, expr):
        lines.append((mark,expr))
    for a,b in PAIRS:
        for u,v in combinations(I,2):
            q=tuple(sorted((a,b,u,v)))
            lo,hi=score(u,a,b),score(v,a,b)
            p=next((k for k in positive if dominates(k,q)),None)
            n=next((k for k in negative if dominates(q,k)),None)
            if p:emit(["base",a,b,u,v,1,list(p)],lt(lo,hi))
            if n:emit(["base",a,b,u,v,-1,list(n)],lt(hi,lo))
    for a,b in combinations(I,2):
        for c,d in combinations(I,2):
            emit(["monge",a,b,c,d],lt(add(edge(a,d),edge(b,c)),add(edge(a,c),edge(b,d))))
    for i in range(6):
        emit(["increasing",i],lt(log(i),log(i+1)))
    for i,q in enumerate(Q):
        t=add(*(log(x) for x in q));p=bool(mask>>i&1)
        emit(["sign",i,list(q),p],lt(0,t) if p else lt(t,0))
    for u,v in combinations(I,2):
        for a,b in PAIRS:
            lo,hi=score(u,a,b),score(v,a,b); s=add(log(v),log(u),log(a),log(b))
            emit(["swap_lt",u,v,a,b],iff(lt(lo,hi),lt(0,s)))
            emit(["swap_eq",u,v,a,b],iff(eq(lo,hi),eq(s,0)))
    for fi,(five,options) in enumerate(zip(FIVE,filtered(mask))):
        opts=[]; positions=[]
        for _,_,p,q,sg in options:
            t,=set(five)-set((*p,*q));a,z=p;b,c=q
            es=[eq(score(t,a,z),score(t,b,c))]
            for j in I:
                if t==j:continue
                left,right=score(j,a,z),score(j,b,c)
                es.append(lt(left,right) if (j>t)^(sg>0) else lt(right,left))
            lp,rp=add(log(a),log(z)),add(log(b),log(c))
            es.append(lt(rp,lp) if sg>0 else lt(lp,rp))
            opts.append(land(es))
            legs=tuple(sorted((*p,*q))); pp=((legs[0],legs[1]),(legs[0],legs[2]),(legs[0],legs[3])).index(p)
            positions.append(4*five.index(t)+pp+int(sg>0))
        emit(["window",fi,list(five),positions],lor(opts))
    return lines


def lean(expr):
    if expr==0:return "0"
    op,*args=expr
    if op in ("W","S","L"):
        return op+" v "+" ".join(map(str,args))
    mid={"+":" + ","<":" < ","=":" = ","iff":" ↔ ","and":" ∧ ","or":" ∨ "}[op]
    return "("+mid.join(lean(x) for x in args)+")"


def write_inputs(mask,out):
    out.mkdir(parents=True,exist_ok=True)
    slots = {pair:i for i,pair in enumerate(PAIRS)}
    shared=out/"HardKernelVars.lean"
    if not shared.exists():
        with shared.open("w") as f:
            f.write("import Mathlib.Data.Real.Basic\nimport Mathlib.Data.Fin.VecNotation\nnamespace E827Hard\nabbrev Vars := Fin 35 → ℝ\ndef pairSlot : Fin 7 → Fin 7 → Fin 35 :=\n  ![")
            f.write(",\n    ".join("!["+ ", ".join(str(slots[tuple(sorted((i,j)))]) for j in I)+"]" for i in I))
            f.write("]\n\ndef W (v : Vars) (i j : Fin 7) : ℝ := v (pairSlot i j)\ndef L (v : Vars) (i : Fin 7) : ℝ := v (Fin.ofNat 35 (28+i.val))\ndef S (v : Vars) (i j k : Fin 7) : ℝ := W v i j + W v i k + W v j k\nend E827Hard\n")
    rows=model(mask);name=f"HardInput{mask}"
    (out/f"{name}.json").write_text(json.dumps([x for x,_ in rows],separators=(",",":")))
    with (out/f"{name}.lean").open("w") as f:
        f.write(f"import HardKernelVars\nnamespace E827Hard.M{mask}\nset_option maxRecDepth 10000\n")
        for start in range(0,len(rows),32):
            f.write(f"\ndef block{start//32} (v : Vars) : Nat → Prop\n")
            for i,(_,expr) in enumerate(rows[start:start+32]):f.write(f"  | {i} => {lean(expr)}\n")
            f.write("  | _ => True\n")
        f.write("\ndef Input (v : Vars) (i : Nat) : Prop :=\n  match i / 32 with\n")
        for j in range((len(rows)+31)//32):f.write(f"  | {j} => block{j} v (i%32)\n")
        f.write(f"  | _ => True\nend E827Hard.M{mask}\n")
    return len(rows)

if __name__=="__main__":
    import argparse
    p=argparse.ArgumentParser();p.add_argument("mask",type=int);p.add_argument("--output",type=Path,required=True)
    a=p.parse_args();print(write_inputs(a.mask,a.output))
