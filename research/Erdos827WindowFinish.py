"""Terminal exact tests for a clique in Erdos827OneWindow, over Q with metric h.
Never form the compositum of five root fields.
"""
from Erdos827OneWindow import *
from flint import fmpq_mat
from itertools import product
R3=fmpq_mpoly_ctx.get(('t0','t1','t2'))

def lifted(c,i):
    return R3.from_dict({tuple(j if k==i else 0 for k in range(3)):x
             for j,x in enumerate(c.coeffs()) if x})

def polynomial_of_ratio(a,b,mods):
    """An annihilating polynomial on all components with b nonzero."""
    dims=tuple(m.degree() for m in mods)+(1,)*(3-len(mods))
    assert max(dims)<=8
    base=list(product(*(range(d) for d in dims)))
    n=len(base)
    pivot={t:i for i,t in enumerate(base)}
    gs=[lifted(m,i) for i,m in enumerate(mods)]
    def reduce(f):
        for g in gs:f=f%g
        return f
    def action(f):
        f=reduce(f)
        M=fmpq_mat(n,n)
        for j,k in enumerate(base):
            w=reduce(f*R3.from_dict({k:Q(1)}))
            for t,c in w.to_dict().items():M[pivot[t],j]=c
        return M
    B=action(b)
    A=action(a)
    if B.rank()==n:
        return B.solve(A).charpoly()
    # Different embeddings may put two points on top of each other.
    # Evaluate an inverse polynomial away from b=0, with arbitrary value at 0.
    c=B.charpoly()
    while not c[0]:c=c//X
    if not c.degree():raise ValueError('no valid denominator')
    h=(ONE-c/c[0])//X
    u=R3.constant(Q(0))
    for j in reversed(h.coeffs()):u=reduce(u*b+j)
    return action(u*a).charpoly()

def key(P,ball):
    if P.degree()==1:return str(P),0
    matches=[]
    for f,m in P.factor()[1]:
        rr=sorted(roots(f),key=lambda x:x.mid())
        assert all(a<b for a,b in zip(rr,rr[1:]))
        for j,t in enumerate(rr):
            if t.overlaps(ball): matches.append((str(f/f[f.degree()]),j))
    if len(matches)!=1:raise ArithmeticError('increase precision for real-root selection')
    return matches[0]

def verify(b,h,extra,marked=False):
    h=Q(h)
    b=[tuple(map(Q,x)) for x in b]
    assert h>0
    indices=range(len(b)+len(extra))
    P=[tuple(map(arb,x)) for x in b]+[q.box for q in extra]
    def tensor(t):
        mods=[]
        U=[]
        for i in t:
            if i<len(b):U.append(tuple(map(R3.constant,b[i])))
            else:
                p=extra[i-len(b)]
                U.append(tuple(lifted(x,len(mods)) for x in p.coords))
                mods.append(p.field.mod)
        return U,mods
    def values(U):
        a,b0,c=U
        e,f=minus(b0,a),minus(c,a)
        D=det(e,f)
        E,F=norm(e,h),norm(f,h)
        return ((D,D*0+1),(D*D,E*F*norm(minus(e,f),h)),
                (2*D*a[0]+E*f[1]-F*e[1],2*D),
                (2*h*D*a[1]+F*e[0]-E*f[0],2*h*D))
    @lru_cache(None)
    def exact(t,j):
        U,mods=tensor(t)
        a,b0=values(U)[j]
        f=polynomial_of_ratio(a,b0,mods)
        num,den=values([P[i] for i in t])[j]
        return key(f,num/den)
    data={}
    for t in choose(indices,3):
        r=values([P[i] for i in t])
        if r[0][0].contains(0):
            if exact(t,0)==('x',0):return {'GP':False,'collinear':t}
            raise ArithmeticError('increase precision for orientation')
        data[t]=[a/v for a,v in r]
    def same(t,u,j):
        return data[t][j].overlaps(data[u][j]) and exact(t,j)==exact(u,j)
    mark=set()
    for w in choose(indices,4):
        a,b1,c,d=w
        if all(same((a,b1,c),(a,b1,d),j) for j in (2,3)):
            return {'GP':False,'cyclic':w}
        if any(same(t,u,1) for t,u in choose(choose(w,3),2)):mark.add(w)
    good=[]
    window=0
    covered=0
    for z in choose(indices,5):
        window+=1
        if any(w in mark for w in choose(z,4)):covered+=1
        elif not any(same(t,u,1) for t,u in choose(choose(z,3),2)):good.append(z)
    return {'GP':True,'tested':window,'good':good,'marked':covered,
            'success':not good and (not marked or covered==window)}

def supported_graph(g,valid_triple,need=8):
    """Iterated common-neighbor test. Only triples from real candidates count."""
    graph=[set(a) for a in g]
    for i,ns in enumerate(g):
        for j in ns:
            assert j>i
            graph[j].add(i)
    @lru_cache(maxsize=200000)
    def ok(t):
        return valid_triple(t)
    changed=True
    while changed:
        changed=False
        for i in range(len(g)):
            for j in list(graph[i]):
                if j<i:continue
                shared=graph[i]&graph[j]
                n=0
                if len(shared)>=need-2:
                    for k in shared:
                        if ok(tuple(sorted((i,j,k)))):
                            n+=1
                            if n>=need-2:break
                if n<need-2:
                    graph[i].remove(j)
                    graph[j].remove(i)
                    changed=True
    return [{j for j in a if j>i} for i,a in enumerate(graph)]

def complete(base,metric=1,marked_only=False):
    points,g,s=run(base,metric,marked_only,target=2)
    def valid(t):
        return verify(base,metric,[points[k] for k in t],marked_only)['success']
    g=supported_graph(g,valid)
    s['supported_edges']=sum(map(len,g))
    s['cliques-8']=0
    s['accepted']=[]
    for ids in cliques(g,8):
        s['cliques-8']+=1
        ans=verify(base,metric,[points[j] for j in ids],marked_only)
        if ans.get('success'):
            assert ans['tested']==1287
            s['accepted'].append({'ids':ids,'witness':[points[j].info() for j in ids],
                                  'test':ans})
    return s
if __name__=='__main__':
    with open(sys.argv[1]) as f:job=json.load(f)
    print(json.dumps(complete(**job)))
