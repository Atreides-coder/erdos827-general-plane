# Independent branch traversal. All the linear forms are rebuilt on a different edge basis.
from itertools import combinations as co
from pathlib import Path
from collections import Counter
import json
if not __debug__:raise RuntimeError("run without -O")
V=tuple(range(7));power=lambda k:list(co(V,k));E=power(2);T=power(3)
def atom(e):return tuple(int(tuple(sorted(e))==h) for h in E[::-1])
def delta(*xs):
 return tuple(sum(u) for u in zip(*xs))
def minus(x):return tuple(-a for a in x)
def compare(x,y):return delta(x,minus(y))
def score(t):return delta(*(atom(k) for k in co(t,2)))
def pair(q,p):
 a,b,c,d=q
 return tuple(T.index(tuple(sorted((*g,p)))) for g in [(a,d),(b,c)])
forms=[]; eq=set()
def add(x):
 forms.append(x);return len(forms)-1
for i,j in E:
 if j!=6:add(compare(atom((i,j+1)),atom((i,j))))
 if j!=i+1:add(compare(atom((i+1,j)),atom((i,j))))
base=len(forms);pcols=[];tables=[]
for q in power(4):
 a,b,c,d=q;r=[pair(q,p) for p in sorted(set(V)-set(q))]
 ids=[]
 for x,y in r:
  h=add(compare(score(T[x]),score(T[y])));eq.add(h);ids.append(h)
 side=add(compare(atom((a,d)),atom((b,c))))
 th=[add(minus(forms[h]) if j==1 else forms[h]) for j,h in enumerate(ids)]
 pt=[]
 for pair1,pair2 in [((a,b),(c,d)),((a,d),(b,c))]:
  pt.append(add(compare(delta(atom(pair1),atom(pair2)),delta(atom((a,c)),atom((b,d))))))
 pcols.append(pt);tables.append((r,ids,side,th))
def need(t):
 if isinstance(t[0],int):
  e,a,b=t
  return need(a).difference([pcols[e][0]])|need(b).difference([pcols[e][1]])
 sm=tuple(sum(w*forms[i][j] for i,w in t) for j in range(len(E)))
 assert not any(sm) and sum(i not in eq for i,w in t)>0
 assert all(isinstance(w,int) and (i in eq or w>0) for i,w in t)
 return set(i for i,w in t)
tree=json.loads(Path(__file__).with_name('Erdos827OrderedSeven.json').read_text());units=[need(t)-set(range(base)) for t in tree]

pairs=list(reversed([[pair(tuple(x for x in w if x!=p),p) for p in w] for w in power(5)]))
used=set()
# use a different method for closure in every state, keeping only the partition
parents=[(i,j) for i,u in enumerate(T) for j,v in enumerate(T) if sum(v)==sum(u)+1 and all(x<=y for x,y in zip(u,v))]
counter=Counter()
def dfs(lab):
 if lab in used:return
 used.add(lab)
 active=set()
 for r,ids,side,th in tables:
  free=[]
  for j,(a,b) in enumerate(r):
   if lab[a]==lab[b]:active.add(ids[j])
   else:free.append(j)
  if not free:counter['three']+=1;return
  if len(free)==1:active.update((side,th[free[0]]))
 win=[]
 for p in pairs:
  if any(lab[a]==lab[b] for a,b in p):continue
  win.append(p)
 if not win:
  assert any(x<=active for x in units),lab
  counter['proved']+=1;return
 rel={i:set() for i in lab}
 for x,y in parents:rel[lab[x]].add(lab[y])
 for i in rel:
  for j in rel:
   if i in rel[j]:rel[j]|=rel[i]
 assert not any(i in r for i,r in rel.items())
 best=min(([ (lab[a],lab[b]) for a,b in p if lab[a] not in rel[lab[b]] and lab[b] not in rel[lab[a]]] for p in win),key=len)
 if not best:counter['order']+=1
 for x,y in best:
  dfs(tuple(min(x,y) if i in (x,y) else i for i in lab))
dfs(tuple(range(35)))
print(counter,len(used))
