"""Extract which witness and sign assumptions are used by concrete strict cycles."""
import collections, itertools, time
import order_support
from functools import cache
g=vars(order_support);Q=g['Q'];TI=g['TR'];FS=g['FIVE'];C=g['CAND'];n=35;I=list(range(7));masks=g['ideals'](0,0)
opts={};opids={};qt={};cworld=[]
for f,row in enumerate(C):
 for o,w in enumerate(row):
  ident=36+len(opts);opts[ident]=w;opids[(f,w)]=ident
  (a,b),ex,p,q,sg=w
  cworld.append([(a,b,False,-ident),(b,a,False,-ident)]+[(a,b,True,-ident) for a,b in ex])
def bid(m):
 return [(a,b,True,-i-1) if m>>i&1 else (b,a,True,i+1) for i,gg in enumerate(g['E']) for a,b in gg]
def path(eq,ed): return g['closure'](ed,eq)
def build(m):
 rr=[[opids[f,w] for w in opts] for f,opts in enumerate(g['filtered'](m))]
 old=bid(m);Qw=[];EE=[(a,b) for a,b,s,id in old]; openleaf=False
 def rec(rows,ed,eq,ed4):
  nonlocal openleaf
  if openleaf:return
  state=g['closure'](ed,eq);assert state
  rep,reach=state
  if not rows:openleaf=True;return
  def valid(w):
   a,b=opts[w][0];a,b=rep[a],rep[b]
   if reach[b]>>a&1 or reach[a]>>b&1:return False
   for u,v in opts[w][1]:
    u,v=rep[u],rep[v]
    if u==v or reach[v]>>u&1:return False
   return True
  # Choose the row having the fewest options remaining viable.
  _,rrr=min((sum(valid(w) for w in row),j) for j,row in enumerate(rows)); nr=rows[:rrr]+rows[rrr+1:]
  adj=[[] for _ in range(n)]
  for e in ed4:adj[e[0]].append(e)
  def shortest(w):
   best=None
   for e in cworld[w-36]:
    a,b,s,id=e;u,v=rep[a],rep[b]
    if (reach[v]>>u&1) or (s and u==v):
     st=(b,False);queue=collections.deque([st]);pr={st:None}
     while queue:
      o,strict=z=queue.popleft()
      if o==a and (strict or s):
       ee=[e]
       while pr[z] is not None:z,lk=pr[z];ee.append(lk)
       core=frozenset(t[3] for t in ee)
       if best is None or len(core)<len(best[0]):best=core,tuple([ee[0]]+list(reversed(ee[1:])))
       break
      for t in adj[o]:
       y=(t[1],t[2] or strict)
       if y not in pr:pr[y]=(z,t);queue.append(y)
   assert best
   return best
  for w in rows[rrr]:
   if valid(w):
    (a,b),es,*_=opts[w];new=ed4+cworld[w-36]
    if g['closure'](ed+list(es),eq+[(a,b)]) is None:
     # There is a cycle using more than one new fact; extract any strict one.
     local=[[] for _ in range(n)]
     for e in new:local[e[0]].append(e)
     for e in cworld[w-36]:
      a,b,s,_=e;start=(b,False);todo=collections.deque([start]);pr={start:None};core=None
      while todo:
       u,st=z=todo.popleft()
       if u==a and (s or st):
        cc={e[3]}; ccpath=[]
        while pr[z] is not None:z,l=pr[z];cc.add(l[3]);ccpath.append(l)
        ccpath=[e]+list(reversed(ccpath));core=frozenset(cc);break
       for l in local[u]:
        y=l[1],l[2] or st
        if y not in pr:pr[y]=(z,l);todo.append(y)
      if core:Qw.append((core,tuple(ccpath)));break
     else:raise ValueError('bad cycle')
    else:rec(nr,ed+list(es),eq+[(a,b)],new)
   else:Qw.append(shortest(w))
 rec(rr,EE,[],old);return openleaf,Qw
