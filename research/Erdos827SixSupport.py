"""All six triples on six points whose six degrees are three, no saturated triple chord, no orthocentric four."""
from itertools import combinations as C,permutations
U=range(6)
T=tuple(C(U,3))
def labels(s):return tuple(sorted(tuple(map(int,t)) for t in s.split()))
def orbit(L):
    return {tuple(sorted(tuple(sorted(f[i]for i in t))for t in L))for f in permutations(U)}
def main():
    assert __debug__
    reps=[labels(s)for s in ('012 013 045 145 234 235','012 013 024 145 235 345','012 123 234 345 045 015')]
    sets=[orbit(L)for L in reps]
    assert [len(S)for S in sets]==[30,180,60]
    valid=set()
    for L in C(T,6):
        if not all(sum(i in t for t in L)==3 for i in U):continue
        if any(sum(a in t and b in t for t in L)>2 for a,b in C(U,2)):continue
        if any(sum(a not in t and b not in t for t in L)>2 for a,b in C(U,2)):continue
        valid.add(L)
    assert len(valid)==270 and valid==set().union(*sets)
    print('all balanced triples',len(valid),'orbit sizes',[len(S)for S in sets])
if __name__=='__main__':main()
