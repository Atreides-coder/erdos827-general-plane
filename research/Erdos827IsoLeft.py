from Erdos827IsoAudit import *
def view(i,l,h):
    m=M[i];L=old(m,l,h)
    print('problem',i,l,h,*[q.ty for q in recs(m,l,h)],L)
    best=None
    for a,b,A in first(m):
        U,rr=equation(m,l,h,a,b)
        if not best or len(rr)>len(best[3]):best=(a,b,A,rr,U)
        if len(rr)==U.degree() or a>55:break
    a,b,A,rs,U=best
    print(a,b, 'degree',U.degree(),[q.degree()for q,n in U.factor()[1]if q.degree()>1])
    for z in rs:
        Bs=get(m,l,h,a,b,z)
        for B in Bs or []:
            print(z,'fm',forced(L,B),'bad gp',[''.join(map(str,q))for q in C(I,3)if not validate([A[x]for x in q]+[B[-1]])],'dist0',[i for i,x in enumerate(A)if not sq(x,B[-1])%p], 'para',[(j,k,o)for j,k,o in permutations(I,3)if j<k and tuple((x+y-t)%p for x,y,t in zip(A[j],A[k],A[o]))==B[-1]],'D', [''.join(map(str,q))for q in C(I,3)if gp([A[x]for x in q]+[B[-1]]) and not good([A[x]for x in q]+[B[-1]])])
if __name__=='__main__':
    change()
    for s0 in sys.argv[1:]:view(*map(int,s0.split(',')))

