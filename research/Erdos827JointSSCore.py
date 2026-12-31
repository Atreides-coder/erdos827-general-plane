"""Test whether an extra relation on xLcdef permits a third singleton on H1."""
from itertools import combinations
from pathlib import Path
from ast import literal_eval
import re
from flint import nmod_poly
from Erdos827SingularCenters import make, P, inv, rad
assert __debug__
def check(tag,eps,K,J,p,q):
    c,d=make(p,K,J)
    e,f=make(q,K,eps*J)
    loc=dict(x=(0,0),L=(1,1),c=c,d=d,e=e,f=f)
    A=p**2*(K+J)%P; B=(K-J-p)%P; C=p**3*(1-p*(K-J))%P
    t=nmod_poly([0,1],P)
    one=t**0
    T=B*t+C-A*(t-1)
    D=B*t*t+C
    z=t*T
    w=T
    root={'x':T,'L':t-1,'c':t-c[0]*inv(c[1])%P,'d':t-d[0]*inv(d[1])%P}
    for i,v in root.items():
        a,b=loc[i]
        assert v.degree()==1 and (D%v)!=0 and not ((z-a*D)%v) and not ((w-b*D)%v)
    assert len({int(v.roots()[0][0]) for v in root.values()})==4
    assert not T.gcd(D).degree() and D.degree()==2
    for i,j in combinations(loc,2):
        assert all(loc[i][k]!=loc[j][k] for k in (0,1))
    assert all(rad(*tr) for tr in combinations(loc.values(),3))
    def val(tr):
        if 'u' not in tr:
            return one*rad(*(loc[i] for i in tr)),one
        i,j=tr[:2]
        a,b=loc[i]; g,h=loc[j]
        area=(z-a*D)*((h-b)%P)-(w-b*D)*((g-a)%P)
        N=(z-a*D)*(w-b*D)*(z-g*D)*(w-h*D)*((g-a)*(b-h)%P)
        return N,area**2
    def nz(f,i):
        return f//(root.get(i,one)**2)
    def row(W):
        alltr=[''.join(tr) for tr in combinations(W+'u',3)]
        product=one
        hdeg=0
        for r,s in combinations(alltr,2):
            if 'u' not in r+s:continue
            if 'u' not in s:r,s=s,r
            if r in ('xef','Lef','xcd','Lcd'):continue
            n,d=val(r); m,b=val(s)
            if 'u' in r:
                eq=n*b-m*d
                degree=12
                for i in r[:2]:
                    if i in s:
                        a0,b0=loc[i]
                        l=(z-a0*D)*(w-b0*D)
                        assert not (eq%l)
                        eq=eq//l;degree-=4
                        if i in root:
                            assert not eq%(root[i]**2)
                            eq=nz(eq,i);degree-=2
            else:
                eq=n*b*D**2-m*d
                degree=8
            for i in root:
                if (i in r and 'u' in r)^(i in s):
                    assert not eq%(root[i]**2),(i,r,s)
                    eq=nz(eq,i);degree-=2
            assert eq and eq.degree()<=degree,(r,s)
            product*=eq
            hdeg+=degree
        assert not product%(T*(t-1))
        return product,hdeg-product.degree()
    g=one*0
    h=10000
    for W in ['xcef','Lcef','xdef','Ldef','cdef']:
        pol,top=row(W)
        g=g.gcd(pol);h=min(h,top)
    assert h==0 and g.degree()==2+int(tag=='CC')
    extra='-'
    if tag=='CC':
        lin=g//(T*(t-1))
        assert lin.degree()==1 and lin.gcd(T*(t-1)).degree()==0
        t0=int(lin.roots()[0][0])
        Z=int(z(t0))*inv(int(D(t0)))%P
        W=int(w(t0))*inv(int(D(t0)))%P
        assert not (q*q*(K+eps*J)*(Z-W)+(K-eps*J-q)*Z*(Z-1)+q**3*(1-q*(K-eps*J))*W*(W-1))%P
        assert all(rad(*tr) for tr in combinations([*loc.values(),(Z,W)],3))
        assert len({rad((0,0),(Z,W),pt) for pt in (c,d,e,f)})==1
        extra=(Z,W)
    print(eps,tag,'gcd',g.degree(),'infinity',h,'extra',extra)
def run():
    seen=[]
    for l in Path(__file__).with_name('Erdos827JointCFGeometry.txt').read_text().splitlines():
        if l.startswith('sign '):eps=int(l.split()[1]);continue
        if 'forbidden' in l:continue
        tag=l.split()[0]
        if tag in ('AA','AB','MF','CC','XL','XLH','MX1','MX2','right','axes'):
            seen.append((eps,tag))
            check(tag,eps,*literal_eval(re.search(r'\(.*?\)',l)[0]))
    assert len(seen)==len(set(seen))==20


def parallel(eps):
    from flint import fmpz_mpoly_ctx
    from random import Random
    k,j,p,q=fmpz_mpoly_ctx.get(('k','j','p','q')).gens()
    delta=(k-j-p)*q**3*(1+q*(eps*j-k))-(k-eps*j-q)*p**3*(1+p*(j-k))
    F=delta//(p-q) if eps==1 else delta
    assert delta==F*(p-q if eps==1 else 1)
    assert F.factor()[1]==[(F,1)]
    rng=Random(234)
    for _ in range(500):
        a,b,c=[rng.randrange(2,P-1) for _ in range(3)]
        x=F.subs(dict(j=a,p=b,q=c))
        row=[0]*(F.degrees()[0]+1)
        for ix,vv in x.terms():row[ix[0]]=int(vv%P)
        for k0 in sorted(int(rt) for rt,m in nmod_poly(row,P).roots()):
            try:
                make(b,k0,a);make(c,k0,eps*a)
            except (AssertionError,ValueError):
                continue
            assert F(k0,a,b,c)%P==0
            print('parallel point',k0,a,b,c)
            check('parallel',eps,k0,a,b,c)
            return
    raise AssertionError
if __name__=='__main__':
    run()
    parallel(1)
    parallel(-1)
