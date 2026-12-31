"""Final support argument on two different mirror motions."""
from Erdos827MirMasks import *
def verify():
    assert __debug__
    count=Counter()
    for n in old:
        H,A=tracks(n)
        cap=sum(2-brows(n,d).bit_count()for d in A)
        print('type',n,'total circle seats',cap,'mirror seats',len(mirrorlabels(n)))
        if n!=13:assert cap<=7
    for n in (13,32):
        assert len(mirrorlabels(n))==5
        for x,y in permutations(mirrorlabels(n),2):
            count['ordered pairs']+=1
            a=initial(n,x,y)
            assert a.bit_count()<=3
            # no M, N, D; at most one nonconstant cross, diagonal allowed
            assert next(cover(n,x,y,0,0),None)is None
            ct=Counter()
            for data in cover(n,x,y,2,0,True,cross='none'):
                (u,v),M,N,s=data
                assert len(M)==2
                (i,j),(k,l)=M
                if i not in y[:2] or k not in y[:2]:ct['source']+=1;continue
                if j!=l and not {j,l}<=set(x[:2]):ct['target']+=1;continue
                if j==l and j!=y[2]:ct['mirror']+=1;continue
                raise AssertionError((n,x,y,data))
            print(n,x,y,sorted(ct.items()))
            count.update(ct)
    print(sorted(count.items()))
if __name__=='__main__':verify()
