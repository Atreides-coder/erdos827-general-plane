"""Export normalized arithmetic theory clauses. Supply the discovery output directory."""
import sys,json,itertools,collections,time,math
from pathlib import Path
import z3

P=Path(sys.argv[1]);m=int(sys.argv[2]) if len(sys.argv)>2 else 34327199744;stem=str(m)
forms=json.loads((P/f'forms-{stem}.json').read_text())
alls=z3.parse_smt2_file(str(P/f'theory-{stem}.smt2'));th=alls[len(__import__("hard_inputs").model(m)):len(alls)-len(forms)];print('raw',len(th),'vars',len(forms),flush=True)

def join(a,b):
 out=set()
 for x in a:
  for y in b:
   s=x|y
   if not any(-k in s for k in s):out.add(s)
 return out
def clauses(a,p=True):
 if z3.is_true(a):return set() if p else {frozenset()}
 if z3.is_false(a):return {frozenset()} if p else set()
 if z3.is_not(a):return clauses(a.arg(0),not p)
 if z3.is_or(a) or z3.is_and(a):
  if z3.is_and(a)==p:return set().union(*(clauses(v,p) for v in a.children()))
  c={frozenset()}
  for v in a.children():c=join(c,clauses(v,p))
  return c
 if z3.is_const(a):
  name=str(a.decl().name());assert name[0] in 'pn' and name[1:].isdigit(),name
  i=2*int(name[1:])+1+(name[0]=='p');return {frozenset([i if p else -i])}
 raise ValueError(a)
cc=set().union(*(clauses(a) for a in th))
print('unique clauses',len(cc),'sizes',collections.Counter(map(len,cc)),'max const',max(abs(v[-1]) for v in forms),flush=True)
(P/f'clauses-{stem}.json').write_text(json.dumps([sorted(c) for c in sorted(cc,key=lambda z:(len(z),sorted(z)))]))
