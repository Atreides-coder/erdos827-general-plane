from Erdos827SingleOrtho import *
def orthban(Y,ij):
    rr=eqtable(Y.attached(ij),6)
    for a in D:
        if sum(rr[tri(4,i,a)]==rr[tri(4,i,5)]for i in D if i!=a)>=2:return True
    return False
class OCover(Cover):
    def mult(self):
        for ij,U in super().mult():
            if not orthban(self.Y,ij):yield ij,U
def checko(m=0,n=0,flip=0,trace=False):
    T0=oo(m,n);T0.__class__=OCover
    c,O=build(T0)
    E=pairfilter(T0.A,O,flip)
    ca=caparray(T0.A,O,E,True)
    h,U=clique(range(len(O)),E,ca)
    if trace:
        for i in U:
            o=O[i]
            print(i,o.d,ca[i],resid(T0.A,tuple(map(int,o.y)))if o.d==1 else'-',o.occurrences[:1])
    print('orth',m,T0.sig,c['labels'],len(O),len(E),h)
    return h
if __name__=='__main__':checko(trace=True)
