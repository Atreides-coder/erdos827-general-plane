from Erdos827TailWeights import *
def badpart(s0):
    return s0 in ('inf','zero','ort','0','1','2','3','pole')
def chartpoly(f,l,d,n,D0):
    return sum((c*n**j*D0**(d-j)for j,c in enumerate(coefficients(f,3+l))),Z0)
@cache
def matches(i,l):
    q,r=FRQ[i][l],FRQ[i][1-l]
    P=motion(q,l);Q=motion(r,1-l)
    fw=form(OLD+(P,),qmark(r,4))
    assert fw
    A={};a,b,c=qtr(r)
    N=sub(P,0,OLD[b]);G=sub(P,1,OLD[b])
    V=tuple(chartpoly(f,1-l,2,N,G)for f in Q)
    for tag,g in gridq(q,l).items():
        if badpart(tag)or not g or fw%g:continue
        if any(not f%g for f in (N,G,P[2],V[2])):continue
        if any(sub(P,d,V)%g for d in (0,1)):continue
        for label0,h0 in gridq(r,1-l).items():
            if not h0 or badpart(label0)or h0.degrees()[4-l]!=g.degrees()[3+l]:continue
            if not chartpoly(h0,1-l,h0.degrees()[4-l],N,G)%g:
                assert tag not in A
                A[tag]=label0
    return A
def atsame(e):
    ob,b=obase(e)
    if len(b)==2:return int(not {4,5}<=ob)
    if any(4 in t0 and 5 in t0 for t0 in e):return 2
    return 0
def diagonal(i,S,K,B):
    U={k:Counter(d)for k,d in B.items()}
    M=matches(i,0)
    assert {b:a for a,b in M.items()}==matches(i,1)
    for j,E in items(i):
        if (0,E)not in S or (1,E)not in S:continue
        a,b=[atsame(e)for e in E]
        if not a*b:continue
        for u0,v0 in M.items():
            base0=K.get(E,{}).get((u0,v0),(0,0,0))
            m=base0[-1]if len(base0)==4 else base0[0]*base0[1]+base0[2]
            delta=max(0,a*b-m)
            if not delta:continue
            U.setdefault((0,E),Counter())[u0]+=delta
            U.setdefault((1,E),Counter())[v0]+=delta
    return U
def test(i):
    S,C0=rawbounds(i);H=guess(i,S)
    A=decode(i)
    B=diagonal(i,S,H,A)
    T,C0=deficit(i,S,B)
    print(i,matches(i,0),sum(T.values()),C0,T.most_common(8),flush=True)
if __name__=='__main__':
    for i in map(int,sys.argv[1:]):test(i)
