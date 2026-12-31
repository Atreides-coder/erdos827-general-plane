from Erdos827IsoForbid import *
@cache
def extended(L):
    new=list(L)
    while True:
        by=defaultdict(set)
        rel=eqtable(tuple(new))
        for a,b in C(rel,2):
            if rel[a]!=rel[b]:continue
            o,d=obase((a,b))
            if len(d)==2:by[o].add(d)
        changes=False
        for o,ls in by.items():
            for a,b in C(ls,2):
                if a&b:
                    j,k=a^b
                    x,y=(tri(j,k,i)for i in o)
                    if rel[x]!=rel[y]:
                        changes=True
                        new.append((x,y))
        if not changes:return tuple(new)
def rule(L,B):
    return tightening(extended(L),B)
def strengthen():
    modify()
    ic.runcheck=rule
def remain(inds):
    known=pool()
    for i in inds:
        m=M[i]
        fail=[]
        with open('Erdos827IsoWork/%02d.closure'%i,'a') as out:
            for l,h in claims(m):
                if (i,l,h)in known:continue
                need,hist=find(m,l,h,390)
                print('test',i,l,h,'left',need,flush=True)
                if need:fail.append((l,h,need))
                else:print(encode(i,l,h,hist),file=out,flush=True)
        print('fixed',i,fail,flush=True)
if __name__=='__main__':
    strengthen()
    remain(list(map(int,sys.argv[1:])))

