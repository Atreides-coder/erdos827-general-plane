"""Conic pair transcripts. Each describes a superset of all geometric
solutions in the projective special fibre over one common specialization."""
from Erdos827ConicProj import *
import json
from pathlib import Path
@cache
def trial_no(i):
    for n in range(200):
        A,K,seed,j=stage(i,n)
        if all(q.ty!='H' or pow(-br[1][0]*br[1][2],(p-1)//2,p)==1 for q,br in K):
            return n
    assert False
@cache
def info0(i):
    return stage(i,trial_no(i))
def prepare(i,r,h):
    return agent(i,r,h,trial_no(i))
def key(f):return tuple(map(int,f*pow(int(f[f.degree()]),-1,p)))
def unpack(u):return nmod_poly(list(u),p)
def proof(i,r,h,trace=False):
    if (i,r,h)==(6,1,2):return "unused"
    rr,co,F,A,ss=prepare(i,r,h)
    if not outer(rr,M[i],ss):
        if trace:
            for row in rr.values():
                for E,f in row.items():
                    if tuple(f.degrees())!=(deg(M[i],ss,E,5),deg(M[i],ss,E,6)):
                        return ('deg',E,f.degrees(),(deg(M[i],ss,E,5),deg(M[i],ss,E,6)))
        return 'outer'
    G=possible(rr,(0,3,4)if (i,r,h)==(6,0,1)else None)
    if G is None:return 'horizontal'
    return sorted((key(u),key(v))for u,v in G)
def record(i):
    A,K,a,b=info0(i);print('type',i,a,b,'conics',len(K),flush=True)
    path=Path('Erdos827FibreWork')
    path.mkdir(exist_ok=True)
    with (path/('%02d'%i)).open('w') as file:
        for r,h in C(range(len(K)),2):
            out=proof(i,r,h)
            if isinstance(out,str):print('missing',i,r,h,out,flush=True)
            print(json.dumps((r,h,out),separators=(',',':')),file=file,flush=True)
    print('done',i,flush=True)
def read(i):
    rows={}
    for s0 in Path('Erdos827FibreWork/%02d'%i).read_text().splitlines():
        r,h,li=json.loads(s0)
        rows[r,h]=[(tuple(x),tuple(y))for x,y in li] if type(li)==list else li
    return rows
if __name__=='__main__':
    for i in list(map(int,sys.argv[1:]))or [1,0,3,8,6,2,4,5,7,9,10,11,12]:record(i)

