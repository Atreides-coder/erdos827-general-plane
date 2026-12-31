"""Pack a portable certificate in the discovery directory from its three intermediate files."""
from pathlib import Path
import z3,gzip,json
import sys
p=Path(sys.argv[1]);d=p
M=int(sys.argv[2]) if len(sys.argv)>2 else 34327199744;forms=json.loads((p/f'forms-{M}.json').read_text());cs=json.loads((p/f'farkas-{M}.json').read_text())
aa=z3.parse_smt2_file(str(p/f'theory-{M}.smt2'))
true=2*len(forms)+1; gates=[];uniq={};known={}
def gate(op,aa):
 aa=tuple(aa);key=(op,aa)
 if key not in uniq:
  uniq[key]=true+1+len(gates);gates.append([op,list(aa)])
 return uniq[key]
def visit(a):
 if a.get_id() in known:return known[a.get_id()]
 if z3.is_true(a):v=true
 elif z3.is_false(a):v=-true
 elif z3.is_not(a):v=-visit(a.arg(0))
 elif z3.is_and(a) or z3.is_or(a):v=gate('and' if z3.is_and(a) else 'or',map(visit,a.children()))
 elif z3.is_implies(a):v=gate('or',[-visit(a.arg(0)),visit(a.arg(1))])
 elif z3.is_eq(a):
  u,w=map(visit,a.children());v=gate('and',[gate('or',[-u,w]),gate('or',[u,-w])])
 elif z3.is_const(a):
  n=str(a.decl().name());assert n[0] in 'np' and n[1:].isdigit();v=2*int(n[1:])+1+(n[0]=='p')
 else:raise ValueError(a)
 known[a.get_id()]=v;return v
inputs=[visit(a) for a in aa[:len(__import__("hard_inputs").model(M))]]
payload={'mask':M,'inputs':inputs,'forms':forms,'gates':gates,'conflicts':cs}
(d/f'hard{M}.json.gz').write_bytes(gzip.compress(json.dumps(payload,separators=(',',':')).encode(),compresslevel=9,mtime=0))
print(len(gates),len(inputs),(d/f'hard{M}.json.gz').stat().st_size)
