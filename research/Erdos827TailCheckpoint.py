"""Non-proof checkpoint for full rank old faces. Does not require any /tmp files when checking the saved checkpoint."""
from pathlib import Path
from collections import Counter
from itertools import chain
import json,sys
home=Path('Erdos827TailTables/full-research')
def source(d,i):
    f=d/('%02d'%i)
    L=[json.loads(t)for t in f.read_text().splitlines()] if f.exists()else []
    assert len(dict(L))==len(L)
    return dict(L)
def checkpoint(freeze=False):
    if freeze:home.mkdir(exist_ok=True,parents=True)
    H=Counter()
    records=[]
    for i in range(43):
        allj=source(Path('Erdos827TailTables/old'),i)
        path=home/('%02d.json'%i)
        if freeze:
            data=[json.loads(Path('/tmp/827tw',str(i)).read_text()),*[source(Path('/tmp/827'+x),i)for x in ('ts','tf')]]
            path.write_text(json.dumps(data,separators=(',',':')))
        W,X,Y=json.loads(path.read_text())
        x,y=set(map(int,X)),set(map(int,Y))
        assert not x&y and (x|y)<=allj.keys()
        rest=allj.keys()-(x|y)
        H.update({'total':len(allj),'initial':len(x),'fast':len(y),'open':len(rest)})
        records.append([i,sorted(rest)])
    if freeze:(home/'pending.json').write_text(json.dumps(records))
    assert records==json.loads((home/'pending.json').read_text())
    print('Index integrity only, no validation of the mathematics',H)
    assert H==Counter(total=22240,initial=1217,fast=19775,open=1248)
if __name__=='__main__':checkpoint('freeze'in sys.argv)
