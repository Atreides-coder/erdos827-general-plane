"""Complete audit of the rank-two centre, including the exact allowed exceptions."""
from Erdos827TailDifferential import *
from Erdos827TailLogic import closure0
from Erdos827Tail import *
import Erdos827TailKite as kite
HOME=Path('Erdos827TailTables/old')
SAT={(3,454):4,(3,576):4,(13,578):3,(17,460):4,(17,573):4}
DIFF={(12,432):3,(39,269):3,(41,505):3,(18,609):4,(35,308):4,(35,318):3}
RING=(23,75)
HELD={(5,61),(14,59),(19,59),(24,159),(25,167),(26,61),(26,194),(27,108),(27,171),(28,165),(31,61),(38,61),(41,55),(42,55)}
def coverage():
    frames=set()
    def valid(f,L):
        R0=eqtable(L)
        for a,b in C(V,2):
            if max(Counter(R0[tri(a,b,k)]for k in V if k not in (a,b)).values())>2:return
        if all(simple(f,R0,j)for j in YX):return R0
    for f in product(range(24),repeat=2):
        if f[0]//6!=f[1]//6 and valid(f,frame0(f)):frames.add(min(fracts(f,g)for g in dgroup()))
    assert sorted(frames)==FRQ and len(frames)==43
    cnt=Counter()
    for i,f in enumerate(FRQ):
        j,k=remaining(f);core0=set(V)-{j,k}
        a,b,z0=rows0(f)
        for w,group in [(j,a),(k,b)]:
            expected=[e for e in C(TT,2)if through(e)<=core0|{w} and {4,5,w}<=through(e)]
            assert len(expected)==27 and set(expected)==set(group)
        assert set(z0)==set(C(C(sorted(core0),3),2))
        def key(E):
            R0=valid(f,frame0(f)+tuple(E))
            if not R0:return
            E0=tuple(e for e in C(TT,2)if R0[e[0]]==R0[e[1]])
            return min(tuple(sorted(act(g,e)for e in E0))for g in stab0(f))
        keys={key((e,))for e in z0}|{key(t0)for t0 in product(a,b)}
        keys.discard(None)
        table=tailcases(i)
        assert {key(e)for e in table}==keys and len(table)==len(keys)
        cnt.update((len(E),rank(i,E))for E in table)
    assert cnt==Counter({(1,4):238,(2,4):67,(2,5):22240})
    print('coverage',len(frames),dict(cnt),flush=True)
def topology(i,j,E):
    st,r=closure0(i,E)
    assert st=='pass'
    if (i,j)==RING:
        ring=[(0,2,3),(1,2,3),(1,3,4),(1,4,5),(0,4,5),(0,2,5)]
        assert len({r[t]for t in ring})==1
        assert all(len(set(ring[x])&set(ring[y]))==(2 if (x-y)%6 in(1,5)else (0 if (x-y)%6==3 else 1)) for x,y in C(range(6),2))
        return 'cycle'
    assert (i,j)in HELD
    for a,b in C(V,2):
        for S in C([q for q in V if q not in (a,b)],3):
            if all(r[tri(a,c,d)]==r[tri(b,c,d)]for c,d in C(S,2)):
                assert set(V)-{a,b,*S}<=set(D)
                return 'triple'
    raise AssertionError((i,j))
def freeze():
    HOME.mkdir(exist_ok=True,parents=True)
    for i in range(43):
        data=dict(map(json.loads,(D0/('%02d'%i)).read_text().splitlines()))
        assert set(data)=={j for j,E in items(i)}
        with (HOME/('%02d'%i)).open('w')as out:
            for j,E in items(i):
                k=i,j
                if k in SAT:a=['sat',SAT[k]]
                elif k in DIFF:a=['diff',DIFF[k]]
                elif k==(18,87):a=['kite']
                elif k==RING or k in HELD:a=[topology(i,j,E)]
                else:a=data[j];assert a[0]in OK0
                print(json.dumps([j,a],separators=(',',':')),file=out)
def checkframe(i):
    M=TBase(i);pieces=list(map(json.loads,(HOME/('%02d'%i)).read_text().splitlines()))
    C0=Counter()
    for (j,E),(z,a) in zip(items(i),pieces,strict=True):
        assert j==z and rank(i,E)==5 and len(E)==2
        k=(i,j)
        if k in SAT:
            assert a==['sat',SAT[k]] and sliceproof(M,E,SAT[k],False)==['sat',SAT[k],False,[]]
        elif k in DIFF:
            assert a==['diff',DIFF[k]] and diff(M,E,DIFF[k])==['diff',DIFF[k],False,[]]
        elif k==(18,87):
            assert a==['kite'];kite.check()
        elif k==RING or k in HELD:assert a==[topology(i,j,E)]
        else:
            assert a[0]in OK0
            replayface(M,E,a)
        C0[a[0]]+=1
    print('frame',i,len(pieces),sorted(C0.items()),flush=True)
    return C0
if __name__=='__main__':
    if not __debug__:raise RuntimeError("run without -O")
    if sys.argv[1:]==['freeze']:freeze()
    elif sys.argv[1:]==['coverage']:coverage()
    elif sys.argv[1:]==['all']:
        H=Counter()
        for i in range(43):H+=checkframe(i)
        print('TOTAL',sorted(H.items()),sum(H.values()),flush=True)
        assert H==Counter(ok=21604,const=599,divisor=10,sat=5,diff=6,kite=1,triple=14,cycle=1)
    else:
        for i in map(int,sys.argv[1:]):checkframe(i)

