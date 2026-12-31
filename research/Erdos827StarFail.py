from Erdos827StarShift import *
from Erdos827ThreeJoint import joint
def inspect(i,j,B,n=50):
    E=trials(i)[j];L=initial(FR[i])+E
    Z=list(rawsteps(i,E,n,B))
    tests=Counter();seen=set();fr=Counter();gp0=defaultdict(set)
    print('id',i,j,'E',show(E),flush=True)
    for X,A in Z[:20]:
        for c in range(2):
            r=A[c]
            for a,b in r.roots():
                P=residue(X,A,E,int(a),c)
                if not P:continue
                for pts in P:
                    if tuple(pts)in seen:continue
                    seen.add(tuple(pts))
                    H=classify(X,*pts[-2:])
                    if H!='pass':
                        if H=='gp':
                            for k in C(V,4):
                                r0=[RR(*(pts[a]for a in b))for b in C(k,3)]if ep.gp(pts)else []
                                if len(set(r0))==1:fr[H,'cc',k]+=1
                            if not ep.gp(pts):
                                for k in C(V,3):
                                    if not area(*(pts[a]for a in k))%p:fr[H,'line',k]+=1
                        else:fr[H]+=1
                        continue
                    if tests['count']>=5:continue
                    tests['count']+=1
                    q=prove6(L,tuple(pts));tests[q]+=1
                    if q:continue
                    S=ep.rows(L,pts)
                    rr=ep.check6(L,pts,6)
                    try:g=joint(L,pts)
                    except (AssertionError,ValueError,ZeroDivisionError):g='err'
                    gp0[rr[0]if rr else -1,g].add(len(S))
    print(dict(tests),fr.most_common(5),dict(gp0),flush=True)
    print('check96',bool(output(i,E,n,B)),flush=True)
if __name__=='__main__':
    for i in map(int,sys.argv[1:]):
        B,_=extra0(i);j0=sorted(left(i))
        for j in j0:
            if ranks(i,trials(i)[j])==5:inspect(i,j,B,96)
