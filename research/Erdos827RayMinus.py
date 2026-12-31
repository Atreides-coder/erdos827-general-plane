"""Companion tests for the two symmetry-axis directions and old right angles."""
import Erdos827MovingDirections as md
import Erdos827Rays as yr
import Erdos827RayReplay as rp
from Erdos827Rays import *
def minus(n):
    D=dirs(n)
    for a,b in C(edges,2):
        yield ((a,),(b,)),D[a][0]*D[b][1]+D[b][0]*D[a][1]
    for K in asym(n):
        (a,b)=K
        for e in edges:
            yield (K,(e,e)),D[a][0]*D[b][0]*D[e][1]**2+D[e][0]**2*D[a][1]*D[b][1]
if __name__=='__main__':
    md.tests=minus
    rp.replay(list(map(int,sys.argv[1:])),minus=True)
