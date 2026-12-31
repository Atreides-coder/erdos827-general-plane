"""Rational univariate gcd or cyclotomic-field standard bases.
Input is the surviving rows of Erdos827SevenCompatibility.cpp.
"""
from itertools import combinations,product
from collections import Counter
from Erdos827SixOverlap import shorten


def setup():
 e=[(i,j) for i in range(3) for j in range(i+1,7)] +[(3,5),(3,4)]
 def D(a,b):
  if (a,b)==(4,6):return 15
  if (a,b)==(5,6):return 16
  if a>b:return D(b,a)
  if (a,b) in e:return e.index((a,b))
  return -1
 G=set()
 cond=[]
 for i in range(7):
  for j,k in combinations(set(range(7))-{i},2):
   if min(D(i,j),D(i,k))>=0:G.add((D(i,j),16,D(i,k),16))
 for a,b,c,d in combinations(range(7),4):
  pairs=[(D(a,b),D(c,d)),(D(a,c),D(b,d)),(D(a,d),D(b,c))]
  for x,y in combinations(pairs,2):
   if min(x+y)>=0:G.add(x+y)
  if all(min(x)>=0 for x in pairs):
   cond.append(tuple((D(a,u),D(u,v),D(a,b),D(b,u),D(a,v),D(b,v)) for u,v in [(c,d),(d,c)]))
 for i in range(3):
  cond.append(((D(i,3),D(i,5),16,D(i,4),15,D(i,6)),(D(i,4),D(i,6),16,D(i,3),15,D(i,5))))
 return G,cond
G,cond=setup()
def un(s):
 a=list(map(int,s.split()))
 h,n=a[4:6]
 L=a[6:-1]+[0]*(h+1)
 return h,n,{i:(L[k],tuple(L[k+1:k+h+1]))for i,k in enumerate(range(0,len(L),h+1))}
from math import gcd
from itertools import combinations
import subprocess,sys
from flint import fmpz_poly
from collections import defaultdict
def make(h,n,E):
 names='xyzt'
 def mon(t):
  m,v=t
  if n<=2:c='-' if m%n else ''
  else: c='w^%d*'%(m%n) if m%n else ''
  return c+('*'.join(names[j]+('^%d'%k if k>1 else '') for j,k in enumerate(v) if k) or '1')
 def pair(i,j):
  return (E[i][0]+E[j][0])%n,tuple(a+b for a,b in zip(E[i][1],E[j][1]))
 def pol(D):
  D={k:v for k,v in D.items() if v}
  if not D:return '0'
  mins=list(map(min,zip(*(x for r,x in D))))
  def f(m,c):
   if c<0:return '-'+str(-c)+'*'+m
   if c>0:return '+'+str(c)+'*'+m
  return ''.join(f(mon((r,tuple(a-b for a,b in zip(x,mins)))),c) for (r,x),c in D.items()).replace('--','+').lstrip('+')
 A=set()
 for row in cond:
  D=Counter()
  for dg,v in enumerate(row):
   for i,j,k in product(range(2),repeat=3):
    a,b,c=E[v[i]],E[v[j+2]],E[v[k+4]]
    e=(a[0]+b[0]+c[0])%n;u=tuple(x+y+z for x,y,z in zip(a[1],b[1],c[1]))
    if n==2:D[(0,u)]+=(-1)**(dg+i+j+k+e)
    else:D[(e,u)]+=(-1)**(dg+i+j+k)
  s=pol(D)
  if s!='0':
   terms=[]
   for k,j in zip(row[0][::2],row[0][1::2]):
    a,b=E[k],E[j]
    assert a!=b
    terms.append('('+pol({a:1,b:-1})+')')
   A.add((s,'*'.join(terms)))
 B=set(names[:h])
 for i,j,k,l in G:
  a,b=pair(i,j),pair(k,l)
  u=tuple(x-y for x,y in zip(a[1],b[1]))
  norm=next((i for i in u if i),0)
  if not norm:continue
  if norm<0:a,b=b,a
  B.add(pol({((a[0]-b[0])%n,a[1]):1,(0,b[1]):-1}))
 A=sorted(A,key=lambda x:(len(x),x))
 return ','.join(k for k,v in A),','.join(v for k,v in A),','.join(sorted(B,key=lambda x:(len(x),x)))
