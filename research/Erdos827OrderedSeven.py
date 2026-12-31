"""Check the ordered seven-point lemma using integer arithmetic only.

python3 Erdos827OrderedSeven.py
Optional certificate generation needs highspy and numpy. Numerical answers are
used only to locate integer contradictions, which the checker verifies exactly.
"""
from itertools import combinations
from math import gcd,lcm
from fractions import Fraction
from collections import Counter
import json,sys
from pathlib import Path
C=combinations
V=range(7)
E=list(C(V,2))
T=list(C(V,3))
Q=list(C(V,4))
def edge(a,b):
 return E.index(tuple(sorted((a,b))))
def idx(a,b,p):
 return T.index(tuple(sorted((a,b,p))))
def opt(q,p):
 a,b,c,d=q
 return (idx(a,d,p),idx(b,c,p))
ROW=[tuple(opt(q,p) for p in V if p not in q) for q in Q]
WIN=[tuple(opt([x for x in w if x!=p],p) for p in w) for w in C(V,5)]
def vec(*terms):
 return tuple(sum(c for j,c in terms if j==i) for i in range(len(E)))
def lin(q,r):
 return vec(*[(edge(x,y),sgn) for t,sgn in ((T[q],1),(T[r],-1)) for x,y in C(t,2)])
def scale(w,n):
 return tuple(n*a for a in w)
FORMS=[];EQ=set()
def reg(f,eq=False):
 i=len(FORMS)
 FORMS.append(f)
 if eq:EQ.add(i)
 return i
ORDER=[]
for i,j in E:
 if j<6:ORDER.append(reg(vec((edge(i,j+1),1),(edge(i,j),-1))))
 if i+1<j:ORDER.append(reg(vec((edge(i+1,j),1),(edge(i,j),-1))))
TIES=[];SIDE=[];THIRD=[];PT=[]
for (a,b,c,d),r in zip(Q,ROW):
 TIES.append([reg(lin(i,j),True) for i,j in r])
 SIDE.append(reg(vec((edge(a,d),1),(edge(b,c),-1))))
 THIRD.append([reg(scale(lin(i,j),-1 if k==1 else 1)) for k,(i,j) in enumerate(r)])
 PT.append(tuple(reg(vec((edge(u,v),1),(edge(w,x),1),(edge(a,c),-1),(edge(b,d),-1))) for u,v,w,x in [(a,b,c,d),(a,d,b,c)]))
def initial():
 return [sum(1<<j for j,t in enumerate(T) if all(a<=b for a,b in zip(s,t))) for s in T]
def merge(z,i,j):
 # Add the two comparisons i <= j and j <= i to a transitively closed relation.
 assert not(z[i]>>j&1 or z[j]>>i&1)
 b=(1<<i)|(1<<j)
 u=z[i]|z[j]
 return [w|u if w&b else w for w in z]
def leaves(z,stats):
 stats['visited']+=1
 best=None
 for w in WIN:
  if any(z[i]==z[j] for i,j in w):continue
  candidates=[(i,j) for i,j in w if not(z[i]>>j&1 or z[j]>>i&1)]
  if not candidates:stats['order']+=1;return
  if best is None or len(candidates)<len(best):best=candidates
 if best is not None:
  for i,j in best:yield from leaves(merge(z,i,j),stats)
  return
 active=set(ORDER)
 for h,r in enumerate(ROW):
  hits=[j for j,(a,b) in enumerate(r) if z[a]==z[b]]
  if len(hits)==3:stats['triple']+=1;return
  for j in hits:active.add(TIES[h][j])
  if len(hits)==2:
   active.add(SIDE[h])
   active.add(THIRD[h][3-sum(hits)])
 stats['leaf']+=1
 yield tuple(sorted(active))
def verify_tree(tree,stats):
 # A leaf gives an integer combination of valid equalities and strict inequalities.
 # A branch gives both alternatives in a strict Ptolemy disjunction.
 if type(tree) is not list or not tree:raise ValueError('bad node')
 if type(tree[0]) is int:
  q,left,right=tree
  assert 0<=q<len(Q)
  stats['pt']+=1
  return (verify_tree(left,stats)-{PT[q][0]}) | (verify_tree(right,stats)-{PT[q][1]})
 w=[0]*len(E);positive=False;used=set()
 for h,c in tree:
  assert type(c) is int and type(h) is int and 0<=h<len(FORMS) and c!=0
  if h not in EQ:
   assert c>0
   positive=True
  used.add(h)
  for i,a in enumerate(FORMS[h]):w[i]+=c*a
 assert positive and not any(w)
 stats['farkas']+=1
 return used
def solve_tree(active):
 import numpy as np,highspy
 R=sorted(active);m=len(R);n=len(E)
 H=highspy.Highs();H.silent();H.setOptionValue('threads',1);H.setOptionValue('presolve','off')
 inf=highspy.kHighsInf
 H.addVars(n,np.full(n,-inf),np.full(n,inf))
 A=np.asarray([FORMS[i] for i in R],dtype=float);rr,cc=np.nonzero(A)
 lower=np.array([0.0 if i in EQ else 1.0 for i in R]);upper=np.where(lower==0.,0.,inf)
 st=np.searchsorted(rr,np.arange(len(R)),side='left').astype(np.int32)
 H.addRows(m,lower,upper,len(rr),st,cc.astype(np.int32),A[rr,cc])
 H.run()
 if H.getModelStatus()==highspy.HighsModelStatus.kInfeasible:
  _,ok,y=H.getDualRay();assert ok
  r=[(R[i],Fraction(float(y[i])).limit_denominator(1000000)) for i in range(len(R)) if abs(y[i])>1e-9]
  d=lcm(*(c.denominator for _,c in r))
  a=gcd(*(int(c*d) for _,c in r))
  t=[[i,int(c*d)//a] for i,c in r];verify_tree(t,Counter());return t
 assert H.getModelStatus()==highspy.HighsModelStatus.kOptimal
 x=np.asarray(H.getSolution().col_value)
 for q,(a,b) in enumerate(PT):
  if max(np.dot(FORMS[a],x),np.dot(FORMS[b],x))<1e-7:
   assert a not in active and b not in active
   return [q,solve_tree(active|{a}),solve_tree(active|{b})]
 raise ValueError(('feasible',x))
def main():
 if not __debug__:raise RuntimeError('Run without -O')
 data=Path(__file__).with_suffix('.json')
 gen=len(sys.argv)>1 and sys.argv[1]=='generate'
 stats=Counter()
 items=sorted(set(leaves(initial(),stats)),key=lambda a:(len(a),a))
 print('search',stats,'distinct',len(items),flush=True);stats=Counter()
 todo=[set(a) for a in items];trees=[] if gen else json.loads(data.read_text())
 if gen:
  for i,r in enumerate(todo):
   if r is None:continue
   tree=solve_tree(r);used=verify_tree(tree,stats);assert used<=r
   trees.append(tree)
   for j,a in enumerate(todo):
    if a is not None and used<=a:todo[j]=None
  data.write_text(json.dumps(trees,separators=(',',':'))+'\n')
 else:
  for t in trees:
   used=verify_tree(t,stats)
   todo=[r for r in todo if not used<=r]
 assert not any(todo)
 print('validated',len(trees),'trees',stats)
if __name__=='__main__':main()
