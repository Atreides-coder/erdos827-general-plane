"""Export the ordinary seven-parameter sign chamber certificate to Lean.

The input files are produced by check_order.py. Each section is kept small
so the elaborator can check constants without huge nested array literals.
"""
from pathlib import Path
from argparse import ArgumentParser
import json
from itertools import combinations
import order_support as O
import order_cycles as Y

def chunks(seq,n):
    return [seq[i:i+n] for i in range(0,len(seq),n)]

def arr(seq):return '#['+', '.join(seq)+']'
def ls(seq):return '['+', '.join(seq)+']'
def boo(b):return 'true' if b else 'false'
def lit(k):return f'({abs(k)-1},{boo(k>0)})'
def emit_chunks(lines,key,typ,items,chunk=45):
    names=[]
    for i,part in enumerate(chunks(items,chunk)):
        name=f'{key}Block{i}'
        lines.append(f'def {name} : Array ({typ}) := '+arr(part)+'\n')
        names.append(name)
    lines.append(f'def {key} : Array ({typ}) := '+arr(names)+'.foldl (· ++ ·) #[]\n')

def sat(args):
    clauses=[list(map(int,line.split()))[:-1] for line in (args.input/'seven-order.cnf').read_text().splitlines()[1:]]
    reason=json.loads((args.input/'seven-order-reasons.json').read_text())
    assert len(reason)==len(clauses)==2883
    content=['import Std.Sat.CNF.Basic\n',
             '/-! The propositional certificate for the ordinary sign chambers. -/\n',
             'namespace E827Upper.Ordinary\nopen Std.Sat\n',
             'set_option maxRecDepth 20000\nset_option maxHeartbeats 0\n']
    emit_chunks(content,'rawClauses','CNF.Clause Nat',[ls(map(lit,c)) for c in clauses])
    content.append('def cnf : CNF Nat := ⟨rawClauses⟩\n')
    content.append('end E827Upper.Ordinary\n')
    (args.output/'E827UpperOrderGlobalSATData.lean').write_text('\n'.join(content))
    (args.output/'E827UpperOrderGlobalSAT.lean').write_text('''import E827UpperOrderGlobalRUP

/-! Unsatisfiability by replay of the LRAT unit-propagation hints. -/
namespace E827Upper.Ordinary
open Std.Sat
set_option maxRecDepth 1000000
set_option maxHeartbeats 0
theorem no_assignment : cnf.Unsat := RUP.no_assignment_natural
end E827Upper.Ordinary
''')

def lookup(args):
    qa={q:i for i,q in enumerate(O.Q)}
    up=[]
    for q in O.Q:
        for j in range(4):
            v=list(q);v[j]+=1
            if v[-1]<7 and len(set(v))==4:up.append((qa[q],qa[tuple(v)]))
    pair=lambda v:f'({v[0]},{v[1]})'
    pairs=lambda v:ls(map(pair,v))
    content=['import E827UpperOrderGlobalTypes\n',
             '/-! Lexicographic indexing tables for the ordinary order certificate. -/\n',
             'namespace E827Upper.Ordinary\nset_option maxRecDepth 20000\n']
    content.append('def upTable : List (Nat × Nat) := '+pairs(up))
    content.append('def rowQuadTable : Array (List Nat) := '+arr(ls(str(qa[q]) for q in combinations(f,4)) for f in O.FIVE))
    content.append('def swapTable : Array (List (Nat × Nat)) := '+arr(pairs(row) for row in O.E))
    opts=list(Y.opts.values())
    content.append('def equalityTable : Array (Nat × Nat) := '+arr(pair(w[0]) for w in opts))
    content.append('def transferTable : Array (List (Nat × Nat)) := '+arr(pairs(w[1]) for w in opts))
    content.append('def tables : Lookup := ⟨upTable,rowQuadTable,swapTable,equalityTable,transferTable⟩')
    content.append('def hardMasks : List Nat := [34293612544,34327166976,34327199744,34343976960,34352390144,34327200256,34352382464,34352390656,34352390912,34352391040]')
    content.append('end E827Upper.Ordinary\n')
    (args.output/'E827UpperOrderGlobalLookup.lean').write_text('\n\n'.join(content))

def reasons(args):
    clauses=[list(map(int,line.split()))[:-1] for line in (args.input/'seven-order.cnf').read_text().splitlines()[1:]]
    rs=json.loads((args.input/'seven-order-reasons.json').read_text())
    out=[]
    for c,r in zip(clauses,rs,strict=True):
        if r[0]=='upward': out.append(f'.up {abs(c[0])-1} {c[1]-1}')
        elif r[0]=='five':out.append(f'.row {r[1]}')
        elif r[0]=='homogeneous':out.append(f'.hom {abs(c[0])-36} {boo(c[1]<0)}')
        elif r[0]=='exclude_survivor':out.append(f'.exception {r[1]}')
        elif r[0]=='cycle':
            es=r[1]
            k=next(i for i,e in enumerate(es) if e[2]);es=es[k:]+es[:k]
            def tag(e):return '('+lit(e[3])+f',({e[0]},{e[1]},{boo(e[2])}))'
            out.append('.cycle '+tag(es[0])+' '+ls(map(tag,es[1:])))
        else:raise ValueError(r)
    content=['import E827UpperOrderGlobalRules\n','/-! Extracted order-cycle witnesses and finite consistency checks. -/\n','namespace E827Upper.Ordinary\nset_option maxRecDepth 20000\nset_option maxHeartbeats 0\n']
    emit_chunks(content,'justifications','Rule',out)
    content.append('end E827Upper.Ordinary\n')
    (args.output/'E827UpperOrderGlobalReasons.lean').write_text('\n'.join(content))

def blocks(args):
    content=['import E827UpperOrderGlobalBlock','import E827UpperOrderGlobalReasons','import E827UpperOrderGlobalSATData',
             '/-! Every static clause passes its rule check in the Lean kernel. -/',
             'namespace E827Upper.Ordinary','set_option maxHeartbeats 0','set_option maxRecDepth 100000']
    for i in range(65):
        content.append(f'theorem ok{i} : validBlock justificationsBlock{i}.toList rawClausesBlock{i}.toList = true := by decide +kernel')
    (args.output/'E827UpperOrderGlobalChecks.lean').write_text('\n\n'.join(content+['end E827Upper.Ordinary','']))
    content=['import E827UpperOrderGlobalChecks','import E827UpperOrderGlobalSAT',
             '/-! Every feasible real order model belongs to one of ten exceptional sign patterns. -/',
             'namespace E827Upper.Ordinary','set_option maxRecDepth 100000','set_option maxHeartbeats 0',
             'theorem hard_of_world {p : Nat → Bool} {s : Nat → ℝ} (hs : World tables p s) : IsHard p := by',
             '  by_contra hn','  exact RUP.no_simultaneous_blocks p']
    for i in range(65):
        content.append(f'    (soundBlock hs hn _ _ ok{i})')
    content+=['end E827Upper.Ordinary','']
    (args.output/'E827UpperOrderGlobal.lean').write_text('\n'.join(content))
if __name__=='__main__':
    parser=ArgumentParser(description=__doc__)
    parser.add_argument('--input',type=Path,required=True)
    parser.add_argument('--output',type=Path,required=True)
    args=parser.parse_args()
    sat(args)
    lookup(args)
    reasons(args)
    blocks(args)
