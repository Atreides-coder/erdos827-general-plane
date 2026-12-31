"""Exact finite check of a 13-label abstract witness cover and its angles.

No coordinates or numerical trigonometric operations are used. The integer
angles below are measured in units pi / DEN, so equality modulo pi is exact.
"""
from collections import Counter
from itertools import combinations

if not __debug__:
    raise SystemExit("Run without -O")

V = tuple(range(13))
EDGES = list(combinations(V, 2))
FACES = list(combinations(V, 3))
COLORS = (
    'cd3202187beaf1202535418867453576882ac23a906e5e5b4ac3f92badb00332872c011075a89a058af747a6f124d4c5ec'
    '11778965a080fc1923fb46c2f501344353b19a0073b283afea0844826cf975c1b1d26776851e191572da9ec5654eb103e'
    '28d99a0e0239a62008f515394ec59eb66f886d5af2b475ae8316702bb95404f2a178e7d6018ae2f4a981a567045'
)
DEN = 1_000_003
ANGLE = (
    398263,525256,917244,823027,104841,219810,780112,855809,869539,132253,
    788884,286585,842859,441851,197522,915708,39434,969248,927464,144072,
    928190,446057,835412,579381,70529,259235,491685,516997,583934,382914,
    761303,275506,691577,471537,704350,620304,324525,627009,355430,699780,
    337029,719061,308455,331812,613017,22901,620287,256525,431246,535837,
    547516,814061,699797,686067,83374,978445,303024,821682,75027,568161,
    170851,424725,730356,99612,372230,285821,217899,632317,728399,470644,
    808015,954118,551030,449751,625718,694466,363001,210992,
)
assert len(COLORS) == len(FACES) == 286
assert len(ANGLE) == len(EDGES) == 78
assert len({t % DEN for t in ANGLE}) == 78
C = dict(zip(FACES, (int(i,16) for i in COLORS)))
D = dict(zip(EDGES, ANGLE))


def face(*t):
    return tuple(sorted(t))


def angle(i,j):
    return D[face(i,j)]


def histogram(k):
    def collisions(points):
        return sum(C[t] == C[u] for t,u in combinations(combinations(points,3),2))
    return Counter(collisions(w) for w in combinations(V,k))


def rank_mod_three(rows):
    piv = {}
    for row in rows:
        t = [x % 3 for x in row]
        for j in range(len(t)):
            c = t[j]
            if not c:
                continue
            if j not in piv:
                piv[j] = [(x*c) % 3 for x in t]
                break
            t = [(x-c*y) % 3 for x,y in zip(t,piv[j])]
    return len(piv)


def check_angles():
    rows = []
    count = 0
    for a,b in EDGES:
        for p,q in combinations([x for x in V if x not in (a,b)],2):
            xp = angle(a,p) - angle(b,p)
            xq = angle(a,q) - angle(b,q)
            assert (xp-xq) % DEN != 0
            mark = C[face(a,b,p)] == C[face(a,b,q)]
            assert ((xp+xq) % DEN == 0) == mark
            count += 1
            if mark:
                row = [0]*len(EDGES)
                for v in (p,q):
                    row[EDGES.index(face(a,v))] += 1
                    row[EDGES.index(face(b,v))] -= 1
                rows.append(row)
    assert count == 4290
    assert rank_mod_three(rows) == len(rows) == 72
    print("different directions, comparisons, marked, rank mod 3:",
          len(set(ANGLE)), count, len(rows), rank_mod_three(rows))


def check_patterns():
    expected = ((0,1,2),(1,2,0),(1,0,2),(0,2,1))
    supports = set()
    selected = []
    for i, observers in enumerate(((5,6,7,8),(9,10,11,12),(5,7,6,8))):
        a,b,c = 0,i+1,i+2
        cols = ((b,c),(c,a),(a,b))
        tri = [[face(o,*edge) for edge in cols] for o in observers]
        assert all(C[tri[r][j]] == 3*i+expected[r][j] for r in range(4) for j in range(3))
        # Each three-edge tree connects the four entries of its color.
        for col, links in enumerate((
            ((0,3),(0,1),(3,2)), ((1,2),(0,2),(3,1)), ((0,2),(1,3),(0,3))
        )):
            cells = [tri[r][row.index(col)] for r,row in enumerate(expected)]
            seen = {0}
            for _ in range(4):
                for r,s in links:
                    if r in seen or s in seen:
                        seen.update((r,s))
            assert len(seen) == 4
            for r,s in links:
                x,y = cells[r],cells[s]
                assert C[x] == C[y]
                W = frozenset(x+y)
                assert 4 <= len(W) <= 5
                selected.append(W)
    assert Counter(map(len,selected)) == {4:12,5:15}
    # Assign one distinct window to each selected comparison. The 4-point
    # comparisons get any unused extra point outside their own support.
    for w in sorted(selected,key=len,reverse=True):
        if len(w) == 4:
            w = next(w | {x} for x in V if x not in w and (w | {x}) not in supports)
        assert w not in supports and len(w) == 5
        supports.add(w)
    assert len(supports) == 27
    print("selected distinct windows, shared-edge and one-vertex comparisons:",
          len(supports),12,15)


if __name__ == '__main__':
    assert len(set(C.values())) == 16
    print("faces, colors:",len(C),len(set(C.values())))
    for k, expected in [(4,{0:643,1:72}),(5,{1:675,2:443,3:118,4:46,5:5})]:
        stats=histogram(k)
        assert stats == expected
        print(k,"point collision histogram:", dict(sorted(stats.items())))
    check_angles()
    check_patterns()
