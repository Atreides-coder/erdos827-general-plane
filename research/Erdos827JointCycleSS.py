"""Finite-field check for the regular locus only, not a lifting claim.
Run with python-flint 0.9.0, either sign +1 or -1, assertions enabled.
"""
import flint
import itertools as it
import sys
from Erdos827SingularCenters import make, P
mod=1000003
p,K,J,eps=2,4,8,int(sys.argv[1])
assert __debug__ and eps in (-1,1) and mod==P
R=flint.nmod_mpoly_ctx.get(('r','t','q'),mod)
r,t,q=R.gens()
one=r*0+1
cd=make(p,K,J)
print("epsilon",eps,"c,d",cd)
A=p**2*(K+J); B=K-J-p; C=p**3*(1-p*(K-J))
E=eps*J; H=E-K
a=q+H; b=q+E*(q*q+1)+K*(q*q-1); b1=b-2*K*(q*q-1); c=K*q*(q+E*(q*q+1)); V=q*(1+q*H); D=b*b-4*a*c
loc={'x':(one*0,one*0,one),'l':(one,one,one)}
for i,Y in zip('cd',cd):loc[i]=(*[v*one for v in Y],one)
for i,sgn in zip('ef',(1,-1)):loc[i]=(V*(b+sgn*r),a*(b1-sgn*r),2*a*V)
T=B*t+C-A*(t-1)
loc['u']=(t*T,T,B*t*t+C)
def reduce(s):return s%(r*r-D)
def norm(s):
 s=reduce(s)
 m=s.subs({'r':0})
 if m==s:return m
 return m*m-((s-m)//r)**2*D
bad={}
def clean(s):
 if s.is_constant():return s
 return s*pow(int(s.leading_coefficient()),-1,mod)
def fail(s):
 s=norm(s)
 assert not s.is_zero()
 for p,e in s.factor()[1]:bad[str(clean(p))]=clean(p)
 return s
for s in [a,V,D,loc['u'][2]]:fail(s)
for (z,w,m),(Z,W,M) in it.combinations(loc.values(),2):
 for s in [z*M-Z*m,w*M-W*m]:fail(s)
def matdet(l):
 (z,w,m),(Z,W,M),(j,k,L)=l
 return reduce(z*(W*L-M*k)+w*(M*j-Z*L)+m*(Z*k-W*j))
def circum(U):
 l=[loc[i] for i in U]
 prod=one
 det=matdet(l)
 fail(det)
 for (z,w,m),(Z,W,M) in it.combinations(l,2):
  prod=reduce(prod*(z*M-Z*m)*(w*M-W*m))
 for z,w,m in l:det=reduce(det*m)
 return -prod,reduce(det*det)
vals={''.join(w):circum(w) for w in it.combinations(loc,3)}

def cross(z,w):return reduce(z[0]*w[2]-z[2]*w[0])
for a0,b0,c0,d0 in it.combinations(loc.values(),4):
  def crossdiff(j):
    ll=[(u[j],u[1-j],u[2]) for u in [a0,b0,c0,d0]]
    a1,b1,c1,d1=ll
    return reduce(cross(a1,c1)*cross(b1,d1)),reduce(cross(a1,d1)*cross(b1,c1))
  n,d0a=crossdiff(0)
  m,d1a=crossdiff(1)
  fail(n*d1a-m*d0a)
for u,(n,d) in vals.items():
 for v0,forbidden in ((K,['xcd','xef']),(J,['lcd','lef'])):
    if u not in forbidden:fail(n-d*v0*v0)
def dist(W):return [i for i in vals if set(i)<=set(W)]
def cond(W):
 rows={}
 for u,v in it.combinations(dist(W),2):
    if 'u' not in u+v:continue  # A suitable old face is good (see text).
    A,B=vals[u]
    C,D=vals[v]
    f=norm(A*D-B*C)
    assert not f.is_zero(),(u,v)
    for p,e in f.factor()[1]:
      p=clean(p)
      if str(p) not in bad:
        rows[str(p)]=p
 return rows
windows=('xcefu','lcefu','cdefu','xlceu','xldeu','xdefu','ldefu')
rows=[cond(W) for W in windows]
for W,row in zip(windows,rows):
    print(W,'factors',len(row),'max t,q degrees',
          max(f.degrees()[1] for f in row.values()),
          max(f.degrees()[2] for f in row.values()))
assert not set.intersection(*map(set,rows))
# A true root in the regular locus survives the following eliminations.
# Each window only asks for some sign of r. Keeping those sign choices
# independent relaxes the conditions and is sufficient for exclusion.
def uni(f):
 assert not f.is_zero()
 d=[0]*(f.degrees()[2]+1)
 for (i,j,k),w in f.to_dict().items():
  assert i==j==0
  d[k]=int(w)
 return flint.nmod_poly(d,mod)
factors={}
for i,(a,x) in enumerate(sorted(rows[0].items(), key=lambda kv:kv[1].degrees())):
 g=None
 for j in [6,5,4,1,3,2]:
  if a in rows[j]:continue
  rset=[uni(x.resultant(y,'t')) for y in rows[j].values()]
  if g is None:
   g=flint.nmod_poly([1],mod)
   for rr in rset:g*=rr//g.gcd(rr)
  else:
   tmp=flint.nmod_poly([1],mod)
   for rr in rset:
    rr=rr.gcd(g)
    tmp*=rr//tmp.gcd(rr)
   g=tmp
  if g.degree()==0:break

 assert g is not None and not g.is_zero()
 for zz,k in g.factor()[1]:
    factors[str(zz)]=zz
print('distinct',len(factors),'projection',sum(f.degree() for f in factors.values()))
for z in sorted(factors.values(),key=str):
 FP=flint.fq_default_ctx(modulus=flint.fmpz_mod_poly_ctx(mod)([int(k) for k in z.coeffs()]),fq_type='FQ_NMOD')
 R1=flint.fq_default_poly_ctx(FP)
 def specialize(P):
    y=P.to_dict()
    z=[{} for i in range(P.degrees()[1]+1)]
    for (i,j,k),v in y.items():
        assert i==0
        z[j][k]=int(v)
    return R1([FP([d.get(i,0) for i in range(max(d,default=0)+1)]) for d in z])
 H=R1.zero()
 for row in rows:
    W=R1.one()
    for h in row.values():
        W*=specialize(h)
    H=H.gcd(W)
    if H.is_one():break
 degree=H.degree()
 assert degree >= 0
 for cond in bad.values():
    u=specialize(cond)
    while H.degree()>0:
        d=H.gcd(u)
        if d.degree()==0:break
        H=H//d
 print('q factor',str(z),'gcd',degree,'legal',H.degree())
 assert H.degree()==0

