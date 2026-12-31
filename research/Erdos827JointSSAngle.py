"""Exclude a right angle at a common singleton, using the five homogeneous tests."""
from Erdos827JointSSCore import check
from Erdos827SingularCenters import P, make, rad
from flint import fmpz_mpoly_ctx
assert __debug__
def run():
    k,j,p,q=fmpz_mpoly_ctx.get(('k','j','p','q')).gens()
    for eps,point in [(1,(4,785721,3,5)),(-1,(4,214282,2,5))]:
        F=q+(eps*j-k)*(q*q+1-2*k*q)
        assert F.factor()[1] in ([(F,1)],[(-F,1)])
        assert not F(*point)%P
        K,J,_,Q=point
        (z,w),(Z,W)=make(Q,K,eps*J)
        assert (z*W+w*Z)%P==0
        assert rad((0,0),(z,w),(Z,W))==K*K%P
        print('F=0',eps,point)
        check('right-at-x',eps,*point)
if __name__=='__main__': run()
