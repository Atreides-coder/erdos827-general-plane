"""Produce & verify lower bounds valid on the whole three-parameter field."""
from Erdos827StarBoost import *
from pathlib import Path
import json
def wt(J,k,ab,r):
    """Bounds at tangencies independent of the field sample."""
    m,n,d=r
    V=m*n+d
    if not d:return V
    # at the two infinity placements, N_45 can be cancelled exactly
    if ab==('pole','pole') and d==m==n==2:
        if all(any(t<=set(q) for q in e)and not t&set(e[0])&set(e[1])for e in k for t in [{4,5}]):
            return 8
    # weight two substitution at a rational centre. Leading coefficients must be nonzero.
    if max(m,n)>2:return V
    if any(t is not None and t.degrees()[3+l]>1 for l,t in enumerate(J.axis(ab))):return V
    a,b=J.terms(k[0],ab,m),J.terms(k[1],ab,n)
    if m==2 and n==1:k=k[::-1];a,b=b,a;m,n=n,m
    # degree 1 or pure square. Direction is (alpha,beta) in the (x,y) chart.
    if m==1:al,be=a[0],-a[1]
    elif a[2]:al,be=a[1],-2*a[2]
    else:al,be=O,Z0
    if not (al or be):return V
    def at(A):
        return sum(v*al**j*be**(len(A)-1-j)for j,v in enumerate(A))
    if at(a)or at(b):return V
    if m==n==1:
        if a[1]:da,db=a[1],b[1]
        else:da,db=a[0],b[0]
        if not at(J.terms(k[0],ab,2))*db-at(J.terms(k[1],ab,2))*da:return 3
        return V
    def level(e,C0):
        if len(C0)==2:return 2
        c0,c1,c2=C0
        if 4*c0*c2!=c1*c1:return 2
        if at(J.terms(e,ab,3)):return 3
        return 4
    return max(V,(level(k[0],a)*level(k[1],b)+1)//2)
def init(i):
    S=wanted(i)
    H=extend(i,S,select(i,S))
    return S,H
def exactcost(i,H=None,strict=True):
    S,ref=init(i)
    if H is None:H=ref
    J=Jets(i)
    cert=defaultdict(dict);fail=Counter()
    B=bound(i,H)
    for k,L in H.items():
        for key,r in L.items():
            z0=r[:3]
            p0=J.cert(k,key,z0)
            if p0!=z0:fail[key]+=1
            assert p0==z0 or not strict,(i,k,key,r,p0)
            w=wt(J,k,key,p0)
            if len(r)>3:assert w>=r[3]
            cert[k][key]=(*p0,w)
    print('checked',i,len(J.memo),sum(len(z)for z in cert.values()),'unproved',sum(fail.values()),fail.most_common(8),flush=True)
    L=bound(i,cert)
    for k,s0 in L.items():
        for q,n in s0.items():assert n<=S[k][q],(i,k,q,n,S[k][q])
    return L,cert
def dumpcost(i,B):
    return [[l,[label(e)for e in k],dict(b)]for (l,k),b in sorted(B.items())if b]
def undo(q):
    return tuple(tuple(map(int,h))for h in q.split(':'))
def loadcost(i,work='Erdos827StarTables/827starcert'):
    return {(l,tuple(undo(s0)for s0 in k)):b for l,k,b in json.loads((Path(work)/str(i)).read_text())}
def put(i,work='Erdos827StarTables/827starcert'):
    B,J=exactcost(i)
    pth=Path(work);pth.mkdir(exist_ok=True)
    (pth/str(i)).write_text(json.dumps(dumpcost(i,B),default=int,separators=(',',':')))
    X=seed0(i);ct=Counter();D=Counter()
    for j,E in catalog(i):
        if ranks(i,E)!=6:continue
        p,q=rootscap(X,B,E)
        if not p.degree()or not q.degree():continue
        D[sig(X,p,0),sig(X,q,1)]+=1
    print('remaining at 6',i,sum(D.values()),D.most_common(4),flush=True)
if __name__=='__main__':
    for i in map(int,sys.argv[1:]):put(i)

