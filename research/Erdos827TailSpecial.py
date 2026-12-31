"""Test a surviving irreducible divisor in the old face's function field."""
from Erdos827TailBase import *
def ideal(f):
    if not f:return f
    a=cut(f,3)
    f=f//a
    return f//cut(f,4)
def eliminate_linear(f,F,k):
    if not f:return Z0
    return direction(f,k,F)
def specialist(J,E,F,trace=False):
    ks=[k for k in range(3)if F.degrees()[k]==1]
    if not ks:return ['nonlinear']
    k=min(ks,key=lambda i:len(coefficients(F,i)[-1]))
    def at(g):return eliminate_linear(g,F,k)
    pair=[ideal(at(J.supply(e)))for e in E]
    if any(g and g.is_constant()for g in pair):return ['constant']
    if not any(pair):return ['both_zero']
    if all(pair):
        b=min((3,4),key=lambda k0:sum(g.degrees()[k0]for g in pair))
        ev={r:z for r,z in enumerate([31,41,37,43,53])if r!=b}
        H=[f.subs(ev)for f in pair]
        if all(g and g.degrees()[b]==f.degrees()[b]for g,f in zip(H,pair))and H[0].gcd(H[1]).is_constant():return ['sample']
    R=pair[0].gcd(pair[1])
    if trace:print('d',J.i,show(E),[g.degrees()if g else None for g in pair],str(R)[:250],flush=True)
    if R.is_constant():return ['gcd']
    W=[]
    def try0(a,tag):
        nonlocal R
        b=at(a)
        if not b:return False
        z=drop(R,b)
        if z!=R:W.append(tag)
        R=z
        return R.is_constant()
    for T in C(D,2):
        t0=T+YX
        if try0(cc(J.P,t0),'cc'+''.join(map(str,t0))):return ['ban',*W]
    for i in D:
        t0=(i,*YX)
        if try0(area0(J.P,t0),'line'+''.join(map(str,t0))):return ['ban',*W]
    for k0 in (0,1):
        if try0(sub(J.P[4],k0,J.P[5]),'zw'[k0]):return ['ban',*W]
    return ['open',*W,str(R)[:300]]
def test_special(i,ids,F):
    J=TBase(i)
    for j in ids:
        E=tailcases(i)[j]
        print(j,specialist(J,E,F,True),flush=True)
if __name__=='__main__':test_special(0,[147,149],u-v*h)

