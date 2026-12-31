"""Dimension bound for a fully marked five-set, with multiplicities <= 3.

Python 3.10+, Singular. See the section on two-dimensional reduction.
No numerical specialisation. Each division by a forbidden factor uses
one ideal quotient, which suffices for an upper bound on dimension.
"""
from itertools import combinations, permutations, product
from pathlib import Path
from tempfile import TemporaryDirectory
import argparse
import subprocess

from Erdos827SixOverlap import (pair, possible, branches, forbidden,
                                shorten, equations)


def orbit(t):
    return min(tuple(pair(p[a], p[b]) for a,b in (t[p.index(i)] for i in range(5)))
               for p in permutations(range(5)))


def cases():
    choices = [list(combinations(sorted(set(range(5)) - {i}), 2)) for i in range(5)]
    labels = set()
    for t in product(*choices):
        if possible({(i,):e for i,e in enumerate(t)}, 5):
            labels.add(orbit(t))
    assert len(labels) == 20
    for t in sorted(labels):
        for N,v in branches({(i,):e for i,e in enumerate(t)}, 5):
            if not forbidden(N,v,5):
                yield t,N,shorten(v)


HEADER = """
ring r=0,(w,x0,x1,x2,x3),dp;
option(redSB);
ideal A,B;
proc checkDimension(ideal a,ideal b,int no){
  ideal f=std(a);
  int i;
  poly p;
  for(i=1;i<=size(b);i++){
    if(dim(f)<=1){break;}
    p=reduce(b[i],f);
    if(p==0){f=ideal(1);break;}
    if(deg(p)>0){f=std(quotient(f,ideal(p)));}
  }
  if(dim(f)<=1){"verified "+string(no);}
  else{"failed "+string(no);}
}
"""


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--alternate",action="store_true",
                        help="Use the opposite base for each four-point determinant")
    args = parser.parse_args()
    calls = []
    for i,(t,N,v) in enumerate(cases()):
        print(i, ' '.join(str(a)+str(b) for a,b in t), 'phase', N, flush=True)
        a,b = equations(N,v,args.alternate,size=5)
        calls.append(f"A={a};B={b};checkDimension(A,B,{i});")
    assert len(calls) == 11
    with TemporaryDirectory() as folder:
        path = Path(folder)/"full.sing"
        path.write_text(HEADER+'\n'.join(calls)+'\nquit;\n')
        result = subprocess.check_output(['Singular','-q',str(path)],
                                         stderr=subprocess.STDOUT,text=True)
        assert result.splitlines() == [f"verified {i}" for i in range(len(calls))],result
    print("All 11 branches have dimension at most one after rotation.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Keep assertions enabled")
    main()
