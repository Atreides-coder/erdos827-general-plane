"""Integer upper bounds for incidences of a single selected equal-radius class.

Run python3 Erdos827HeightForest.py. This optimizes sorted degree lists, never
enumerating geometric configurations or selecting witness templates.
"""


def incidence_upper_bound(n, cutoff=0):
    best = -1
    arg = None

    def extend(k, total, value, last):
        nonlocal best, arg
        if total == 3 * n:
            if cutoff and sum(x >= cutoff for x in k) < 10:
                return
            if value > best:
                best, arg = value, k
            return
        t = len(k)
        if t == 13 or total + (13 - t) * last < 3 * n:
            return
        # Convexity: ignoring every constraint except the current upper cap,
        # fill as many entries as possible to that cap, then one remainder.
        q, r = divmod(3 * n - total, last)
        if value + q * last * (last - 1) // 2 + r * (r - 1) // 2 <= best:
            return
        cap = min(last, 3 * n - total, n + t*(t+1) - total,
                  2*n + t*(t+1)//3 - total)
        for x in range(cap, 0, -1):
            prefix = k + (x,)
            if sum(max(v - t, 0) for v in prefix) > 3*n-total-x:
                continue
            extend(prefix, total + x, value + x*(x-1)//2, x)

    extend((), 0, 0, min(n, 12))
    return best, arg


def main():
    print('faces  incidence_bound  windows_bound  3*windows  50*(faces-1)')
    for n in range(2, 22):
        incidence, _ = incidence_upper_bound(n)
        windows = incidence + 6*n + 6*(n//8)
        print(n, incidence, windows, 3*windows, 50*(n-1))
        assert 3*windows <= 50*(n-1)
    for cutoff, extra in ((0, 134), (2, 138), (4, 144)):
        incidence, arg = incidence_upper_bound(22, cutoff)
        print('n=22, cutoff', cutoff, 'I <=', incidence, 'example list', arg,
              'windows <=', incidence + extra)
        assert incidence + extra <= 350
    print('Every integer bound passed.')


if __name__ == '__main__':
    main()
