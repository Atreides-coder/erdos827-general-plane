"""Recheck every eligible choice on four 8-point controls and a prior complete table."""
from Erdos827OneWindow import *
def trialsets():
    with open('Erdos827DirectTrial.txt') as f:
        for l in f:
            if l.startswith("exact witness "):
                yield [(Q(x,d),Q(y,d)) for x,y,d in (map(int,t.split(',')) for t in l[14:].strip().split(' | '))]
def classify(P):
    n=len(P)
    R=range(n)
    s={t: str(a/d) for t in choose(R,3) for a,d in [circle(P,t,Q(1))]}
    assert '0' not in s.values()
    assert all(cyclic(P,t,Q(1)) for t in choose(R,4))
    M=set(t for t in choose(R,4) if len({s[u] for u in choose(t,3)})<4)
    F={t:sum(u in M for u in choose(t,4)) for t in choose(R,5)}
    assert all(len({s[u] for u in choose(t,3)})<10 for t in F)
    return s,M,F

def prior():
    with open('Erdos827FivePointCompatibility.json') as f:data=json.load(f)
    base=[(2*x-y,y) for x,y in data['base']]
    ref=[]
    for t in data['vertices']:
        m=Poly(t['m'])
        a,c=[Poly(list(map(Q,t[v]))) for v in ('x','y')]
        l,r=[Q(x,data['denominator']) for x in t['t_bracket']]
        z,=[x for x in roots(m) if l<=x<=r]
        ref.append(Point(m,2*a-c,c,z))
    for i in I:
        points,adj,stats=run([base[j] for j in I if j!=i]+[base[i]],3)
        ids=[]
        for p in points:
            k,=[j for j,q in enumerate(ref) if coincides(p,q)]
            ids.append(k)
        assert len(set(ids))==len(ids)
        edges={tuple(sorted((ids[i],ids[j]))) for i,X0 in enumerate(adj) for j in X0}
        assert edges=={(a,b) for a,b in data['edges'] if a in ids and b in ids}
        print('metric3',i,stats,flush=True)
def controls():
    for j,P in enumerate(trialsets()):
        s,M,F=classify(P)
        c=Counter()
        for t,m in F.items():
            full=not any(not a for a in F.values())
            if full:
                if m not in [1,2]:continue
                if any(minus(P[i],P[k])==minus(P[l],P[d]) for i,d in choose(t,2)
                       for k,l in choose([u for u in t if u not in (i,d)],2)):continue
            elif m:continue
            rem=[i for i in range(len(P)) if i not in t]
            for w in choose(t,4):
                if w in M:continue
                u,=set(t)-set(w)
                b=[P[i] for i in (*w,u)]
                def quick(i):
                    a=sorted((*w,i))
                    if F[tuple(a)]:return True
                    return any(s[tuple(sorted((i,*e)))]==s[t0] for e in choose(w,2)
                               for t0 in choose(w,3))
                hit=[i for i in rem if quick(i)]
                points,stats=candidates(b,Q(1),full)
                ind=[]
                for i in rem:
                    f=[k for k,p in enumerate(points) if all(
                        (a-d)%p.field.mod==0 for a,d in zip(p.coords,P[i]))]
                    assert len(f)==int(i in hit)
                    ind+=f
                c['all']+=1
                c['expected']+=len(ind)
                c['tables_with_triple']+=len(ind)==3
                c['maxsize']=max(c['maxsize'],len(points))
                c['maxdegree']=max(c['maxdegree'],stats['candidate-max-degree'])
                g=graph(b,Q(1),[points[k] for k in ind],full,Counter())
                assert sum(map(len,g))==len(ind)*(len(ind)-1)//2
                c['edges_checked']+=sum(map(len,g))
        assert c['tables_with_triple']>0
        print('GP8',j+1,'marks',len(M),'zero',list(F.values()).count(0),dict(c),flush=True)
if __name__=='__main__':
    prior()
    controls()
