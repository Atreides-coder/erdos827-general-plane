"""Eliminate the pole of a moving point on 234. Old centres of 012,013 are B=1+a,C=c+d.
O234=0, O235=1+c.  P0=B+x P1=C-x. |x|=1."""
from flint import fmpz_mpoly_ctx
K=fmpz_mpoly_ctx.get(('a','c','d','x'))
a,c,d,x=K.gens()
B=1+a;C=c+d
n=1+c
L=a*c*d
b=L+c*d;h=a*d+a*c;m=L+a*d # conjugates scaled by L
P=B+x;Q=C-x
pb=b*x+L;qb=h*x-L
# x^2 - (C-B)x + (C-B)L/(h-b)=0
eq=(h-b)*(x*x-(C-B)*x)+(C-B)*L
# q-1/q' = n+1/(p'-n') -1/p'
F=((Q-n)*qb-L*x)*pb*(pb-m*x) - m*L*x*x*qb
def rec(g):
    deg=g.degrees()
    return K.from_dict({tuple(d-j for d,j in zip(deg,e)):v for e,v in g.terms()})
def check():
    H=eq.resultant(F,3)
    R=H.gcd(rec(H))
    print('direct',H.degrees(),len(H),'joint',R.degrees(),len(R))
    assert R==(1+a)*(c+d)
    print("reciprocal gcd",R)
if __name__=='__main__':check()
