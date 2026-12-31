from Erdos827OrbitList import *
from array import array
import subprocess,os
def payload(A,O,num=0):
    n=len(A);L=range(n)
    out=array('i',[p,n,len(O),n*(n-1)*(n-2)//6])
    assert out.itemsize==4
    edges=list(C(L,2))
    real=[fm.RR(*(A[i]for i in T))for T in C(L,3)]
    for t,r in zip(C(L,3),real):
        out.extend(t);out.extend(edges.index(e)for e in C(t,2));out.append(r)
    def encode(M):
        out.extend(map(int,M.entries()))
    for o in O:
        o.mask,M,rt=of.basisdata(A,o.y,o.d)
        assert real==rt
        d=o.d
        out.extend([d,o.mask])
        for g in range(1,d+1):
            if d%g:continue
            H=M*of.project(d,g,num)
            encode(H*of.bilinear(g,num))
            for B in of.Fro(g):encode(H*B)
    return out
def pairfilter(A,O,num=0):
    out=payload(A,O,num)
    data=subprocess.run([os.getenv('PAIR827','/tmp/827pairs')],input=out.tobytes(),check=True,capture_output=True)
    return {(i,j):bits for i,j,bits in (map(int,z.split())for z in data.stdout.splitlines())}
def clique(nodes,edges,cap=None,threshold=None):
    if cap==None:cap={i:1 for i in nodes}
    nei={i:set()for i in nodes}
    for i,j in edges:
        if i==j:continue
        nei[i].add(j);nei[j].add(i)
    best=[0,()]
    def visit(k,U,VV):
        if k>best[0]:best[:]=[k,U]
        rem=sum(cap[j] for j in VV)
        while VV and k+rem>best[0]:
            if threshold and best[0]>=threshold:return
            v=VV.pop()
            visit(k+cap[v],U+(v,),[j for j in VV if j in nei[v]])
            rem-=cap[v]
    visit(0,(),sorted(nodes,key=lambda i:len(nei[i])))
    return best
def test0(m,detail,n=0):
    t=time.monotonic()
    T0=get(m,n)
    ct,O=build(T0)
    E=pairfilter(T0.A,O)
    N=range(len(O));c=Counter();deg=Counter()
    for i,j in E:
        if i==j:c['self']+=1
        else:deg[i]+=1;deg[j]+=1
    cap={i:(o.d if (i,i)in E else 1)*o.mult for i,o in enumerate(O)}
    h,U=clique(N,E,cap)
    print(m,len(O),len(E),'self',c['self'],'deg',deg.most_common(3),'max',h,'unweighted',clique(N,E)[0],'time',round(time.monotonic()-t,2),flush=True)
    if detail:
        for i in U[:12]:
            a=O[i];print(i,a.d,a.mult,a.mask.bit_count(),a.occurrences[:4],resid(T0.A,tuple(map(int,a.y)))if a.d==1 else '-',flush=True)
if __name__=='__main__':mains(test0)
