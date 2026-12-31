"""Integer covering certificate. Use Python >=3.10, without -O."""
from itertools import combinations
from functools import cache

def subsets(s,k):
    return [frozenset(p) for p in combinations(sorted(s),k)]

S=frozenset('xcdefLMN')
old=frozenset('xcdef')
# For each case, denominator plus hexadecimal digits for the uncovered
# windows in combinations(sorted(S),5) order. No LP library is needed.
WEIGHTS={
  ('split', 0, 0, 0): (4, '33233222233233223333422033033422222'),
  ('split', 1, 0, 0): (2, '21111022112022112222211022200022200'),
  ('split', 1, 1, 0): (5, '53010455542135215445314153442253253'),
  ('same', 0, 0, 0): (12, '978B9448CCCC8616A326C264970B9CC2079'),
  ('same', 1, 0, 0): (12, 'C66444AA88CC44A446AAC44599B55C79920'),
  ('mixed', 0, 0, 0): (6, '64264266666613555562246466631'),
  ('mixed', 0, 0, 1): (2, '1212222210222221121212201'),
  ('mixed', 1, 0, 0): (2, '21111022112211222221122222200'),
  ('mixed', 1, 0, 1): (2, '21111112211222221122222200'),
  ('mixed', 0, 1, 0): (1, '10110111111100111101101011100'),
  ('mixed', 0, 1, 1): (2, '2222222212111111112121021'),
}
def check(key):
    shape,w0,w1,o=key
    h2={'split':'LN','same':'LM','mixed':'LMN'}[shape]
    marks=set()
    prohibited=set(subsets(old,4))
    for c,d,letters,x_end in [('c','d','LM',w0),('e','f',h2,w1)]:
        T=frozenset('x'+c+d)
        ends=frozenset(c+('x' if x_end else d))
        single=(T-ends)|frozenset(letters)
        forced={ends|p for p in subsets(single,2)}
        if len(single)==4 and o:
            forced.add(single)
        marks.update(forced)
        prohibited.update(set(subsets(ends|single,4))-forced)
        prohibited.update(T|{l} for l in S-T-set(letters))
    assert len(marks)==(9+o if shape=='mixed' else 6)
    assert not marks & prohibited
    left=[W for W in subsets(S,5) if W!=old and not any(D<W for D in marks)]
    candidates=[D for D in subsets(S,4) if D not in marks|prohibited]
    den,seq=WEIGHTS[key]
    w=[int(i,16) for i in seq]
    assert len(w)==len(left) and max(w)<=den
    def score(mask):
        return sum(a for i,a in enumerate(w) if (mask>>i)&1)
    rows=[sum(1<<i for i,W in enumerate(left) if D<W) for D in candidates]
    assert max(map(score,rows))<=2*den
    options=[[r for r in rows if (r>>i)&1] for i in range(len(left))]
    order=sorted(range(len(left)),key=lambda i:(len(options[i]),-w[i]))
    @cache
    def can(mask,budget):
        if mask.bit_count()<=budget:
            return True
        if mask.bit_count()>2*budget or score(mask)>budget*den:
            return False
        i=next(i for i in order if (mask>>i)&1)
        return (any(can(mask&~r,budget-2) for r in options[i])
                or can(mask^(1<<i),budget-1))
    raw=(sum(w)+den-1)//den+2*len(marks)
    goal=max(raw,39 if shape=='mixed' else 34)
    test=goal-1-2*len(marks)
    assert not can((1<<len(left))-1,test)
    print(shape,w0,w1,o,'mandatory',len(marks),'left',len(left),
          'weight',str(sum(w))+'/'+str(den),'lower',goal,
          'states',can.cache_info().currsize)
    can.cache_clear()

if __name__=='__main__':
    assert __debug__
    cases={(shape,a,b,0) for shape in ('split','same')
           for a in (0,1) for b in (0,1) if a>=b and (shape=='split' or not a*b)}
    cases|={('mixed',a,b,o) for a,b in ((0,0),(0,1),(1,0)) for o in (0,1)}
    assert set(WEIGHTS)==cases
    for key in sorted(cases):
        check(key)
