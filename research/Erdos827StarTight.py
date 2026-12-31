from Erdos827StarDouble import *
from Erdos827StarSearch import *
from Erdos827IsoAudit import joint
def extraB(i,j,B):
    if (i,j)==(0,0):
        r=value3()
        B={k:Counter(d)for k,d in B.items()}
        k=tuple(sorted(trials(0)[0]))
        B[0,k]['c013']=r
    return B
def calc(X,B,E):
    a,b=rootscap(X,B,E)
    if X.i==11:
        assert E==trials(11)[31]
        q=line0()
        g=poly1(hom(q,0,X.par[0],X.seed),0)
        assert g and g.degree()==q.degrees()[3]
        a=a.gcd(g)
    return a,b
def stronger(L,pts):
    if not ep.gp(pts)or len({fm.proj(z)for z in pts})<6:return
    try:
        z=ep.check6(L,pts,6)
        if z and z[0]<=6:return ''.join(map(str,z[1]))+'='+str(z[0])
        q=joint(L,pts)
        if q<=6:return 'J'+str(q)
    except (ValueError,AssertionError,ZeroDivisionError):pass
def deepjoint(L,P):
    r=ep.rows(L,P)
    for W in r:
        rec=[]
        ep.runseed(P,r,W,False,ep.reduced(P,r),rec)
        # ensure early return due to a degenerate substituted label cannot omit any factor
        for g in ep.reduced(P,r)[W][0]:assert g.degrees()[1]==g.total_degree()
def deep(i,j,B,H,full=True):
    E=trials(i)[j]
    L=initial(FR[i])+E
    m=-1;stats=Counter();l,T0=H
    assert l in (0,1)
    for n,Q in T0:
        X=sam(i,n);assert gridsafe(i,n)
        R=calc(X,B,E)
        assert all(R)
        ban=set()
        for a,r in Q:
            assert 0<=a<p and a not in ban and not R[l](a)
            ban.add(a)
            fs=residue(X,R,E,a,l)
            assert fs is not None
            for pt,rule in zip(fs,r,strict=True):
                assert pointsavail(pt)and len({fm.proj(z)for z in pt})==6 and ep.gp(pt)
                if full and rule.startswith('J'):deepjoint(L,pt)
                stats[verifyrule(L,pt,rule,full)]+=1
        m&=mask(R[l],ban)
    assert not m
    return stats
def pick(i,j,B,nmax=84,cc=0):
    E=trials(i)[j];L=initial(FR[i])+E
    saved=[];TT=[];m=-1
    for n in range(nmax):
        X=sam(i,n)
        if not gridsafe(i,n):continue
        try:A=calc(X,B,E)
        except (ValueError,ZeroDivisionError,AssertionError):continue
        if not all(A):continue
        g=A[cc];a=mask(g)
        if a&m!=m:
            m&=a
            saved.append([n,[]])
        if not m:break
        rs=sorted(int(a)for a,b in g.roots())
        if not rs:continue
        P0={}
        for z in rs:
            fs=residue(X,A,E,z,cc)
            if fs is not None and all(pointsavail(pt)and ep.gp(pt)and len({fm.proj(t0)for t0 in pt})==6 for pt in fs):
                P0[z]=fs
        if P0:TT.append((n,P0,g))
    print('order',i,j,'c',cc,m,len(TT),flush=True)
    while m:
        order=sorted(((m&mask(g,C0)).bit_count(),sum(map(len,C0.values())),len(C0),n,C0,g)for n,C0,g in TT)
        if not order or order[0][0]==m.bit_count():return
        _,_,_,n,C0,g=order[0]
        TT=[z for z in TT if z[0]!=n]
        gains={}
        print('candidate',n,len(C0),flush=True)
        for a,w in C0.items():
            r=[stronger(L,pt)for pt in w]
            if None not in r:gains[a]=r
            if not m&mask(g,gains):break
        new=m&mask(g,gains)
        print('gains',n,gains,new,flush=True)
        if new!=m:saved.append([n,list(gains.items())]);m=new
    return cc,saved
END=Path('Erdos827StarTables/827starend')
def solve(i):
    B,_=extra0(i)
    if i==0:
        X,r=shift(i,trials(i)[121],0,B,4)
        print('shift 0.121',r.degree(),sig(X,r,0),flush=True)
    END.mkdir(exist_ok=True)
    for j in ([0,58,1087]if i==0 else [31]):
        q=END/('%02d.%04d'%(i,j))
        if q.exists():continue
        U=extraB(i,j,B)
        c=pick(i,j,U)
        if not c:c=pick(i,j,U,144,1)
        if c:
            print('done',i,j,c,flush=True)
            q.write_text(json.dumps(c))
        else:print('failed',i,j,flush=True)
if __name__=='__main__':
    for i in map(int,sys.argv[1:]):solve(i)
