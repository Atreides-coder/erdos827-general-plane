"""Window-pair reductions on the 13 generic k=3 orbits.
All equality closures are purely necessary, including forced directions and
banned links already checked in the one-person certificates."""
from Erdos827Split import *
def through(e):
    return frozenset(e[0])|frozenset(e[1])
def obase(e):
    a,b=map(frozenset,e)
    return a^b,a&b
def ecode(e):
    return tuple(sorted(e))
def re(g,e):
    return ecode([tri(*(g[i]for i in t)) for t in e])
@cache
def syms(m):
    Z=tuple(zmarks(m))
    return [g+(5,) for g in permutations(I) if sorted(re(g,e)for e in Z)==sorted(map(ecode,Z))]
@cache
def passives(m):
    return set(data(m)[1])
@cache
def inputs(m):
    singles=set()
    for d in (0,1):
        singles.update(info(m,d,l).edge for l in range(39) if info(m,d,l))
    return [x for x in singles]
@cache
def common(m):
    o=eqtable(tuple(zmarks(m)))
    def ob(m,d):
        return {(u,o[v] if 5 not in v else v) for l in range(39)if info(m,d,l)for u,v in [info(m,d,l).edge]}
    return ob(m,0)&ob(m,1)
def prunes(m,l,h):
    E=old(m,l,h)
    eq=eqtable(E)
    if len(set(eq[t] for t in C(I,3)))<7:return 'old'
    groups=defaultdict(list)
    for t,r in eq.items():groups[r].append(t)
    for ts in groups.values():
        if max(Counter(e for t in ts for e in C(t,2)).values())>2:return 'triple'
    # comparisons simultaneously serving the two good windows
    for u,v in common(m):
        if eq[u]==eq[v]:return 'common'
    # All forced marked 4-sets, including those via paths
    ob=defaultdict(set)
    M4=defaultdict(set)
    for ts in groups.values():
        for x,y in C(ts,2):
            o,b=obase((x,y))
            if len(b)!=2:continue
            D=o|b
            M4[D].add(o)
            ob[o].add(b)
            if 5 not in D:continue
            if x in passives(m) or y in passives(m):return 'passive'
    # Same pair with many bases. For o containing 5 use common-observer exclusion.
    for o,bases in ob.items():
        if len(bases)<2 or 5 not in o:continue
        if any(b&c for b,c in C(bases,2)):return 'observer'
    # Each D of A can only acquire 2 or more marks from X via same H.
    for e in zmarks(m):
        D=through(e);o,b=obase(e)
        support=D|{5}
        ext=[(v,z) for v,z in M4.items() if 5 in v and v<=support]
        if len(ext)>2:return 'mult'
        if len(ext)==2:
            if any(o not in z for v,z in ext):return 'multi2'
    return 'test'
def canonpair(m,l,h):
    return min(tuple(sorted(re(g,e) for e in old(m,l,h)[-2:])) for g in syms(m))
def action(m):
    by=defaultdict(list)
    for l,h in pairs(m):
        tag=prunes(m,l,h)
        if tag=='test':by[canonpair(m,l,h)].append((l,h))
    # Avoid duplicate tests implied by the same two comparisons
    ans=[]
    for o,Ls in by.items():
        ans.append(Ls[0])
    return ans
def report(i):
    m=M[i]
    seed,j,A=next(first(m))
    ct=Counter(prunes(m,l,h)for l,h in pairs(m))
    ts=action(m)
    rems=Counter()
    kinds=Counter()
    for l,h in ts:
        tag,u=rem(m,l,h,seed,j)
        ty=''.join(sorted(v.ty for v in recs(m,l,h)))
        rems[tag,ty]+=1
        if u is not None:kinds[u.degree()]+=1
    print(i,len(ts),dict(ct),'extra/common',[(z,n)for z,n in rems.items() if z[0]!='ok'],'rootbound',sum(d*n for d,n in kinds.items()),flush=True)
if __name__=='__main__':
    for i in (list(map(int,sys.argv[1:]))or range(len(M))):report(i)

