#include <algorithm>
#include <cassert>
#include <cstdlib>
#include <iostream>
#ifdef NDEBUG
#error Assertions required
#endif
using namespace std;
int bits(int x) { return __builtin_popcount(x); }
// M[i] gives the supports containing i, C[i] those centered at i.
// Permuting the points lets us sort M. Within equal M, introduce
// previously unused center points in label order.
int M[13], C[13], n, t, f[13];
long long count1, count2, passed;
int best = 2000;
// Assume that NO 88-purchase double deletion retains a star plus a
// fourth independent single. Count only the designated complete stars.
void test() {
  ++count2;
  int score = 0;
  for (int i = 0; i < 13; ++i) {
    const int k = t - 2 * bits(M[i]) - bits(C[i]);
    int high = 0;
    for (int j = 0; j < 13; ++j)
      if (i != j) {
        const int intact = n - bits(M[i] | M[j]);
        const int y = 3 * intact + bits((M[i] ^ M[j]) & ~(C[i] | C[j]));
        if (intact && y >= 4)
          ++high;
      }
    // Cost 133 and k>=5 imply every further deletion costs >=88.
    // Its twelve double deletions sum to at most 1064-k.
    score += 132 + (k > 0) + (k >= 5 && high + k > 8);
  }
  best = min(score, best);
  passed += score <= (n == 3 ? 1728 : 1734);
}
void centers(int k) {
  if (k == n)
    return test();
  for (int j = 0; j < 13; j++)
    if (M[j] >> k & 1) {
      if (j > 0 && M[j - 1] == M[j] && !C[j - 1])
        continue;
      bool ok = true;
      for (int a = 0; a < k; a++)
        if (C[j] >> a & 1) {
          int m = 0;
          for (int i = 0; i < 13; i++)
            m += ((M[i] >> a) & (M[i] >> k) & 1);
          if (m > 5)
            ok = false;
        }
      if (ok) {
        C[j] |= 1 << k;
        centers(k + 1);
        C[j] ^= 1 << k;
      }
    }
}
int deg[4];
void gen(int p, int lo) {
  if (p == 13) {
    for (int i = 0; i < n; i++)
      for (int j = 0; j < i; j++) {
        int m = 0;
        for (int x : M)
          m += ((x >> i) & (x >> j) & 1);
        if (m > 6)
          return;
      }
    count1++;
    centers(0);
    return;
  }
  for (int x = lo; x < 1 << n; x++) {
    bool ok = true;
    for (int j = 0; j < n; j++)
      if (deg[j] + (x >> j & 1) > 7 || deg[j] + (x >> j & 1) < p - 5)
        ok = false;
    if (!ok)
      continue;
    M[p] = x;
    for (int j = 0; j < n; j++)
      deg[j] += x >> j & 1;
    gen(p + 1, x);
    for (int j = 0; j < n; j++)
      deg[j] -= x >> j & 1;
  }
}
int main(int argc, char **argv) {
  assert(argc == 2);
  n = atoi(argv[1]);
  assert(n == 3 || n == 4);
  t = 3 * n;
  gen(0, 0);
  cout << n << " stars, supports " << count1 << ", centers " << count2
       << ", minimum " << best << ", compatible " << passed << endl;
  assert(!passed && best == (n == 3 ? 1731 : 1736));
  assert(count1 == (n == 3 ? 191 : 25990) &&
         count2 == (n == 3 ? 8166 : 14302389));
}
