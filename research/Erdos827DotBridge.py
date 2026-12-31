"""Read-only arithmetic checks. Optional argument is the Dot core zip.
No code in the supplied archive is loaded or executed.
"""
from itertools import combinations, product
from math import comb
import sys


def swaps(word, n):
    # Endpoints are distinct. A label is the endpoint number modulo n.
    possible = {}
    length = len(word)
    for i in range(length):
        a = word[i] % n
        b = word[(i + 1) % length] % n
        if a == b:
            continue
        # Read the four endpoints in cyclic order. Alternation means crossing.
        ends = [v % n for v in word if v % n in (a, b)]
        if all(u != v for u, v in zip(ends, ends[1:] + ends[:1])):
            possible[i] = {a, b}
    for pos in combinations(possible, n // 2):
        if len(set.union(*(possible[i] for i in pos))) != n:
            continue
        out = list(word)
        for i in pos:
            j = (i + 1) % length
            out[i], out[j] = out[j], out[i]
        yield tuple(out)


def main():
    if not __debug__:
        raise SystemExit("Run without -O")
    for n in (6, 10):
        first = set(swaps(tuple(range(2 * n)), n))
        second = {w for t in first for w in swaps(t, n)}
        assert len(first) == 2 ** (1 + n // 2) and not second
        print("full levels", n, len(first), len(second))
    for b in range(3):
        for s in range(1, 12):
            for d in range(b + 1):
                if 2*s <= 11+d:
                    assert comb(s, 2)-d <= 2*s+2*d
                    if comb(s, 2)-d == 2*s+2*d:
                        assert (s, d) in ((5, 0), (6, 1))
    assert (55-12) % 5
    bounds = {}
    for h,b,o in product(range(6),range(3),range(3)):
        if h+b+o > 2 and b+o:
            continue
        need = 330 - 110 - (5 if b else 3)*h - 10*b - 8*o + int(b == 2)
        bounds[h,b,o] = (need+7)//8
    assert min(bounds.values()) >= 26 and bounds[0,0,0] == 28
    print("old-new edge bounds (h,b,o)", bounds)
    print("pair hits", [(m, (comb(m,3)-m*(m-1)+3*((m-1)//2)-1)//(3*((m-1)//2)))
                         for m in (9,10,11)])
    shapes = [(a,f) for a,f in product(range(4),range(5))
              if 4*a+3*f <= 12 and 2*a+comb(f,2) >= 6]
    assert shapes == [(0,4),(3,0)]
    assert all(8-k > comb(4-k,2) for k in range(4))
    print("six-point internal possibilities without orthocenters", shapes)
    if len(sys.argv) > 1:
        from hashlib import sha256
        from zipfile import ZipFile
        with ZipFile(sys.argv[1]) as archive:
            paths = archive.namelist()
            assert len(set(paths)) == len(paths)
            name, = [x for x in paths if x.endswith("/SHA256SUMS.txt")]
            base = name[:-len("SHA256SUMS.txt")]
            files = {x for x in paths if not x.endswith("/") and x != name}
            for line in archive.read(name).decode().splitlines():
                val, path = line.split("  ", 1)
                assert path.startswith("./")
                entry = base + path[2:]
                assert sha256(archive.read(entry)).hexdigest() == val
                files.remove(entry)
            assert not files, files
            print("matched all listed SHA-256 values", len(archive.read(name).splitlines()))


if __name__ == "__main__":
    main()
