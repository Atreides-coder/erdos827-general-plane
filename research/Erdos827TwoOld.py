"""Two marked facets of a pentad and an extra entry in its radius table."""
from Erdos827FourParam import R,u,v,s,t,O,C,product,det,permutations,Counter,V
from Erdos827ConicPair import form,through,obase,ecode,tri,eqtable,cache
import Erdos827FourMotion as fm
import sys
from itertools import chain
from math import prod
T=tuple(range(3))
I=tuple(range(5))
M=((0,1,2,3),(0,1,2,4))
G=tuple(a for a in C(I,4)if a not in M)
E=C
TT=tuple(C(I,3))
mixed=tuple(e for e in C(TT,2)if len(through(e))==5)
def mark(w,ob):
    a,b=set(w)-set(ob)
    return ecode(tri(a,b,j)for j in ob)
def canon2(P,double=False):
    def action(g):return tuple(tuple(sorted(g[x]for x in P[g.index(i)-3]))for i in (3,4))
    return min(action(p0+(a,7-a))for p0 in permutations(T)for a in ([3,4]if double else [3]))
def passP():
    for P in product(*(C(m,2)for m in M)):
        if P[0]==P[1]:continue
        if set(M[0])-set(P[0])==set(M[1])-set(P[1]):continue
        yield P
bars=tuple(sorted({canon2(p)for p in passP()}))
def labels(P):return tuple(mark(w,ob)for w,ob in zip(M,P))
def rels(P,q):
    return labels(P)+((q,)if q else ())
def valid(E):
    a=eqtable(E,5)
    if any(len({a[t]for t in C(w,3)})<4 for w in G):return False
    if any(len({a[tri(*e,i)]for i in V-set(e)})<2 for e in C(I,2)):return False
    if len({a[t]for t in C(M[0],3)})<3:return False
    return True
def cases(P):
    rel=eqtable(labels(P),5)
    seen=set()
    for q in tuple(mark(M[1],ob)for ob in C(M[1],2))+mixed:
        x,y=map(rel.__getitem__,q)
        if x==y or ecode((x,y))in seen:continue
        seen.add(ecode((x,y)))
        if valid(rels(P,q)):yield q
@cache
def chart(P):
    z,w,d=[O-1,O,u],[O-1,O,v],[O,O,O]
    units=[s,t]
    for ob,h,i in zip(P,(s,t),(3,4)):
        if i in ob:
            a,b=sorted(set(T)-set(ob));c,=set(T)-{a,b}
            mm=h*(z[a]-z[c])*(w[b]-w[c])
            nn=(z[b]-z[c])*(w[a]-w[c])
        else:
            a,b=ob;c,=set(T)-{a,b}
            mm=(z[c]-z[a])*(z[c]-z[b])
            nn=h*(w[c]-w[a])*(w[c]-w[b])
        D=h*nn-mm
        W=(z[b]-z[a]+h*w[a])*nn-mm*w[b]
        Z=z[a]*D+h*(W-w[a]*D)
        units.extend([D,mm,nn])
        e=Z.gcd(W).gcd(D)
        z.append(Z//e);w.append(W//e);d.append(D//e)
    A=list(zip(z,w,d))
    assert all(not form(A,E)for E in labels(P))
    rows=[[q*q,x*q,y*q,x*y]for x,y,q in A]
    for i,j in C(I,2):
        units.extend( [r[i]*d[j]-r[j]*d[i]for r in (z,w)] )
    units+=list(d)
    units.extend(det([rows[i][:k]for i in ix]) for k in (3,4)for ix in C(I,k))
    for g in G:
        units.extend(form(A,mark(g,o))for o in C(g,2))
    units.extend(form(A,mark(M[0],o))for o in C(M[0],2)if o!=P[0])
    assert all(units)
    return A,{str(u0) for q in units for u0,r in q.factor()[1]}
def extra(n):
    P=bars[n]
    A,units=chart(P)
    parts={}
    forc=[]
    for q in cases(P):
        g=form(A,q)
        if not g:forc.append(q);continue
        for h,b in g.factor()[1]:
            if str(h) in units: continue
            parts.setdefault(str(h),(h,[]))[1].append(q)
    return forc,sorted(parts.values(),key=lambda u0:str(u0[0]))
def scan():
    print('charts',len(bars),'raw',sum(1 for p0 in passP()),flush=True)
    for n,P in enumerate(bars):
        a,b=extra(n)
        print(n,P,'forced',a,'extra',len(b),'degrees',Counter(tuple(map(int,h.degrees()[2:])) for h,r in b),flush=True)
        for i,(h,r)in enumerate(b):
            if not h.degrees()[3]:print('skips',n,i,r,h if not h.degrees()[2] else '-',flush=True)
if __name__=='__main__': scan()