header='''
option(redSB);
option(redTail);
proc verify(ideal A,ideal C,ideal B,int no){
 int i;poly p;
 for(i=1;i<=size(A);i++){
 if(A[i]!=0 && C[i]!=0){
 p=gcd(A[i],C[i]);
 while(deg(p)>0){A[i]=A[i]/p;p=gcd(A[i],C[i]);}
 }
 }
 ideal f=std(A);
 int j;poly q;
 for(j=1;j<=size(B);j++){
 if(f[1]==1){break;}
 q=reduce(B[j],f);
 if(q==0){f=ideal(1);break;}
 if(deg(q)>0){f=std(quotient(f,ideal(q)));}
 }
 if(f[1]!=1){print("remain "+string(no)+" "+string(dim(f))+" "+string(vdim(f)));}
}
'''

from math import gcd
def process(h,n,M):
 if n==4:return False
 V=[M[i][1][0] for i in range(17)]
 P=[M[i][0] for i in range(17)]
 f=fmpz_poly()
 for c in cond:
  co=Counter()
  for dg,j in enumerate(c):
   for x in j[:2]:
    for y in j[2:4]:
     for z in j[4:]:
      co[V[x]+V[y]+V[z]]+=(-1)**(dg+(x==j[0])+(y==j[2])+(z==j[4])+P[x]+P[y]+P[z])
  co={k:v for k,v in co.items() if v}
  if co:
   L=min(co);H=max(co)
   q=[0]*(H-L+1)
   for k,v in co.items():q[k-L]=v
   f=f.gcd(fmpz_poly(q))
   if f.degree()==0:return True
 if not f:return False
 for a,b,c,d in G:
  k=abs(V[a]+V[b]-V[c]-V[d])
  if not k:continue
  z= (-1)**(P[a]+P[b]+P[c]+P[d])
  q=fmpz_poly([-z]+[0]*(k-1)+[1])
  t=f.gcd(q)
  while t.degree()>0:
   f=f//t
   if f.degree()==0:return True
   t=f.gcd(q)
 return False
def gen(h,n,lines):
 D={3:'w2+w+1',4:'w2+1',6:'w2-w+1',8:'w4+1',10:'w4-w3+w2-w+1',12:'w4-w2+1'}
 names=','.join('xyzt'[:h])
 base=header+'ring R='+('0' if n<=2 else '(0,w)')+',('+names+'),dp;\n'
 if n>2:base+='minpoly='+D[n]+';\n'
 base+='ideal A,B,C;\n'
 total=0
 def finish(rows):
  if not rows:return
  out=subprocess.check_output(['Singular','--no-rc','-q'], input=base+'\n'.join(rows)+'\nprint("done");quit;\n',text=True,stderr=subprocess.STDOUT)
  assert out.strip()=="done",out[:500]
 rows=[]
 for i,s in lines:
  _,_,E=un(s)
  if any(tuple((p[0]*d)%n for p in E.values())<tuple(p[0] for p in E.values()) for d in range(2,n) if gcd(d,n)==1):continue
  A,C,B=make(h,n,shorten(E))
  rows.append(f'A={A};C={C};B={B};verify(A,C,B,{i});')
  total+=1
  if len(rows)>=250:
   finish(rows);rows=[]
 finish(rows)
 return total

if not __debug__: raise SystemExit("Enable assertions")
assert all(i!=j for row in cond for v in row for i,j in zip(v[::2],v[1::2]))
groups=defaultdict(list)
for i,s in enumerate(open(sys.argv[1])):
 h,n=map(int,s.split()[4:6])
 groups[h,n].append((i,s))
assert sum(map(len,groups.values()))==94438
for (h,n),lines in sorted(groups.items()):
 if h==1 and n<=2:
  for i,s in lines:assert process(*un(s)),i
  print('flint', h,n,len(lines),'OK',flush=True)
 else:
  m=gen(h,n,lines)
  print('Singular',h,n,len(lines),m,'OK',flush=True)
print('No admissible seven-point table.')
