"""Local seven-point incidence lemma. Pure Python, no SAT solver or geometric sampling."""
from itertools import combinations, product
A=set(range(5))
V=set(range(7))
edges=list(combinations(range(5),2))
def all_links(g):
    # e=ij is 1 iff (A\{i,j}) + x is good
    for row in product((0,1),repeat=10):
        if all((i<g)+sum(b for e,b in zip(edges,row) if i in e) in (0,3) for i in A):
            yield row
def candidates(g,L,R):
    # good[ijk] is indexed by the OMITTED triple in seven points
    G={frozenset([5,6,i]):int(i<g) for i in A}
    for pair,a,b in zip(edges,L,R):
        G[frozenset(pair+(6,))]=a
        G[frozenset(pair+(5,))]=b
    for row in product((0,1),repeat=10):
        for pair,b in zip(edges,row):G[frozenset(A-set(pair))]=b
        def omissions(e):
            return frozenset(j for j in V-set(e) if G[frozenset(e+(j,))])
        B={e:omissions(e) for e in edges if len(omissions(e)) not in (0,3)}
        if any(len(b)==1 for b in B.values()):continue
        # Two exceptional five-sets sharing four points force an orthocentric quadruple.
        # That quadruple is bad, and its three extensions have 2 or 4 good faces.
        Kedges=set()
        ok=True
        for e,f in combinations(B,2):
            U=frozenset(e+f)
            if len(U)!=3: continue
            clique=set(combinations(sorted(U),2))
            if G[U] or any(len(B.get(d,())) not in (2,4) for d in clique):
                ok=False;break
            Kedges.update(clique)
        if not ok or len(Kedges)>3:continue
        if any(len(b)==4 and e not in Kedges for e,b in B.items()):continue
        yield B
def check():
    for g in (2,5):
        rows=list(all_links(g))
        assert len(rows)==(3 if g==2 else 12)
        print("good faces",g,"links",len(rows))
        for L in rows:
            keep=list(candidates(g,L,L))
            if g==2:
                # In every solution an anchor triple T plus both exterior points has
                # exactly the two exterior omissions good, no orthocentric quadruple.
                print("".join(map(str,L)),len(keep),
                      sorted({str(sorted((e,sorted(v)) for e,v in B.items())) for B in keep}))
                assert keep and all(len(B)==2 and (0,1) in B and
                    any(set(e).isdisjoint({0,1}) and v=={5,6} for e,v in B.items()) for B in keep)
                assert len({e for B in keep for e in B if e!=(0,1)})==1
            else:
                assert not keep
                comp=tuple(1-i for i in L)
                assert comp in rows and not list(candidates(g,L,comp))
    print("12 equal and 12 complementary ordered links rejected for g=5")
if __name__=="__main__":check()

