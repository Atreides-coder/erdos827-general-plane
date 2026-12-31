"""Separate certificates with/without extra forbidden roots and direction closure."""
from Erdos827IsoClosure import *
def compile_table():
    T={}
    for f in sorted(Path('Erdos827IsoWork').iterdir()):
        if f.suffix in ('.left','.bad'):continue
        mode={'':'A','.more':'A','.trans':'B','.closure':'C'}[f.suffix]
        for line in f.read_text().splitlines():
            k,steps=parse(line)
            T[k]=(mode,steps)
    with open('Erdos827Isolated.txt','w')as out:
        for i,m in enumerate(M):
            for l,h in claims(m):
                mode,steps=T[i,l,h]
                print(mode,encode(i,l,h,steps),file=out)
def replay(deep):
    change()
    G={}
    for row in Path('Erdos827Isolated.txt').read_text().splitlines():
        assert row[0]in 'ABC'
        k,steps=parse(row[2:])
        assert k not in G
        G[k]=(row[0],steps)
    totals=Counter()
    for i,m in enumerate(M):
        ct=Counter();seeds=0
        for l,h in claims(m):
            mode,H=G.pop((i,l,h))
            ic.rem=adjusted if mode=='A' else stripped
            L=old(m,l,h)
            if mode=='C':L=extended(L)
            need=-1
            for a,b,cert in H:
                q=equation(m,l,h,a,b)
                assert q is not None
                u,rs=q
                ban=set()
                for z,ans in cert:
                    assert z in rs and z not in ban
                    Bset=get(m,l,h,a,b,z)
                    assert Bset is not None
                    for P,rule0 in zip(Bset,ans,strict=True):
                        ct[check(L,P,rule0,deep)]+=1
                    ban.add(z)
                need&=mask(u,ban)
            assert need==0,(i,l,h,need)
            seeds+=len(H)
        print(i,'labels',len(claims(m)),'seeds',seeds,'six-anchor tests',sorted(ct.items()),flush=True)
        totals+=ct
    assert not G
    print('total labels',sum(len(claims(m))for m in M),sorted(totals.items()),'checked' if deep else 'stored')
if __name__=='__main__':
    if '--build'in sys.argv:compile_table()
    replay('--verify'in sys.argv)

