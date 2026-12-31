from Erdos827SingleMark import *
def rawtilt(j,S):
    ij=systems()[j][0]
    _,A,F=S
    u=removal(ij,A,F)
    if u is None:return
    if j==9:
        assert ij==(13,20)
        Q=[]
        for a in (0,1):
            h=center(A[a],A[2],A[3])
            X=tuple((A[a][k]+A[2][k]+A[3][k]-2*h[k])%p for k in (0,1))
            assert X not in A and X not in Q
            Q.append(X)
            assert ep.gp(A+[X])
            assert all(not F[i](proj(X),X[1])for i in ij)
            u,r=divmod(u,nmod_poly([-proj(X),1],p))
            assert not r
    return u
def pick(j,lim=100,show=False):
    need=-1
    options=[]
    signed=[]
    ij=systems()[j][0]
    for seed in range(lim):
        S=chart0(seed)
        if S is None:continue
        u=rawtilt(j,S)
        if u is None:continue
        z=sizes(u)
        if z&need!=need:
            need&=z;signed.append((seed,[]))
        if not need:break
        free=[]
        for l,n in sorted(u.roots(),key=lambda q:int(q[0])):
            L=residue(ij,S,int(l))
            if n!=1 or L is None or len(L)!=1:continue
            A,=L
            if not fm.validate(A)or len(set(val0(A,t)for t in TT))!=7:continue
            free.append(int(l))
        if free:options.append((seed,u,free))
    while need>0:
        opts=[]
        for seed,u,free in options:
            for v in range(1,len(free)+1):
                z=sizes(u,free[:v])&need
                if z==need:continue
                opts.append((z.bit_count(),v,seed,free[:v],z))
        if not opts:break
        _,_,seed,L,need=min(opts)
        signed.append((seed,L))
    return need,signed
def stages(j,hist):
    need=-1
    ij=systems()[j][0]
    for seed,L in hist:
        S=chart0(seed)
        u=rawtilt(j,S)
        assert u is not None
        for l in L:
            assert not u(l)
            A,=residue(ij,S,l)
            assert fm.validate(A) and len(set(val0(A,t)for t in TT))==7
            assert all(val0(A,x)==val0(A,y)for x,y in forced0(ij))
            yield seed,l,A
        need&=sizes(u,L)
    assert need==0
if __name__=='__main__':
    for j in range(len(systems())):
        n,h=pick(j,90)
        print(j,n,h)
        if not n:list(stages(j,h))
