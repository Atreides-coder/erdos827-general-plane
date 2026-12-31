from Erdos827RingJointCert import *
import json
from pathlib import Path
def permute(t0):return tuple(sorted(({0:2,2:0,3:5,5:3}.get(k,k) for k in t0)))
all0=records(WINDOWS[0])
all1=[tuple(sorted(map(permute,e)))for e in all0]
assert len(all0)==len(set(all1))==27 and set(all1)==set(records(WINDOWS[1]))
swap=(1,0,2,3)
def images(i):
    tm=perf_counter()
    e=all0[i]
    H=clean(build(form0(*e)))
    assert not any(H.degrees()[4:])and H
    a0=H.degrees()
    S=[[spec(H,k)for k in range(4)],[spec(H,swap[k],(3,2,5,7))for k in range(4)]]
    print(i,names(e),names(all1[i]),len(H),a0[:4],[[t.degree()for t in l] for l in S],round(perf_counter()-tm,2),flush=True)
    assert all(q.degree()==a0[j]for v0,km in zip(S,(range(4),swap)) for q,j in zip(v0,km))
    return S
def cross(table):
    candidates={}
    for i in sorted(table):
        for j in sorted(table):
            L=[a.gcd(b)for a,b in zip(table[i][0],table[j][1])]
            if any(l.degree()>0 for l in L):candidates[i,j]=tuple(x.degree()for x in L)
    return candidates
def encode(S):return [[[int(y)for y in f.coeffs()]for f in q]for q in S]
def decode(S):return [[nmod_poly(r,p)for r in q]for q in S]
def run(save=False):
    folder=Path('/tmp/827ringcross')
    if save:folder.mkdir(exist_ok=True)
    T={}
    for i in range(27):
        j=folder/str(i)
        if save and j.exists():T[i]=decode(json.loads(j.read_text()));continue
        u=images(i)
        if save:j.write_text(json.dumps(encode(u)))
        T[i]=u
    v=cross(T)
    print('common',len(v))
    for (i,j),c0 in v.items():print(i,j,names(all0[i]),names(all1[j]),c0)
    assert set(v)=={(5,5),(10,25),(21,21),(25,10)}
    return v
if __name__=='__main__':run('save'in sys.argv)

