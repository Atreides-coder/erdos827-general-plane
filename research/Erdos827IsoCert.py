"""Projective subset-of-degrees certificate for isolated newcomers.
Only rational residues that are actually used need a six-anchor computation."""
from Erdos827Isolated import *
import os
from pathlib import Path

def sumset(fac):
    bits=1
    for a,n in fac:
        for _ in range(n):bits|=bits<<a.degree()
    return bits-1
def mask(U,ban=()):
    return sumset([(q,n) for q,n in U.factor()[1] if q.degree()!=1 or int(-q[0]/q[1]) not in ban])
def get(m,l,h,seed,j,z):
    A=points(m,seed)[j]
    if z in map(proj,A):return None
    def spec(f):return aspoly(f.compose(R.constant(z),s))
    g=spec(ring(m,0,seed,j)[l]).gcd(spec(ring(m,1,seed,j)[h]))
    roots=sorted((int(x),n) for x,n in g.roots())
    if sum(n for x,n in roots)!=g.degree():return None
    return [A+[((z+k*t0)%p,t0)]for t0,n in roots]
def runcheck(L,B):
    if not forced(L,B):return 'forbid'
    rr=check6(L,B,6)
    if rr and rr[0]<=6:return ''.join(map(str,rr[1]))+'='+str(rr[0])
    return None
def equation(m,l,h,seed,j):
    tag,u=rem(m,l,h,seed,j)
    if not u:return
    lin=sorted(int(z) for z,n in u.roots() if int(z) not in map(proj,points(m,seed)[j]))
    return u,lin
def find(m,l,h,ntrials=72):
    A=first(m)
    need=-1
    history=[]
    can=[]
    best=-1
    for row in range(ntrials):
        seed,j,pts=next(A)
        item=equation(m,l,h,seed,j)
        if item is None:
            if row==5 and not can and need==-1:break
            continue
        u,rs=item
        lower=mask(u)
        if (lower&need)!=need:
            need&=lower
            history.append((seed,j,[]))
        if not need:return need,history
        if rs:
            # Try one rational point, when possible
            can.append((seed,j,u,rs,need))
            best &= mask(u,rs)
        else:best&=lower
        if row>=8 and not (best&need) and any(len(rs)==1 and not (mask(u,rs)&need) for _,_,u,rs,_ in can):break
    L=old(m,l,h)
    seen=set()
    while need>0 and len(seen)<4:
        options=[]
        for seed,j,u,rs,_ in can:
            if (seed,j)in seen:continue
            nf=mask(u,rs)&need
            if nf==need:continue
            options.append((bin(nf).count('1'),len(rs),seed,j,u,rs))
        if not options:break
        _,_,seed,j,u,rs=min(options)
        seen.add((seed,j))
        cert=[]
        for z in rs:
            Bs=get(m,l,h,seed,j,z)
            if Bs is None:continue
            ans=[runcheck(L,B) for B in Bs]
            if None not in ans:cert.append((z,ans))
        test=mask(u,[z for z,r in cert])
        if (need&test)!=need:
            need&=test
            history.append((seed,j,cert))
    return need,history
def encode(i,l,h,hist):
    return ' '.join(map(str,[i,l,h]+[str(seed)+'/'+str(j)+''.join(':'+str(z)+''.join(','+w for w in rules)for z,rules in xs) for seed,j,xs in hist]))
def start(i,limit=100000,target='Erdos827IsoWork'):
    m=M[i];work=Path(target);work.mkdir(exist_ok=True)
    fn=work/('%02d'%i)
    prev=set()
    if fn.exists():prev={tuple(map(int,line.split()[1:3])) for line in fn.read_text().splitlines()}
    jobs=action(m)
    with fn.open('a') as a,(work/('%02d.left'%i)).open('w') as out:
        tot=0;bad=0
        for l,h in jobs[:limit]:
            if (l,h)in prev:continue
            tag,u=rem(m,l,h,*next(first(m))[:2])
            if tag in ('common','extra'):
                print(l,h,tag,file=out,flush=True)
                bad+=1
                continue
            need,history=find(m,l,h)
            if not need:
                print(encode(i,l,h,history),file=a,flush=True)
            else:
                print(l,h,need,encode(i,l,h,history),file=out,flush=True)
                bad+=1
            tot+=1
            if tot%100==0:print(i,tot,'of',len(jobs),'left',bad,flush=True)
        print(i,'end',tot,bad,flush=True)
if __name__=='__main__':
    for i in (list(map(int,sys.argv[1:]))or range(len(M))):start(i)

