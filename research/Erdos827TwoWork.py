"""Produce and verify isolated-attachment bounds."""
from Erdos827TwoTrial import *
from itertools import islice
from pathlib import Path
import json
work=Path('Erdos827TwoLogs')
def record(m,ntrials=50,cut=0,limit=0):
    t0=time.monotonic()
    Y=data(m)
    L=claims(Y)
    S=list(islice(Y.samples(),ntrials))
    work.mkdir(exist_ok=True)
    f=work/('%d_%d'%m)
    history=[] if not f.is_file() else [json.loads(l)for l in f.read_text().splitlines()]
    print('begin',m,len(S),len(L),len(Y.all),len(history),flush=True)
    assert len(S)==ntrials
    ct=Counter()
    with f.open('a') as w:
        for k0,ij in enumerate(L):
            if k0<len(history): 
                assert list(ij)==history[k0][0]
                continue
            need,H=find(Y,ij,S)
            print(json.dumps((ij,need,H),separators=(',',':')),file=w,flush=True)
            ct['ok'if not need else 'bad']+=1
            if not need:ct['checks']+=sum(len(a)for i,a in H)
            if k0%200==199:print('at',m,k0,ct,round(time.monotonic()-t0,1),flush=True)
            if limit and sum(ct[q]for q in ('ok','bad'))>=limit:break
    print('done',m,ct,round(time.monotonic()-t0,1),flush=True)
if __name__=='__main__':
    for z in sys.argv[1:]:
        if ',' in z:record(tuple(map(int,z.split(','))))
        else:
            for i in range(len(factors(int(z)))):record((int(z),i))

