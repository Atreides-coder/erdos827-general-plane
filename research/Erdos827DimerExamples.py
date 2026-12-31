"""Exact six-point checks and the combined bound for any number of old chords."""
from fractions import Fraction as F
from itertools import combinations
from Erdos827JointAnchors import check_general_position, radius2, good_count

def verify(pts, R2, lower, extra):
    check_general_position(pts)
    t = {''.join(map(str, sub)): radius2(*(pts[i] for i in sub))
         for sub in combinations(range(6), 3)}
    assert {k for k, v in t.items() if v == R2} == {'023','123','045','145'} | extra
    assert {k:v for k,v in t.items() if v < R2} == lower
    assert good_count(pts) == 0
    if not extra:
        assert len(set(t.values())) == 17
    print('6 points, general position, no good five, squared radius', R2)
    print('strictly lower', ' '.join(f'{k}={v}' for k,v in lower.items()))

def main():
    verify([(0,0),(9,0),(2,-1),(3,-6),(6,6),(7,1)], F(325,18),
           {'235':F(24505,1458),'245':F(24505,1458)}, {'024','035','124','135'})
    verify([(0,0),(13,0),(3,-2),(4,-7),(5,-1),(7,9)], F(65,2),
           {'024':F(845,98),'034':F(31265,1922),'234':F(2405,242)}, set())

if __name__ == '__main__':
    main()
