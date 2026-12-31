"""The pure shared-edge variant of Erdos827DoubleExtension.
Only active shared-edge components are counted. No field bound or bound
on the number of triangles of any one radius is used.
"""
from itertools import combinations as ch
from collections import Counter
from pathlib import Path
import Erdos827DoubleExtension as ex

def shared_only(mark,pair=None):
    # Edges represent chosen comparisons. Only contact through an actual
    # common triangle merges components. No radius-value merging on the fly.
    groups=[set(c) for c in ex.classes]
    for a,b in [mark] if pair is None else [mark,pair]:
        if len(set(a)&set(b))!=2:return False
        block={tuple(sorted(a)),tuple(sorted(b))}
        for g in groups[:]:
            if g&block:
                block.update(g)
                groups.remove(g)
        if len(block)>3 or (0,2,4) in block:return False
        groups.append(block)
    return True

def check_group(g):
    seen={next(iter(g))}
    for _ in range(len(g)):
        seen.update({x for x in g if any(len(set(x)&set(y))==2 for y in seen)})
    assert len(g)<=3 and seen==g

def main():
    if not __debug__:raise RuntimeError('assertions required')
    orig=ex.ok
    try:
        ex.ok=shared_only
        systems=list(ex.dp.systems(False))
        for ex.p,ex.slope,cases in [
            (1000000007,37,[(665,516185277),(677,877807898)]),
            (1000000009,71,[(665,844062220),(677,755913868)])]:
            for no,ex.root in cases:
                ex.setup(no,Path(ex.__file__).with_name(f"Erdos827Double{no}.txt").read_text().strip(),systems)
                assert ex.cv(ex.f)==0 and ex.cv(ex.f.derivative())!=0
                ex.check_real()
                ex.F=ex.lift(ex.f)
                assert ex.good==[(i,j,4,5) for i,j in ch(range(4),2)]
                assert {(0,2,4),(1,2,4)} in ex.classes
                for g in ex.classes:check_group(g)
                shared=[tuple(sorted(set(x)|set(y))) for g in ex.classes
                        for x,y in ch(g,2) if len(set(x)&set(y))==2]
                assert len(shared)==len(set(shared))==9
                assert set(shared)=={t for t in ch(range(6),4) if t not in ex.good}
                stats=Counter()
                for T in ch(range(6),3):
                    if T[-1]<4:continue
                    for i in T:
                        j,k=sorted(set(T)-{i})
                        for cir in (False,True):
                            ex.check((i,j,k,cir),stats)
                assert stats['capacity']+stats['charts']==96
                assert stats['capacity']=={665:30,677:21}[no]
                print(no,ex.p,dict(stats),flush=True)
    finally:
        ex.ok=orig
if __name__=='__main__':main()
