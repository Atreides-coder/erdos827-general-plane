from Erdos827TwoWork import *
def log(m):
    f=work/('%d_%d'%m)
    return [(tuple(ij),k,h)for ij,k,h in (json.loads(l)for l in f.read_text().splitlines())]
def resid(A,P):
    d=lambda a,b:fm.sq(a,b)%p
    if P in A:return 'old'+str(A.index(P))
    if any(not d(P,a)for a in A):return 'iso'
    for i,j in C(I,2):
        if not fm.area(A[i],A[j],P)%p:return 'line'+str(i)+str(j)
    for i,j,k0 in C(I,3):
        a,b,c=A[i],A[j],A[k0]
        if not (d(a,P)*fm.area(b,c,P)-d(b,P)*fm.area(a,c,P)+d(c,P)*fm.area(a,b,P))%p:return 'cir'+str(i)+str(j)+str(k0)
    for i,j,k0 in permutations(I,3):
        if i<j and all((q+r-z-a)%p==0 for q,r,z,a in zip(A[i],A[j],A[k0],P)):
            return 'par'+str(i)+str(j)+str(k0)
    if not ep.compatible(A+[P]):return 'C'
    return 'ok'
def sym(q):return q.ty+':'+''.join(''.join(map(str,t0))for t0 in q.edge)
def examine(m,detail=False):
    Y=data(m)
    S=next(Y.samples());sig,A,F=S
    print(m,marks5(m),'common',[sym(Y.rec[i]) for i in Y.all],flush=True)
    c=Counter()
    for ij,ms,h in log(m):
        if not ms:continue
        u=rem(Y,ij,A,F)
        names=[sym(Y.rec[i])for i in ij]
        r=[]
        if u is not None:
            u2=u
            r0=[]
            for a in A:
                if not u(proj(a)):r.append('old'+str(A.index(a)))
            for z,e in u.roots():
                L=case(Y,ij,A,F,int(z))
                if L is None:continue
                for b in L:
                    t0=resid(A,b[-1])
                    if t0 in ('ok','C'):
                        q=usable(Y,ij,b)
                        if q:t0=q
                    r.append(t0)
            if not r:r=['?']
        else:r=['inf']
        c.update(r)
        if detail:print(ij,ms,*names,*r,flush=True)
    print('left',c,flush=True)
def mains(fn):
    for a in sys.argv[1:]:
        if a=='all':
            for f in sorted(work.glob('*_*')):fn(tuple(map(int,f.name.split('_'))),False)
        elif a[0]!='-':fn(tuple(map(int,a.split(','))),True)
if __name__=='__main__':mains(examine)
