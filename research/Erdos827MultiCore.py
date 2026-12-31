"""Minimal cover by actual labels for any number of good windows over the same 5-set."""
from Erdos827SingleSample import *
class Cover(Trim):
    def __init__(self,Y,S):
        super().__init__(Y,S)
        self.L=[list(w for w in Y.win if w in Y.locs[i]) for i in Y.codes]
        self.mask=[sum(1<<Y.win.index(w)for w in q)for q in self.L]
        self.whole=(1<<len(Y.win))-1
        self.available=[[i for i in Y.codes if self.mask[i]>>k&1 and i not in Y.all]for k,w in enumerate(Y.win)]
        self.line={}
    def mult(self):
        # The least uncovered window takes some label in any inclusion-minimal cover.
        Y=self.Y;done=set()
        def go(bits,ids,u):
            if bits==self.whole:
                if ids not in done:
                    done.add(ids)
                    if Y.status(ids)=='go':
                        yield ids,u
                return
            ell=((~bits)&(bits+1)).bit_length()-1
            for i in self.available[ell]:
                if any(self.mask[j]&self.mask[i]==self.mask[j]for j in ids):continue
                now=tuple(sorted(ids+(i,)))
                if conflict(Y,now):continue
                v=u
                for j in ids:
                    h=self.get(i,j)
                    v=h if v is None else v.gcd(h)
                    if v.degree()==0:break
                if v is not None and not v.degree():continue
                if len(now)>2:
                    if any(not self.mask[j]&~__import__('functools').reduce(int.__or__,(self.mask[l]for l in now if l!=j),0)for j in now):continue
                yield from go(bits|self.mask[i],now,v)
        yield from go(0,(),None)
    def single(self):
        return ()
def apply(m,A,E,W=WIN):
    Y=Data(m,W,table=E)
    assert not Y.all
    assert set(W)=={w for w in C(I,4)if fm.good([A[i]for i in w])}
    assert len(set(Y.eq.values()))==len(set(val0(A,t)for t in TT))
    assert all(val0(A,x)==val0(A,y)for x,y in E)
    F=Y.forms(A)
    if F is None:raise ValueError('degenerate')
    return Cover(Y,(None,A,F))
def coverbound(T0,flip=0,trace=False):
    ct,O=build(T0)
    n0=sum(o.d for o in O)
    c1,O=banorb(T0,O)
    if not O:return ct['labels'],n0,0,0,0
    E=pairfilter(T0.A,O,flip)
    cap=caparray(T0.A,O,E,True)
    h,U=clique(range(len(O)),E,cap)
    if trace:
        for i in U:
            v=O[i]
            print(i,v.d,cap[i],v.mult,resid(T0.A,tuple(map(int,v.y))) if v.d==1 else '-',v.occurrences[:2])
    return ct['labels'],n0,len(O),len(E),h
def singleprobe(j,flip=0,trace=False):
    ij=systems()[j][0]
    n,h=pick(j,90)
    assert n==0
    print('case',j,ij,'cert',h,flush=True)
    for seed,l,A in stages(j,h):
        T0=apply(j,A,forced0(ij))
        rr=coverbound(T0,flip,trace)
        print(j,seed,l,rr,flush=True)
        assert rr[-1]<=7
if __name__=='__main__':
    for j in (list(map(int,sys.argv[1:]))or range(12)):singleprobe(j)
