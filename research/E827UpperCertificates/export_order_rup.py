"""Translate the used ordinary-chamber LRAT hints into pure Lean lambda proofs.

Each learned clause is an implication to False; assuming a denied literal yields
the next unit. For scalability, pass groups of original and proved clauses as
structures. No SAT checker or VM reduction is needed to trust the output.
"""
from pathlib import Path
from argparse import ArgumentParser
from collections import defaultdict
from export_order_global import lit,ls

def export(inp,out):
    D={i:list(map(int,l.split()[:-1])) for i,l in enumerate((inp/'seven-order.cnf').read_text().splitlines()[1:],1)}
    base=len(D); H={}
    for line in (inp/'seven-order.lrat').read_text().splitlines():
        tok=line.split()
        if tok[1]=='d':continue
        vals=list(map(int,tok));i=vals[0];j=vals.index(0);q=vals[1:j];h=vals[j+1:-1];D[i]=q
        env={-l for l in q};use=[]
        for k in h:
            cl=D[k];assert not any(l in env for l in cl)
            missing=[l for l in cl if -l not in env]
            assert len(missing)<=1;use.append(k)
            if not missing:break
            env.update(missing)
        else:raise ValueError(('unclosed RUP',i))
        H[i]=use
    live={max(H)}
    for i in reversed(H):
        if i in live:live.update(H[i])
    ids=sorted(live)
    learned=[i for i in ids if i>base]
    def prop(k):return ('P ' if k>0 else '¬ P ')+str(abs(k)-1)
    def typ(i):return ' → '.join([prop(-k) for k in D[i]]+['False'])
    def divname(prefix,n):return prefix+str(n)
    bucket={i:('B'+str((i-1)//45) if i<=base else 'D'+str(learned.index(i)//32)) for i in ids}
    groups=defaultdict(list)
    for i in ids:groups[bucket[i]].append(i)
    ns='E827Upper.Ordinary.RUP'
    header='set_option maxRecDepth 50000\nset_option maxHeartbeats 0\nset_option linter.unusedVariables false\n'
    def save(mod,imports,doc,body):
        (out/(mod+'.lean')).write_text('\n'.join('import '+v for v in imports)+'\n\n/-! '+doc+' -/\nnamespace '+ns+'\n'+header+'\n'+'\n'.join(body)+'\nend '+ns+'\n')
    prefix='E827UpperOrderGlobalRUP'
    t=[f'def C{i} (P : Nat → Prop) : Prop := {typ(i)}' for i in ids]
    for name,gi in groups.items():
        t.append(f'\nstructure {name} (P : Nat → Prop) : Prop where')
        t.extend(f'  c{i} : C{i} P' for i in gi)
    save(prefix+'Types',['Init.Classical'],'Grouped original and learned clauses reachable from the final contradiction.',t)
    # Original clauses follow by ordinary boolean elimination on each individual clause.
    body=['open Std.Sat','def asImp (p : Nat → Bool) : CNF.Clause Nat → Prop',
          '  | [] => False','  | (i,true)::cs => (¬ p i = true) → asImp p cs',
          '  | (i,false)::cs => (p i = true) → asImp p cs','',
          'theorem ofEval {p : Nat → Bool} {c : CNF.Clause Nat} (h : c.eval p = true) : asImp p c := by',
          '  induction c with','  | nil => simp at h','  | cons l cs ih =>',
          '    rcases l with ⟨i, b⟩','    cases b <;> intro hi <;> apply ih <;> simpa [CNF.Clause.eval_cons,hi] using h','']
    for name,gi in groups.items():
        if not name.startswith('B'):continue
        k=int(name[1:]);body.append(f'theorem base{name} (p : Nat → Bool) (h : ∀ c ∈ rawClausesBlock{k}, c.eval p = true) :\n    {name} (fun i => p i = true) := by')
        body.append('  constructor')
        for i in gi:
            ix=(i-1)%45
            body.append(f'  · exact ofEval (h (rawClausesBlock{k}[{ix}]) (Array.getElem_mem _))')
    save(prefix+'Base',[prefix+'Types','E827UpperOrderGlobalSATData'],'Translate truth of each input block into its curried clauses.',body)
    batchnames=[]; outer={}
    for name,gi in groups.items():
        if not name.startswith('D'):continue
        nameImports=[prefix+'Types'];body=[]
        usegroup=sorted({bucket[k] for i in gi for k in H[i] if bucket[k]!=name}); outer[name]=usegroup
        for i in gi:
            refs=list(dict.fromkeys(H[i])); body.append(f'private theorem r{i} (P : Nat → Prop)')
            body.extend(f'    (c{k} : C{k} P)' for k in refs)
            body.append(f'    : C{i} P := by')
            q=D[i];env={-k:'arg'+str(j) for j,k in enumerate(q)}
            if q:body.append('  intro '+' '.join('arg'+str(j) for j in range(len(q))))
            for st,k in enumerate(H[i]):
                cl=D[k];remain=[l for l in cl if -l not in env]
                if not remain:
                    body.append(f'  exact c{k} '+' '.join(env[-l] for l in cl));break
                u,=remain;operand=' '.join('opp' if l==u else env[-l] for l in cl)
                proof=('Classical.byContradiction fun opp => ' if u>0 else 'fun opp => ')+f'c{k} '+operand
                tmp='u'+str(st)
                body.append(f'  have {tmp} : {prop(u)} := {proof}');env[u]=tmp
            body.append('')
        body.append(f'theorem derive{name} (P : Nat → Prop)')
        body.extend(f'    (h{g} : {g} P)' for g in usegroup)
        body.append(f'    : {name} P := by')
        for i in gi:
            refs=list(dict.fromkeys(H[i]))
            terms=[(f'c{k}' if bucket[k]==name else f'h{bucket[k]}.c{k}') for k in refs]
            body.append(f'  have c{i} := r{i} P '+' '.join(terms))
        body.append('  exact ⟨'+', '.join('c'+str(i) for i in gi)+'⟩')
        mod=prefix+name;batchnames.append(mod);save(mod,nameImports,'Unit propagation, reconstructed from the LRAT hints.',body)
    # Explicit fold of append keeps splitting the input formula into its blocks inexpensive.
    body=['open Std.Sat','theorem no_assignment_natural : cnf.Unsat := by',
          '  intro p','  cases h : cnf.eval p with','  | false => rfl','  | true => exfalso',
          '            have full : ∀ c ∈ rawClauses, c.eval p = true := Array.all_eq_true_iff_forall_mem.mp h']
    # dedent case using ordinary "by_contra" to avoid significant indentation below
    body=['open Std.Sat','theorem no_assignment_natural : cnf.Unsat := by',
          '  intro p','  by_contra hn','  have h : cnf.eval p = true := by simpa using hn',
          '  have full : ∀ c ∈ rawClauses, c.eval p = true := Array.all_eq_true_iff_forall_mem.mp h',
          '  let P : Nat → Prop := fun i => p i = true']
    # Recover each block with a balanced tree instead of traversing the huge concrete CNF.
    count=(base+44)//45
    body+=['  have split {a b : Array (CNF.Clause Nat)} (h : ∀ c ∈ a ++ b, c.eval p = true) :',
           '      (∀ c ∈ a, c.eval p = true) ∧ (∀ c ∈ b, c.eval p = true) :=',
           '    ⟨fun c hc => h c (Array.mem_append.mpr (.inl hc)),fun c hc => h c (Array.mem_append.mpr (.inr hc))⟩']
    full='full'
    for k in reversed(range(count)):
        nm='block'+str(k); prev='pre'+str(k)
        body.append(f'  obtain ⟨{prev},{nm}⟩ := split (b := rawClausesBlock{k}) {full}')
        full=prev
    for g in groups:
        if g.startswith('B'):
            body.append(f'  have h{g} := base{g} p block{g[1:]}')
        else:
            body.append(f'  have h{g} := derive{g} P '+' '.join('h'+v for v in outer[g]))
    end=max(H);body.append(f'  exact h{bucket[end]}.c{end}')
    # Use just the core boolean eliminator; the proof imports no math tactics.
    body[3:5]=['  cases h : cnf.eval p with','  | false => rfl','  | true =>','    exfalso']
    body[7:] = ['  '+v for v in body[7:]]
    # This formulation takes the individually proven clause blocks directly.
    # It avoids rebuilding a flattened concrete array during semantic replay.
    body+=['','theorem no_simultaneous_blocks (p : Nat → Bool)']
    body+= [f'    (block{k} : ∀ c ∈ rawClausesBlock{k}, c.eval p = true)' for k in range(count)]
    body+= ['    : False := by','  let P : Nat → Prop := fun i => p i = true']
    for g in groups:
        if g.startswith('B'):
            body.append(f'  have h{g} := base{g} p block{g[1:]}')
        else:
            body.append(f'  have h{g} := derive{g} P '+' '.join('h'+v for v in outer[g]))
    body.append(f'  exact h{bucket[end]}.c{end}')
    save(prefix,[prefix+'Base',*batchnames],'Direct natural-deduction proof that the ordinary order CNF is unsatisfiable.',body)
    print(f'{len(ids)} live clauses, {len(learned)} derived clauses, {sum(len(H[i]) for i in learned)} propagation hints, {len(batchnames)} batches')
if __name__=='__main__':
    arg=ArgumentParser(description=__doc__);arg.add_argument('--input',type=Path,required=True);arg.add_argument('--output',type=Path,required=True)
    a=arg.parse_args();export(a.input,a.output)
