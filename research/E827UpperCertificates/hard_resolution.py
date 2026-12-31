"""Translate a CaDiCaL RUP/LRAT proof into natural-deduction Lean terms."""
import json


def read_proof(clauses, path):
    database = {k+1: tuple(c) for k,c in enumerate(clauses)}
    original = set(database)
    steps = {}
    for line in path.read_text().splitlines():
        tokens = line.split()
        if tokens[1] == "d":
            continue
        values = list(map(int,tokens))
        index = values[0]
        end = values.index(0)
        clause = tuple(values[1:end])
        hints = values[end+1:-1]
        if not hints or min(hints) < 1:
            raise ValueError("A non-RUP step needs a separate justification")
        env = {-v:f"arg{j}" for j,v in enumerate(clause)}
        lines=[];refs=[]
        for j,ref in enumerate(hints):
            old = database[ref]
            if any(v in env for v in old):
                raise ValueError("Hint not available for unit propagation")
            unknown = [v for v in old if -v not in env]
            if len(unknown)>1:raise ValueError("Non-unit hint")
            refs.append(ref)
            if not unknown:
                lines.append(f"  exact cl{ref} "+" ".join(env[-v] for v in old))
                break
            v,=unknown
            args=" ".join("opp" if a==v else env[-a] for a in old)
            rhs=("Classical.byContradiction fun opp => " if v>0 else "fun opp => ")+f"cl{ref} "+args
            lines.append(f"  have u{j} : {literal(v)} := {rhs}")
            env[v]=f"u{j}"
        else: raise ValueError("No conflict at the end of a RUP step")
        if index in database:raise ValueError("Reused clause id")
        database[index]=clause;steps[index]=(tuple(dict.fromkeys(refs)),lines)
    final=max(steps)
    if database[final]:raise ValueError("Proof did not end with the empty clause")
    needed=set();todo=[final]
    while todo:
        key=todo.pop()
        if key in needed:continue
        needed.add(key)
        if key in steps:todo.extend(steps[key][0])
    return database,steps,sorted(needed & original),sorted(needed-original),final


def literal(v):
    return ("P " if v>0 else "¬ P ")+str(abs(v)-1)


def write_resolution(mask,clauses,lrat,out):
    db,steps,original,derived,final=read_proof(clauses,lrat)
    with (out/f"HardSAT{mask}.lean").open("w") as f:
        f.write(f"import Init.Classical\nnamespace E827Hard.M{mask}\nset_option maxRecDepth 20000\nset_option maxHeartbeats 0\nset_option linter.unusedVariables false\n")
        for i in sorted(original+derived):
            f.write(f"def C{i} (P : Nat → Prop) : Prop := "+" → ".join([literal(-v) for v in db[i]]+["False"])+"\n")
        for i in derived:
            refs,lines=steps[i];c=db[i]
            f.write(f"\nprivate theorem rup{i} (P : Nat → Prop)\n")
            for ref in refs:f.write(f"    (cl{ref} : C{ref} P)\n")
            f.write(f"    : C{i} P := by\n")
            if c:f.write("  intro "+" ".join(f"arg{j}" for j in range(len(c)))+"\n")
            f.write("\n".join(lines)+"\n")
        blocks=[original[i:i+24] for i in range(0,len(original),24)]
        for k,block in enumerate(blocks):
            f.write(f"\ndef Group{k} (P : Nat → Prop) : Prop := "+" ∧ ".join(f"C{i} P" for i in block)+"\n")
        f.write("\ntheorem no_assignment (P : Nat → Prop)\n")
        for k in range(len(blocks)):f.write(f"    (g{k} : Group{k} P)\n")
        f.write("    : False := by\n")
        for k,block in enumerate(blocks):
            if len(block)==1:f.write(f"  have cl{block[0]} := g{k}\n")
            else:f.write(f"  rcases g{k} with ⟨"+", ".join(f"cl{i}" for i in block)+"⟩\n")
        for i in derived:
            f.write(f"  have cl{i} := rup{i} P "+" ".join(f"cl{r}" for r in steps[i][0])+"\n")
        f.write(f"  exact cl{final}\nend E827Hard.M{mask}\n")
    return original,blocks
