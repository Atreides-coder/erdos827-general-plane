from Erdos827SquareFlag import formula
from pysat.solvers import Solver
from time import perf_counter
from hashlib import sha256
from pathlib import Path
from sys import argv
for mode,lo in [('pure',8),('mixed',5)]:
 for n in range(lo,14):
  if len(argv)>2 and n<int(argv[2]):continue
  label=f'{mode}{n}'
  fn=f'{label}.cnf'
  f=formula(n,mode=='pure')
  f.to_file(fn)
  a=perf_counter()
  print(label,f.nv,len(f.clauses),sha256(Path(fn).read_bytes()).hexdigest(),flush=True)
  with Solver(name=argv[1],bootstrap_with=f.clauses) as s:
   r=s.solve()
   print(label,'UNSAT'if r==False else 'SAT OR UNKNOWN',round(perf_counter()-a,3),flush=True)
   assert r==False
