"""Old 023 = 123, one variable along a forced conic at each of two different old triples."""
from Erdos827StarJet import *
from Erdos827Tail import D,YX,qmark,qtr,T4,EQ,FRQ,tailcases,rank,frame0,remaining,marks,values
from Erdos827StarInspect import sig as stsig
from Erdos827StarProof import wt
from Erdos827StarBoost import mkpoly
from pathlib import Path
import json
# u=b,v=e,h=f, z0=1+e, z1=b+f, z2=0, z3=1+b
OLD=((v*(v+1),v+1,v),(u*h*(u+h),u+h,u*h),(Z0,Z0,O),(u*(u+1),u+1,u))
assert not form(OLD,EQ)
def rat(a,b):
    d=a.gcd(b);return a//d,b//d
def dirq(a,b):
    return rat(sub(OLD[a],0,OLD[b]),sub(OLD[a],1,OLD[b]))
def circle(q):return q%6>=3
@cache
def motion(q,l):
    a,b,c=qtr(q)
    t0=(x,y)[l]
    k0,k1=dirq(a,b);z0,z1=dirq(a,c)
    if circle(q):K,L=rat(k0*z1,k1*z0)
    else:K,L=rat(k0*z0,k1*z1)
    zb,wb,db=OLD[b];zc,wc,dc=OLD[c]
    if circle(q): # d_b=t, d_c=K/L*t
        Z=t0*(zc*db*L-zb*dc*K)+K*t0*t0*(wb*dc-wc*db)
        W=L*(zc*db-zb*dc)+t0*(L*wb*dc-K*wc*db)
        F=db*dc*t0*(L-K)
    else: # d_b=t, d_c=K/(Lt)
        Z=t0*t0*zc*db*L-K*zb*dc+K*t0*(wb*dc-wc*db)
        W=L*t0*(zc*db-zb*dc)+L*t0*t0*wb*dc-K*wc*db
        F=db*dc*(L*t0*t0-K)
    g=Z.gcd(W).gcd(F)
    P=tuple(f//g for f in (Z,W,F))
    assert not form(OLD+(P,),qmark(q,4))
    return P
@cache
def core(q,l):
    m=3+l;d=(x,y)[l]
    Q=motion(q,l);L={}
    def add(k,s0):
        g=s0//cut(s0,m)
        if int(g.leading_coefficient())<0:g=-g
        if g.degrees()[m]:
            assert g.degrees()[m]==1
            assert str(g) not in set(map(str,L.values()))
            L[k]=g
    add('zero',d)
    a,b,c=qtr(q);h0,h1=dirq(a,c)
    add('ort',d*h1+h0)
    for i in D:
        g=sub(Q,0,OLD[i]).gcd(sub(Q,1,OLD[i]))
        g=g//g.gcd(g.derivative(m))
        add(str(i),g)
    assert set(int(i)for i in L if i.isdigit())==({b,c}if circle(q)else {a,b,c})
    return L
@cache
def gridq(q,l):
    m=3+l;Q=motion(q,l);P=OLD+(Q,)
    res={'inf':None};seen=set()
    def add(k,g):
        if not g:return
        n=0
        for f,d in g.factor()[1]:
            if not f.degrees()[m]:continue
            if int(f.leading_coefficient())<0:f=-f
            sig=str(f)
            if sig in seen:continue
            seen.add(sig)
            name=k if not n else k+'.'+str(n)
            assert name not in res
            res[name]=f;n+=1
    for k,g in core(q,l).items():add(k,g)
    add('pole',Q[2])
    for j in (q//6,*T4[q//6]):
        for d in (0,1):add('zw'[d]+str(j),sub(Q,d,OLD[j]))
    for a,b in C(D,2):add('l'+str(a)+str(b),area0(P,(a,b,4)))
    for j,T0 in enumerate(T4):
        add('c'+str(j),cc(P,T0+(4,)))
        for k,ob in enumerate(C(T0+(4,),2)):
            add('m'+str(j)+str(k),form(P,mark(T0+(4,),ob)))
    return res
def degq(i,l,tag):
    g=gridq(FRQ[i][l],l)[tag]
    return g.degrees()[3+l] if g is not None else 1
def eqs(i):
    for j,E in enumerate(tailcases(i)):
        if rank(i,E)==5:yield j,E
@cache
def items(i):return list(eqs(i))
@cache
def use(i):return sorted(set(e for j,E in items(i) for e in E))
@cache
def degree(i,e,l):
    return dmax(e,4+l,FRQ[i][l]%6)
def degrem(i,e,l):
    return degree(i,e,l)-sum(cuts(i,e,l).values())
class Test:
    def __init__(self,i,n):
        self.i=i;self.n=n
        self.f=FRQ[i]
        z=Random(628194+n)
        self.seed=tuple(z.randrange(1,p)for k in range(3))
        self.A=[vec([w(*self.seed,0,0)for w in h0])for h0 in OLD]
        assert validate(self.A)
        self.B=[(xx(a),xx(b),xx(1)) for a,b in self.A]
        self.par=[];self.den=[];self.fs={};self.res={};self.axis=[];self.anchors=[]
        for l,q in enumerate(self.f):
            w=(s,t)[l]
            a,b=w+23+5*l,w*(17+7*l)+43+l
            self.par.append((a,b))
            P=motion(q,l)
            B=tuple(sum(int(c(*self.seed,0,0))%p*(a**k)*(b**(2-k))for k,c in enumerate(coefficients(f,3+l)))for f in P)
            self.B.append(B);self.den.append(poly1(B[-1],l))
            U0={k:hom(g,l,(a,b),self.seed) for k,g in core(q,l).items()};U0['inf']=b
            self.axis.append(U0)
            self.anchors.append({int(tag):rt(g,l)for tag,g in U0.items()if tag.isdigit()})
        assert not any(form(self.B,e)for e in frame0(self.f))
    eval=Curve.eval;eliminate=Curve.eliminate;root=Curve.root
    def raw(self,e):
        g=form(self.B,e)
        assert g
        ob,b=obase(e)
        for l,q in enumerate(self.f):
            if circle(q):
                n=2 if len(b)==1 else int(l+4 in ob)
                if n:g,r=divmod(g,self.B[4+l][2]**n);assert not r
        return g
    def fn(self,e):
        if e in self.fs:return self.fs[e]
        g=self.raw(e)
        for l in (0,1):
            for tag,n in cuts(self.i,e,l).items():
                g,r=divmod(g,self.axis[l][tag]**n);assert not r
            assert g.degrees()[l]==degrem(self.i,e,l),(self.i,e,l,g.degrees(),degrem(self.i,e,l))
        self.fs[e]=g
        return g
@lru_cache(maxsize=90)
def attempt(i,n):return Test(i,n)
@cache
def cuts(i,e,l):
    A=attempt(i,0)
    g=A.raw(e)
    dd={}
    for tag,f in A.axis[l].items():
        assert f.degrees()[l]==1
        n=0
        while not g%f:g=g//f;n+=1
        if n:dd[tag]=n
    return dd
@lru_cache(maxsize=164)
def axes(X,l):
    return {k:normp(poly1(hom(g,l,X.par[l],X.seed),l))for k,g in gridq(X.f[l],l).items()}
@lru_cache(maxsize=90)
def safe(X):
    for l,q in enumerate(X.f):
        z=ur([1])
        for k,m in axes(X,l).items():
            if m.degree()!=degq(X.i,l,k):return False
            z*=m
        if z.gcd(z.derivative()).degree():return False
    return True
@cache
def base(i):
    for j in range(12000):
        try:
            X=attempt(i,j)
            if not safe(X):continue
            if all(len(z.roots())==z.degree()for l,q in enumerate(X.f)for k,z in axes(X,l).items()if k in ('pole','w'+str(q//6),'z'+str(q//6))):return X
        except (ValueError,ZeroDivisionError,AssertionError):pass
    raise ValueError(i)
class Fixed(Jets):
    def __init__(self,i):
        self.i=i;self.f=FRQ[i];self.P=OLD+tuple(motion(q,l)for l,q in enumerate(self.f))
        self.gr=[gridq(q,l)for l,q in enumerate(self.f)]
        self.deg={};self.clean={};self.memo={};self.rx={}
    def tangent(self,E,ab,m,n,h0):
        if not h0 or m!=2 or n!=2:
            return super().tangent(E,ab,m,n,h0)
        ax=self.axis(ab)
        a,b=[primitive_vector(self.terms(e,ab,2))for e in E]
        minors=[a[i]*b[j]-a[j]*b[i]for i,j in ((0,1),(0,2),(1,2))]
        for l0,g in enumerate(ax):
            if g is None:continue
            k=l0+3;d=g.degrees()[k];lc=coefficients(g,k)[-1]
            powers=[max(0,H.degrees()[k]-d+1)if H else 0 for H in minors]
            mx=max(powers)
            # direction multiplies by 1 when the axis is monic, lc**powers otherwise
            if lc.is_constant()and abs(int(lc.leading_coefficient()))==1 and d==1:
                if int(lc.leading_coefficient())<0:g=-g;lc=-lc
            minors=[direction(f,k,g)*lc**(mx-r)for f,r in zip(minors,powers)]
            if not any(minors):return 2
            minors=primitive_vector(minors)
        if not any(minors):return 2
        f,g,h0=minors
        return int(not reducejet(g*g-f*h0,ax))
    def equation(self,E):
        if E in self.clean:return self.clean[E]
        g=form(self.P,E)
        assert g
        ob,b=obase(E);deg=[]
        for l,q in enumerate(self.f):
            if circle(q):
                n=2 if len(b)==1 else int(l+4 in ob)
                if n:g,r=divmod(g,(x,y)[l]**n);assert not r
            for tag,n in cuts(self.i,E,l).items():
                if tag=='inf':continue
                g,r=divmod(g,core(q,l)[tag]**n)
                assert not r,(self.i,E,l,tag)
            deg.append(degrem(self.i,E,l))
        assert tuple(g.degrees()[3:])==tuple(deg),(self.i,E,g.degrees(),deg)
        if len(g)>80:g=g//cut(g,3).gcd(cut(g,4))
        self.clean[E]=g;self.deg[E]=deg
        return g
def primitive_vector(A):
    # Only cancel a common nonzero multiplier from the old fraction field.
    b=Z0
    for a in A:
        if a:b=b.gcd(a)
        if b.is_one():break
    if b and any(b.degrees()[3:]):b=cut(b,3).gcd(cut(b,4))
    return [a//b for a in A]if b and not b.is_constant() else A
def scan(i):
    A=base(i);J=Fixed(i)
    print(i,FRQ[i],A.n,len(items(i)),len(use(i)),[len(f)for f in J.gr],flush=True)
    for e in use(i):
        g=A.fn(e);h0=J.equation(e);assert h0 and g
    print(i,'size',max(map(len,J.clean.values())),sum(map(len,J.clean.values())),flush=True)
if __name__=='__main__':
    for i in map(int,sys.argv[1:]):scan(i)
