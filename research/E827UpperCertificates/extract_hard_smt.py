"""Rediscover the Boolean skeleton and arithmetic conflict clauses for the hard chamber.
Requires z3-solver 5.4.1.0. The saved certificate can be checked without Z3.
"""
from itertools import combinations as C,combinations_with_replacement as CR
from z3 import *
import time
set_param(proof=True)
import argparse
from pathlib import Path
import order_support as osup
Q=osup.Q
I=tuple(range(7))
TR=list(CR(I,3))
num={tr:i for i,tr in enumerate(TR)}
def index(u,a,b):
 return num[tuple(sorted((u,a,b)))]
def dominated(a,b):return all(x<=y for x,y in zip(a,b))
def base_edges(mask):
 negative=[q for i,q in enumerate(Q) if not(mask>>i&1)]
 positive=[q for i,q in enumerate(Q) if mask>>i&1]
 result=[]
 for a,b in CR(I,2):
  for u,v in C(I,2):
   ix=tuple(sorted((a,b,u,v)))
   if any(dominated(q,ix) for q in positive):result.append((index(u,a,b),index(v,a,b)))
   if any(dominated(ix,q) for q in negative):result.append((index(v,a,b),index(u,a,b)))
 return result
def formal_choices(mask):
 rows=[]
 for five,old_options in zip(osup.FIVE,osup.filtered(mask)):
  choices=[]
  for _,_,a,b,sg in old_options:
   t,=set(five)-set((*a,*b))
   eq=index(t,*a),index(t,*b);edges=[]
   for j in I:
    if j==t:continue
    h,k=index(j,*a),index(j,*b)
    edges.append((h,k) if (j>t)^(sg>0) else (k,h))
   choices.append((eq,edges,a,b,sg))
  rows.append(choices)
 return rows
def solve(mask,level):
 t=time.monotonic(); solver=SolverFor('QF_LRA');ids=list(CR(I,2));e={p:Real('e_%d_%d'%p) for p in ids}
 def E(i,j):return e[tuple(sorted((i,j)))]
 G=[E(i,j)+E(j,k)+E(k,i) for i,j,k in TR]
 for p,q in base_edges(mask):solver.add(G[p]<G[q])
 if level>=1:
  for a,b in C(I,2):
   for c,d in C(I,2):
    solver.add(E(a,c)+E(b,d)>E(a,d)+E(b,c))
 x=Reals('x0 x1 x2 x3 x4 x5 x6')
 if level>=2:
  solver.add([a<b for a,b in zip(x,x[1:])])
  for j,q in enumerate(Q):solver.add((1 if mask>>j&1 else -1)*sum(x[i] for i in q)>0)
 if level>=3:
  for u,v in C(I,2):
   for a,b in ids:
    U=G[index(u,a,b)];V=G[index(v,a,b)];delta=x[u]+x[v]+x[a]+x[b]
    solver.add((U<V)==(delta>0),(U==V)==(delta==0))
 if level>=4:
  for p,q in C(ids,2):
   A=sum(x[i] for i in p);B=sum(x[i] for i in q)
   solver.add((e[p]>e[q])==Or(And(A>B,A+B>0),And(A<B,A+B<0)),(e[p]==e[q])==Or(A==B,A+B==0))
 for row in formal_choices(mask):
  opts=[]
  for (a,b),es,p,q,sg in row:
   cond=[G[a]==G[b]]+[G[i]<G[j] for i,j in es]
   if level>=2:cond.append(sg*(sum(x[i] for i in p)-sum(x[i] for i in q))>0)
   opts.append(And(cond))
  solver.add(Or(opts))
 return solver, list(e.values())+list(x)

import itertools, json
from fractions import Fraction
from functools import lru_cache
from math import gcd,lcm
from collections import Counter
from pathlib import Path
parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument('--mask',type=int,default=34327199744)
parser.add_argument('--output',type=Path,required=True)
args=parser.parse_args();args.output.mkdir(parents=True,exist_ok=True)
mask=args.mask
sol,variables=solve(mask,3)
print('starting',len(sol.assertions()),flush=True)
begin=time.monotonic();r=sol.check();print('solver',r,'seconds',time.monotonic()-begin,flush=True);assert r==unsat;pf=sol.proof()
def val(t):
 if t.sort().name()!='Proof':return t
 return t.arg(t.num_args()-1)
seen=set();stack=[pf];th=[]; cc=Counter();kinds=Counter()
while stack:
 t=stack.pop()
 if t.get_id() in seen:continue
 seen.add(t.get_id()); d=t.decl().name();cc[d]+=1
 children=[w for w in t.children() if w.sort().name()=='Proof'];stack.extend(children)
 if d=='th-lemma':
  prem=[val(w) for w in children];out=val(t);th.append((prem,out));kinds[(tuple(sorted(set(w.decl().name() for w in prem))),out.decl().name())]+=1
print('Arithmetic inference nodes',len(th),flush=True)
@lru_cache(None)
def lin(t):
 d=t.decl().name();z=[Fraction(0)]*(len(variables)+1)
 if is_rational_value(t):z[-1]=t.as_fraction()
 elif t in variables:z[variables.index(t)]=1
 elif d in ('+','-'):
  for k,ch in enumerate(t.children()):
   v=lin(ch); sg=-1 if d=='-' and (t.num_args()==1 or k>0) else 1
   for i,n in enumerate(v):z[i]+=sg*n
 elif d=='*':
  q=Fraction(1);v=None
  for ch in t.children():
   if is_rational_value(ch):q*=ch.as_fraction()
   else:assert v is None;v=lin(ch)
  if v is None:z[-1]=q
  else:z=[q*n for n in v]
 else:raise ValueError((d,t))
 return tuple(z)
ids={}
@lru_cache(None)
def bo(t):
 d=t.decl().name();ch=t.children()
 if d in ('or','and','not','=>','iff') or d=='=' and ch[0].sort().kind()==Z3_BOOL_SORT:
  return {'or':Or,'and':And,'not':Not,'=>':Implies,'iff':lambda a,b:a==b,'=':lambda a,b:a==b}[d](*[bo(p) for p in ch])
 if is_true(t) or is_false(t):return t
 if d in ('<','<=','>','>=','='):
  aa=lin(ch[0]);bb=lin(ch[1]);v=[x-y for x,y in zip(aa,bb)];q=lcm(*(j.denominator for j in v));a=[int(j*q) for j in v];div=gcd(*a)
  if not div:return BoolVal(d in ('<=','>=','='))
  sgn=next(j for j in a if j)
  sign=(1 if sgn>0 else -1)
  k=tuple(sign*j//div for j in a)
  if k not in ids:ids[k]=len(ids)
  n=ids[k];neg,pos=Bool(f'n{n}'),Bool(f'p{n}')
  if sign<0:neg,pos=pos,neg
  return {'<':neg,'>':pos,'<=':Not(pos),'>=':Not(neg),'=':And(Not(neg),Not(pos))}[d]
 raise ValueError((d,t))
clauses=[bo(t) for t in sol.assertions()]
conf=[simplify(Or([Not(bo(p)) for p in prem]+[bo(out)])) for prem,out in th]
p=Solver();p.add(clauses);p.add(conf);p.add([Or(Not(Bool(f'n{i}')),Not(Bool(f'p{i}'))) for i in ids.values()])
folder=args.output
db=folder/f'theory-{mask}.smt2'
db.write_text(p.to_smt2())
(folder/f'forms-{mask}.json').write_text(json.dumps(list(ids.keys())))
print('orig',len(clauses),'th',len(set(t.get_id() for t in conf)),'atoms',len(ids),'boolean',p.check(),flush=True)
