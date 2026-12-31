"""Independent of the work directory except when building the supplied transcript.
Run with -O disabled, --verify to recompute every resultant and every fibre."""
from Erdos827ConicSix import *
TABLE=Path('Erdos827Fibre.txt')
def build():
    with TABLE.open('w') as f:
        for i in range(len(M)):
            for (r,h),L in sorted(read(i).items()):
                print(json.dumps((i,r,h,L),separators=(',',':')),file=f)
def load():
    results={}
    for line in TABLE.read_text().splitlines():
        i,r,h,L=json.loads(line)
        assert (i,r,h)not in results
        results[i,r,h]=[(tuple(u),tuple(v))for u,v in L] if type(L)==list else L
    return results
def checkgraph(i,T,deep):
    A,K,a,b=info0(i)
    for r,(q,B)in enumerate(K):
        if q.ty=='H':
            u=anchor(i,r)[0][2]
            assert len(u.roots())==2
        else:
            assert len(q.on)==2 and B[1]==(0,1,0)
    E=[]
    rawcount=0
    for r,h in C(range(len(K)),2):
        L=T.pop((i,r,h))
        if deep:assert proof(i,r,h)==L,(i,r,h)
        if type(L)!=list:
            assert (i,r,h,L)==(6,1,2,'unused')
            assert K[r][0].ty=='H' and K[h][0].ty=='M'
            continue
        rawcount+=len(L)
        Z,ct=filtered(i,r,h,L)
        E+=Z
    if i==6:
        vals=set(chain.from_iterable(E))
        u=[w for w in vals if w[0]==1];v=[w for w in vals if w[0]==2]
        E+=list(product(u,v))
        E=final_edges(E)
    caps=Counter(refined(i,U)for U in cliques(E))
    print(i,'seed',a,b,'supports',len(K),'raw',rawcount,'edges',len(E),'maximal',sum(caps.values()),'max',max(caps),'hist',sorted(caps.items()),flush=True)
    assert max(caps)<=7
    return rawcount,len(E),sum(caps.values())
def run(deep):
    assert __debug__ and len(M)==13
    change6()
    T=load()
    n=len(T)
    print('special double',[(i,r,x,special_pair(i,r,x)[1]) for (i,r),xs in fixes.items()for x in xs],flush=True)
    print('six double',twice(),'cross',[(x,h,six_edge(x,h))for x in fixes[6,0]for h in (1,2)],flush=True)
    t=[checkgraph(i,T,deep)for i in range(len(M))]
    assert not T
    print('projections',n-1,'left unrestricted',1,'total raw/edges/cliques',tuple(map(sum,zip(*t))),'all checked'if deep else'projection lists trusted')
if __name__=='__main__':
    if '--build'in sys.argv:build()
    run('--verify'in sys.argv)
