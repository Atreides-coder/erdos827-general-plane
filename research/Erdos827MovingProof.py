"""Verify that no extra old equality or isosceles T is possible."""
from Erdos827MovingClean import *
from time import monotonic
# fixed 0,1,2 is the common triangle T (NOT the normalization triangle)
axes={0:'L201',7:'L102',21:'L012'}
def proof_one(n,E,a,A,js=None,debug=False):
    F=m.make(A[:4])
    assert all(m.RR(*[A[q]for q in x])==m.RR(*[A[q]for q in y])for x,y in E)
    o1,o2=m.equality,m.getbase
    m.equality=makeeq(E)
    m.getbase=lambda i,seed:(A,F)
    try:
        H=list(js0(A,F))
        capacity={j:6 if j in axes else 4 if j in (2,9,23) else 1 if m.labels(m.W)[j][0]=='M' or m.kind(None,j)=='reflect' else 2 for j in H}
        for j,iso in axes.items():
            if iso in a:capacity[j]=1
        # A second known mark on uvij forbids X on its common hyperbola
        eq=eqtable(E,5)
        for j,(r,v0) in zip((2,9,23),C(range(3),2)):
            if j in capacity and eq[tri(r,v0,3)]==eq[tri(r,v0,4)]:
                capacity[j]=0
        success=[]
        for j in sorted(H,key=lambda j:-capacity[j]):
            if sum(capacity.values())<=7:break
            if js is not None and j not in js:continue
            X=m.samples(None,j,0)
            if not X:continue
            rec=[]
            for x in X:
                try:
                    e,d=m.check(None,j,A,x,F)
                except AssertionError as ae:
                    if ae.args:raise
                    e='err'
                rec.append(e)
            if all(isinstance(q,int)and q<=6 for q in rec):
                success.append((j,max(rec)))
                capacity[j]=0
        return success,{j:c for j,c in capacity.items()if c}
    finally:
        m.equality=o1
        m.getbase=o2
def proper(n,g,h,sd=0):
    pts,why=samples0(n,g,h,sd)
    if pts:return 'raw',pts
    J=getJ(n,g,h)
    if not deg(J):return 'unit',[]
    pts,why=samples0(n,J,h)
    assert pts,(n,'unit-test fail',why)
    return 'clean',pts
def run(ty='eb',N=None):
    nfac=0;nspec=0;tested=0;umax=0;fail=0
    for n in (N or range(len(PP))):
        for key,a,g,h,mult in allg(n,ty):
            nfac+=1
            mode,pts=proper(n,g,h,{(13,8,2):13,(32,7,0):2,(32,8,0):12}.get(key,0) if ty=='eb' else 0)
            if not pts:print(key,a,mode,flush=True)
            for sig,A in pts:
                nspec+=1
                E=rels(n,a)
                successes,left=proof_one(n,E,a,A)
                nleft=sum(left.values())
                umax=max(umax,nleft);tested+=len(successes)
                if nleft>7:fail+=1
                print(key,a,mode,sig,successes,'FAIL' if nleft>7 else 'ok',left,nleft,flush=True)
        print('so far',n,nfac,nspec,tested,umax,fail,flush=True)
    print('end',nfac,nspec,tested,umax,fail)
    assert not fail
if __name__=='__main__':run(sys.argv[1],[int(x)for x in sys.argv[2:]])
