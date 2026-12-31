"""Forced radius transitivity, observation-pair transitivity, and rank-three windows."""
from Erdos827Tail import *
def closure0(i,E):
    L=set(frame0(FRQ[i])+E)
    while True:
        R=eqtable(tuple(sorted(L)),6)
        for a,b in C(V,2):
            if max(Counter(R[tri(a,b,k)]for k in V if k not in(a,b)).values())>2:return 'triple',None
        for j in YX:
            if not simple(FRQ[i],R,j):return 'old',None
        L=set(e for e in C(TT,2)if R[e[0]]==R[e[1]])
        n0=len(L);M=defaultdict(set)
        for e in L:
            a,b=obase(e)
            if len(b)==2:M[a].add(b)
        for obs,bases in M.items():
            for b,c in C(bases,2):
                if len(b&c)==1:L.add(ecode(mark(tuple(sorted((b^c)|obs)),tuple(obs))))
        for A in face:
            if values(R,A)==2 and max(Counter(R[t]for t in C(A,3)).values())>2:
                L.update(C(C(A,3),2))
        if len(L)==n0:break
    return 'pass',R
def eval0(i,E):
    stat,R0=closure0(i,E)
    if stat!='pass':return stat
    F0=[]
    for w in WIN:
        marks0=[a for a in C(w,4)if values(R0,a)<4]
        m=len(marks0)
        n=values(R0,w)
        if m==2 and n<8:return 'k2'
        if m<=1 and n<8 and (not m or values(R0,marks0[0])!=1 or n<7):return 'k01'
        if m==1 and values(R0,marks0[0])==2 and n<8:return 'k1'
        if m==3:
            base0=set.intersection(*map(set,marks0))
            for a in marks0:
                if values(R0,a)<4 and not any(R0[b]==R0[c]for b,c in [mark(a,tuple(base0))]):
                    F0.append(w)
    return 'open'if not F0 else 'k35'
def stats0(i):
    print('logic',i,Counter(eval0(i,E)for E in tailcases(i)if rank(i,E)==5),flush=True)
if __name__=='__main__':
    for i in map(int,sys.argv[1:]):stats0(i)

