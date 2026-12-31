"""Three distinct marked supports on five points. Exact QQ, needs python-flint and Singular."""
from itertools import permutations,combinations,product
from flint import fmpz_mpoly_ctx
import subprocess,sys
R=fmpz_mpoly_ctx.get(("u","v","s","t"))
u,v,s,t=R.gens()
o=R.constant(1)
V=set(range(5))
A=range(2,5)
def canon(P):
    return min(tuple(tuple(sorted(g[j] for j in P[g.index(i)-2])) for i in A)
               for a in permutations(range(2)) for b in permutations(A) for g in (a+b,))
def kind(P):
    if len(set(P))<3: return "repeated observers"
    if len({tuple(sorted(V-set(pair)-{i})) for i,pair in zip(A,P)})<3: return "repeated base"
    for x in A:
        bases=[V-{i}-set(pair) for i,pair in zip(A,P) if x in pair]
        if len(bases)==2 and bases[0]&bases[1]:return "tangent"
    return "check"
def ray(i,obs,z,w,h):
    if i in obs:
        a,b=sorted(V-{i,7-i}-set(obs))
        c,=set(obs)-{i}
        n=h*(z[a]-z[c])*(w[b]-w[c])
        d=(z[b]-z[c])*(w[a]-w[c])
    else:
        a,b=obs
        c,=set(range(3))-{a,b}
        n=(z[c]-z[a])*(z[c]-z[b])
        d=h*(w[c]-w[a])*(w[c]-w[b])
    D=h*d-n
    W=(z[b]-z[a]+h*w[a])*d-n*w[b]
    Z=z[a]*D+h*(W-w[a]*D)
    return Z,W,D
def det(rows):
    if len(rows)==1: return rows[0][0]
    return sum((-1)**i*x*det([r[:i]+r[i+1:] for r in rows[1:]]) for i,x in enumerate(rows[0]))
def data(P,alt=0):
    z=[o-1,o,u]; w=[o-1,o,v]; ds=[o]*3
    if alt==6:
        z=[o-1,o,u*(1-v)]; w=[o-1,o,1-v]; ds=[o,o,u-v]
        # 2 from 0,1 ; 3 from 0,2 ; 4 from 1,2
        # h02=u,h12=v,h03=s,h23=v/s,h14=t,h24=t/u
        z += [s*(s*u-v)*(1-v), (u-v)*(t*u-t)+t*(u*(u*(1-v)-(u-v))-t*((1-v)-(u-v)))]
        w += [(s*u-v)*(1-v), (u-v)*(t*u-t)+(u*(u*(1-v)-(u-v))-t*((1-v)-(u-v)))]
        ds += [(u-v)*(s*s-v),(u-v)*(t*u-t)]
    for i,h in ([] if alt==6 else zip((3,4),(s,t))):
        g=tuple(permutations(range(3)))[alt%6]+(3,4)
        r=[o-1,o,u]; j=[o-1,o,v]
        z[:3]=[r[g[k]] for k in range(3)]; w[:3]=[j[g[k]] for k in range(3)]
        Z,W,D=ray(i,P[5-i],z,w,h)
        z.append(Z); w.append(W); ds.append(D)
    def dx(i,j):return z[i]*ds[j]-z[j]*ds[i]
    def dy(i,j):return w[i]*ds[j]-w[j]*ds[i]
    for i in (3,4):
        c,d=P[i-2]; a,b=sorted(V-{i,c,d})
        assert dx(a,c)*dx(a,d)*dy(b,c)*dy(b,d)==dx(b,c)*dx(b,d)*dy(a,c)*dy(a,d)
    c,d=P[0]; a,b=sorted(V-{2,c,d})
    def term(i,j):return dx(i,c)*dx(i,d)*dy(j,c)*dy(j,d)
    f=term(a,b)-term(b,a)
    units=[s,t,*ds]+[f(i,j) for f in (dx,dy) for i,j in combinations(range(5),2)]
    rows=[[D*D,X*D,Y*D,X*Y,X*X,Y*Y] for X,Y,D in zip(z,w,ds)]
    units.extend(det([rows[i][:k] for i in lab]) for k in (3,4) for lab in combinations(range(5),k))
    units.append(det([r[:3]+r[4:] for r in rows]))
    if not all(units):return None,[],0
    assert f
    primes=set(str(h) for g in units for h,m in g.factor()[1] if h.total_degree())
    F=o
    for h,m in f.factor()[1]:
        if str(h) not in primes:
            F*=h**m
    return F,sorted(primes,key=lambda g:(len(g),g)),f
def prove(i,F,units):
    src=['LIB "elim.lib"; ring R=0,(s,t,u,v),dp; option(redSB); option(redTail);',
         f'poly f={F}; ideal I=f,diff(f,u),diff(f,v),diff(f,s),diff(f,t); I=std(I);']
    for g in units:
        src.append(f'if(dim(I)>=0){{I=sat(I,ideal({g}));I=std(I);}}')
    src+=['print(dim(I));print(I);quit;']
    res=subprocess.run(['Singular','-q'],input='\n'.join(src)+'\n',text=True,capture_output=True,timeout=90,check=True)
    assert not res.stderr and res.stdout.strip()=='-1\n1', (i,res.stderr,res.stdout[:300])
if __name__=="__main__":
    raw=list(product(*(list(combinations(sorted(V-{i}),2)) for i in A)))
    reps=sorted({canon(P) for P in raw})
    from collections import Counter
    assert len(raw)==216 and len(reps)==26
    print(len(raw),len(reps),Counter(map(kind,reps)))
    for i,P in enumerate(reps):
        if kind(P)!="check":continue
        F,units,f=data(P,{15:6,16:1,17:3,23:4}.get(i,0))
        print(i,P,"forbidden" if F==None else [(len(h),h.total_degree(),m) for h,m in F.factor()[1]],flush=True)
        if F!=None and F.total_degree():
            prove(i,F,units)
            print('  saturated singular ideal = (1)')

