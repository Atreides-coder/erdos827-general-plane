"""A 12-point pure four-set cover without full pentads sharing four points costs >=132.
Reuses the 11-point minimal cover cache. With --fresh also rebuild that cache.
"""
from collections import Counter
from itertools import combinations as C
from tempfile import TemporaryDirectory
from pathlib import Path
import gzip, subprocess,sys
if not __debug__:raise RuntimeError('assertions required')
import Erdos827Packing132 as P
def main():
    if sys.argv[1:] not in ([],['--fresh']): raise SystemExit('use --fresh or no argument')
    with TemporaryDirectory() as d:
        with gzip.open(P.HERE/'Erdos827ElevenMinimal87.txt.gz','rt') as f:text=f.read()
        if sys.argv[1:]:assert P.regenerate(d).split()==text.split()
        rows=[tuple(map(int,line.split())) for line in text.splitlines()]
        assert len(set(rows))==len(rows)==4947
        screened=Counter(); kept=[]
        for row in rows:
            H=set(row)
            assert len(H)==len(row) and all(i>0 and i<2048 and i.bit_count()==4 for i in H)
            hits={w:sum(m in H for m in A) for w,A in P.FACETS[11]}
            assert min(hits.values())>=1
            full=[w for w,dw in hits.items() if dw==5]
            allowed=all((a&b).bit_count()<4 for a,b in C(full,2))
            screened[len(row),allowed]+=1
            if allowed:kept.append(' '.join(map(str,row)))
        print(sorted(screened.items()),flush=True)
        assert screened=={(84,False):3,(86,False):218,(86,True):11,(87,False):4675,(87,True):40}
        exe=Path(d)/'run'
        subprocess.run(['c++','-I',str(P.HERE),'-std=c++17','-O3',str(Path(__file__).with_suffix('.cpp')),'-o',str(exe)],check=True)
        subprocess.run([str(exe)],input='\n'.join(kept)+'\n',text=True,check=True)
if __name__=='__main__': main()
