"""All one-mark pentads, testing the presence of extra old radii."""
from Erdos827SingleLimits import *
from Erdos827SingleOrthCheck import checko,omodels
def singleall(flip=0):
    assert len(solo_items())==10
    assert len(systems())==12 and sum(map(len,systems()))==32
    print('simple',len(solo_items()),'pair count',sum(map(len,systems())),'systems',len(systems()))
    for j in range(12):singleprobe(j,flip)
    print('parallelogram')
    PC=oneparcases()
    assert len(PC)==5
    for i,j,pm in ((2,0,(1,0,4,3,2)),(4,1,(0,4,2,3,1))):
        rel=eqtable(EE+(PC[i][1],),5)
        b=eqtable(EE+(PC[j][1],),5)
        assert all((rel[g]==rel[h])==(b[tri(*(pm[k]for k in g))]==b[tri(*(pm[k]for k in h))])for g,h in C(TT,2))
    for m in (0,1,3):assert trace1(m,trace=False,flip=flip)<=7
    print('orthocentric')
    assert len(omodels())==1
    assert checko(flip=flip)<=7
    print('one-mark tests passed')
if __name__=='__main__':singleall(int('--second'in sys.argv))
