"""The remaining off-hyperbola three-mark orientations."""
import Erdos827OneSearch as job
import Erdos827OnePassive as op
import Erdos827Bridge as br
import Erdos827BridgeH as hc
from Erdos827OnePassive import *
extra=[(0,7),(0,22),(0,12),(15,22),(3,17),(4,17),(3,23)]
def more_degree(m):
    seed={(0,12):1,(3,17):4}.get(m,0)
    Q,V,H=cubic(seed,m)
    assert Q.degree()==2 and sum(n for h,n in Q.factor()[1])==1
    return seed,Q.degree()
def extend():
    if len(M)==6:M.extend(extra)
    job.degree_check=more_degree
def cover():
    sig={canonical(zmarks(m)):m for m in M}
    assert len(sig)==13
    cnt=Counter()
    for bases in product(*(C(set(I)-{i},2) for i in (2,3,4))):
        obs=[set(I)-{i}-set(a) for i,a in enumerate(bases,2)]
        if len(set(bases))<3 or len({tuple(sorted(a))for a in obs})<3:continue
        z=[tuple(tri(*a,h) for h in o)for a,o in zip(bases,obs)]
        cnt[sig[canonical(z)]]+=1
    assert set(cnt)==set(M)
    print('all nonrepeating labels:',[(m,cnt[m])for m in M])
if __name__=='__main__':
    extend()
    cover()
    if '--search' in sys.argv:job.main(range(6,13))
    else:hc.run(extra)

