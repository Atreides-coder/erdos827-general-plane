from Erdos827StarLine import *
from Erdos827StarInspect import ranks
from functools import cache
# all relabelings of the 3 branch labels with the old T fixed as a set
def maps(i):
    for t0 in perm(T):
        for r in perm(U):
            H=t0+r
            G0=tuple(t0[FR[i][r.index(a)]%3]+3*(FR[i][r.index(a)]//3)for a in U)
            if G0 in FR:yield FR.index(G0),H
@cache
def countmap(i):
    return tuple(maps(i))
def keyvary(i,E):
    for j,H in countmap(i):
        yield j,tuple(sorted(act(H,e)for e in E))
def key(i,E):
    return min(keyvary(i,E))
def samplelist(i):
    if min(j for j,h0 in countmap(i))<i:return []
    q={}
    for j,E in catalog(i):
        if ranks(i,E)==4:continue
        q.setdefault(key(i,E),j)
    return sorted(q.values())
def useful(i,k):
    return any(len(through(e))==4 for e in k)
def info0():
    for i in range(12):
        J=samplelist(i)
        if not J:continue
        print('i',i,FR[i],set(h0 for h0,_ in countmap(i)),len(J),Counter(typ(trials(i)[j])for j in J),flush=True)
def choice(i,E):
    for j,F in keyvary(i,E):
        for k in C(F,2):yield (j,k)
if __name__=='__main__':info0()
