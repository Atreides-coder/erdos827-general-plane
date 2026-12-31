"""Discover rational Farkas multipliers and verify their exact integral rescaling."""
from pathlib import Path
import json, math,sys,time
from fractions import Fraction
import numpy as np
from scipy.optimize import linprog
P=Path(sys.argv[1]);s=sys.argv[2] if len(sys.argv)>2 else '34327199744';clauses=json.loads((P/f'clauses-{s}.json').read_text());forms=json.loads((P/f'forms-{s}.json').read_text())
def vec(l):
 i=abs(l)-1;sg=(1 if i%2==0 else -1)*(1 if l>0 else -1);return [sg*x for x in forms[i//2]]
cert=[];t=time.time();bad=[]
for c in clauses:
 A=[vec(l) for l in c]
 Aeq=np.array(A,dtype=int).T;eq=np.vstack((Aeq,np.array([int(l<0) for l in c])))
 B=np.r_[np.zeros(len(forms[0])),1]
 ret=linprog(np.ones(len(c)),A_eq=eq,b_eq=B,bounds=[(0,None)]*len(c),method='highs')
 if not ret.success:bad.append(c);continue
 co=[Fraction(float(x)).limit_denominator(10000000) for x in ret.x];lc=math.lcm(*(x.denominator for x in co));cv=[int(x*lc) for x in co]
 assert all(x>=0 for x in cv) and any(l<0 and y>0 for l,y in zip(c,cv))
 assert all(sum(y*v[j] for y,v in zip(cv,A))==0 for j in range(len(forms[0])))
 cert.append([c,[(l,y) for l,y in zip(c,cv) if y]])
print(len(cert),len(bad),'maximum coefficient',max(v for _,r in cert for _,v in r),'seconds',round(time.time()-t,2),bad[:2],flush=True)
(P/f'farkas-{s}.json').write_text(json.dumps(cert,separators=(',',':')))
