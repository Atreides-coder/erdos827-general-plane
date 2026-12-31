"""Degree-mask certificates for a sixth point of a 2-mark excess pentad."""
from Erdos827TwoLabels import *
import time
def claims(B):
    opt0=B.duo()
    opt=min(C(B.win,2),key=lambda a:len(B.uniq[a[0]])*len(B.uniq[a[1]]))
    for i,j in product(*(B.uniq[w]for w in opt)):
        opt0[i,j]=B.status((i,j))
    return sorted(q for q,k0 in opt0.items() if k0=='go')
def rem(Y,ij,A,F):
    i,j=ij
    f,g=F[i],F[j]
    U,V0=Y.rec[i],Y.rec[j]
    u0=aspoly(f.resultant(g,1))
    expected=U.d*V0.d-2*(U.d-U.b)*(V0.d-V0.b)
    if u0.degree()!=expected:return None
    if 'G' in (U.ty,V0.ty)and {U.ty,V0.ty}<=set('GH'):
        for x,y in permutations(I,2):
            if all((any(x in a and y in b for a,b in permutations(q.edge)) if q.ty=='G' else {x,y}==set(q.edge[0])^set(q.edge[1]))for q in (U,V0)):
                u0,r=divmod(u0,nmod_poly([-proj((A[x][0],A[y][1])),1],p))
                assert not r
    for x,a,b in zip(A,U.wt,V0.wt):
        if a*b:
            u0,r=divmod(u0,nmod_poly([-proj(x),1],p)**(a*b))
            assert not r,(i,j)
    return u0
def case(Y,ij,A,F,z):
    if z in map(proj,A):return None
    U,V0=ij
    def spec(f):return aspoly(f.compose(R2.constant(z),sx))
    g=spec(F[U]).gcd(spec(F[V0]))
    roots=sorted((int(x),n)for x,n in g.roots())
    if sum(n for x,n in roots)!=g.degree():return None
    return [A+[((z+shear*t0)%p,t0)]for t0,n in roots]
def usable(Y,ij,A):
    if not ep.forced(Y.attached(ij),A):return 'X'
    if not ep.compatible(A):return 'C'
    if not ep.gp(A):return None
    return runcheck(Y.attached(ij),A)
def verify(Y,ij,S,z):
    sig,A,F=S
    L=case(Y,ij,A,F,z)
    if L is None:return
    res=[usable(Y,ij,B)for B in L]
    if None not in res:return res
def find(Y,ij,S,lim=4):
    need=-1;best=-1
    history=[]
    can=[]
    for row,(sig,A,F)in enumerate(S):
        u0=rem(Y,ij,A,F)
        if u0 is None:
            if row>=4 and not can and need==-1:break
            continue
        lower=sizes(u0)
        if (lower&need)!=need:
            need&=lower
            history.append((row,[]))
        if not need:break
        rs=sorted(int(z)for z,n in u0.roots()if int(z)not in map(proj,A))
        if rs:
            can.append((row,u0,rs));best &=sizes(u0,rs)
        else:best &=lower
        if row>=8 and not(best&need) and any(len(rs)==1 and not(sizes(u0,rs)&need)for a0,u0,rs in can):break
    seen=set()
    while need>0 and len(seen)<lim:
        opts=[]
        for a0,u0,rs in can:
            if a0 in seen:continue
            nf=sizes(u0,rs)&need
            if nf!=need:opts.append((nf.bit_count(),len(rs),a0,u0,rs))
        if not opts:break
        _,_,a0,u0,rs=min(opts)
        seen.add(a0)
        cert=[]
        for z in rs:
            ans=verify(Y,ij,S[a0],z)
            if ans is not None:cert.append((z,ans))
        test=sizes(u0,[z for z,r in cert])
        if (need&test)!=need:
            need &=test
            history.append((a0,cert))
    return need,history
def test(m,ntrials=48,upto=None,detail=False):
    t0=time.monotonic()
    Y=data(m)
    L=claims(Y)
    S=list(__import__('itertools').islice(Y.samples(),ntrials))
    ct=Counter()
    print('begin',m,len(S),len(L),len(Y.all),flush=True)
    for k0,ij in enumerate(L if not upto else L[:upto]):
        need,H=find(Y,ij,S)
        if need or detail:print('try',k0,ij,*[Y.rec[i].ty for i in ij],need,H,flush=True)
        if not need:ct['ok']+=1
        else:ct['nosplit'if need<0 else 'root']+=1
        if k0%50==49: print('at',k0,ct,round(time.monotonic()-t0,1),flush=True)
    print('done',ct,round(time.monotonic()-t0,1),flush=True)
if __name__=='__main__':test(tuple(map(int,sys.argv[1:3])),48,int(sys.argv[3]) if len(sys.argv)>3 else None,'-v'in sys.argv)

