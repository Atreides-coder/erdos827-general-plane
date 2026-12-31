// Verify 11-point minimal covers, extending the 941 minimal 10-point cores.
// c++ -std=c++17 -O3 Erdos827Eleven86.cpp -o /tmp/e86
// /tmp/e86 < Erdos827TenMinimal.txt
// Run Erdos827Check188.py separately to check the input types and star pairs.
// N counts selected blocks avoiding vertex 10. F = old rows not in the
// initial core, U = possible triples to combine with 10, a and b = incidence.
// last = 86 - N bounds every degree since 10 has maximum degree.
#ifdef NDEBUG
#error Enable assertions
#endif
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdlib>
#include <iostream>
#include <numeric>
#include <sstream>
#include <string>
#include <vector>
using namespace std;
int n, m, N = 0, F[220], U[120], a[220][4], b[120][8], sz[120];
bool used[120], covered[220], inB[2048];
int d[11];
vector<int> B;
long long nodes = 0, found = 0;

// A block with at least three private pentads is a mandatory real mark.
// Check the stronger assertion that each minimal 86-cover with at least
// two singleton-private blocks has 15 mandatory marks on some six points.
long long two = 0, small = 0;
void emit() {
  int priv[2048] = {};
  for (int t = 0; t < 2048; t++)
    if (__builtin_popcount(t) == 5) {
      int h = 0, f = -1;
      for (int a = t; a; a &= a - 1)
        if (inB[t ^ (a & -a)]) {
          h++;
          f = t ^ (a & -a);
        }
      assert(h >= 1);
      if (h == 1)
        priv[f]++;
    }
  int single = 0;
  for (int f : B) {
    if (!priv[f])
      return;
    single += priv[f] == 1;
  }
  if (B.size() != 86) {
    assert(B.size() == 84);
    small++;
    return;
  }
  ++found;
  if (single < 2)
    return;
  ++two;
  for (int s = 0; s < 2048; s++)
    if (__builtin_popcount(s) == 6) {
      int hot = 0;
      for (int f : B)
        hot += ((s & f) == f && priv[f] >= 3);
      if (hot == 15)
        return;
    }
  cerr << "unexcluded:";
  for (int f : B)
    cerr << " " << f;
  cerr << endl;
  abort();
}
void add(int s, int t) {
  inB[s] = t > 0;
  if (t > 0)
    B.push_back(s);
  else
    B.pop_back();
  for (int i = 0; i < n; i++)
    if (s >> i & 1)
      d[i] += t;
}
// Search for row prices only. No floating-point comparison rejects a node.
// 219 is a permanently zero dummy for padding triples of degree below 8.
static float parent[64][220];
bool dual(int money, int *W) {
  int I[220], J[120], k = 0, l = 0;
  float y[220] = {}, z[220] = {}, x[120] = {};
  for (int i = 0; i < m; i++)
    if (!covered[i]) {
      I[k++] = i;
      y[i] = z[i] = parent[money + 1][i];
    }
  for (int j = 0; j < 120; j++)
    if (W[j] && !used[j])
      J[l++] = j;
  for (int it = 0; it < 36; it++) {
    float cost = 0;
    for (int h = 0; h < l; h++) {
      int j = J[h];
      float r = -1;
      for (int q : b[j])
        r += y[q];
      x[j] = min(1.f, max(0.f, .24f + 5 * r));

      cost -= max(0.f, r);
    }
    float rate = (it + 1.f) / (it + 4.f);
    for (int h = 0; h < k; h++) {
      int i = I[h];
      auto &A = a[i];
      cost += y[i];
      float r =
          min(1.f, max(0.f, y[i] + (1 - x[A[0]] - x[A[1]] - x[A[2]] - x[A[3]]) /
                                       140.f));
      parent[money][i] = y[i];
      y[i] = min(1.f, max(0.f, r + rate * (r - z[i])));
      z[i] = r;
    }
    if (cost > money + 0.0002f) {
      // Integer Lagrangian bound. Recompute all column loads from scratch.
      // Even the sum of 120 loads is at most 120*7*10^6.
      int v[220] = {}, u = 0;
      for (int h = 0; h < k; h++) {
        int i = I[h];
        v[i] = int(parent[money][i] * 1000000);
        assert(v[i] >= 0 && v[i] <= 1000000);
        u += v[i];
      }
      for (int h = 0; h < l; h++) {
        int j = J[h], r = -1000000;
        for (int q = 0; q < sz[j]; q++)
          r += v[b[j][q]];
        u -= max(r, 0);
      }
      if (u > money * 1000000)
        return true;
    }
  }
  return false;
}

void dfs(int money, int last) {
  nodes++;
  int W[121] = {};
  int k = 0;
  for (int i = 0; i < m; i++)
    if (!covered[i]) {
      k++;
      for (int j : a[i])
        W[j]++;
    }
  if (k == 0) {
    for (int i = 0; i < n; i++)
      if (d[i] > int(B.size()) - N)
        return;
    emit();
    return;
  }
  if (money <= 0)
    return;
  int row = -1, score = 1000000;
  int lower = 0;
  for (int i = 0; i < m; i++)
    if (!covered[i]) {
      int maxw = 1, s = 0;
      for (int j : a[i])
        if (!used[j]) {
          maxw = max(maxw, W[j]);
          s += W[j] * W[j];
        }
      if (s < score)
        score = s, row = i;
      lower += 840 / maxw;
    }
  if (lower > 840 * money)
    return;
  if (dual(money, W))
    return;
  // Branch on the first present triple over this uncovered four-set.
  // A used triple is already selected or forbidden in this branch.
  bool changed[4] = {};
  for (int h = 0; h < 4; h++) {
    int j = a[row][h];
    if (used[j])
      continue;
    int block = U[j] + (1 << n);
    bool ok = true;
    for (int x = 0; x < n; x++)
      if ((block >> x & 1) && d[x] >= last)
        ok = false;
    if (!ok)
      continue;
    changed[h] = true;
    used[j] = true;
    int touched[8], ct = 0;
    for (int l = 0; l < sz[j]; l++)
      if (!covered[b[j][l]])
        covered[touched[ct++] = b[j][l]] = true;
    add(block, 1);
    dfs(money - 1, last);
    add(block, -1);
    for (int l = 0; l < ct; l++)
      covered[touched[l]] = false;
  }
  // No triple over this row was selected. The old four-set itself
  // must be added, lowering the possible degree of vertex 10 by one.
  if (last >= int(B.size()) - N + 1) {
    bool ok = true;
    for (int x = 0; x < n; x++)
      if ((F[row] >> x & 1) && d[x] >= last - 1)
        ok = false;
    if (ok) {
      covered[row] = true;
      add(F[row], 1);
      ++N;
      dfs(money - 1, last - 1);
      --N;
      add(F[row], -1);
      covered[row] = false;
    }
  }
  for (int h = 0; h < 4; h++)
    if (changed[h])
      used[a[row][h]] = false;
}
int main() {
  n = 10;
  constexpr int cap = 86;
  int histogram[55] = {};
  string s;
  int r = 0;
  while (getline(cin, s)) {
    istringstream ss(s);
    int x;
    B.clear();
    fill_n(d, 11, 0);
    fill_n(inB, 2048, false);
    fill_n(sz, 120, 0);
    while (ss >> x) {
      assert(x >= 0 && x < 1024 && __builtin_popcount(x) == 4);
      // Reverse the ten original point names before search.
      int y = 0;
      for (int j = 0; j < 10; j++)
        y |= ((x >> j) & 1) << (9 - j);
      assert(!inB[y]);
      add(y, 1);
    }
    N = B.size();
    assert(N >= 50 && N <= 54);
    histogram[N]++;
    int l = 0;
    for (int j = 0; j < (1 << n); j++)
      if (__builtin_popcount(j) == 3)
        U[l++] = j;
    m = 0;
    for (int j = 0; j < (1 << n); j++)
      if (__builtin_popcount(j) == 4 && !inB[j]) {
        F[m] = j;
        int c = 0;
        for (int h = 0; h < l; h++)
          if ((j & U[h]) == U[h])
            a[m][c++] = h, b[h][sz[h]++] = m;
        assert(c == 4);
        m++;
      }
    for (auto &x : b)
      for (int j = 0; j < 8; j++)
        if (j >= sz[&x - b])
          x[j] = 219;
    fill_n(parent[cap - N + 1], 220, .19f);
    dfs(cap - N, cap - N);
    if (++r % 100 == 0 || N <= 52)
      cerr << r << " bases, nodes " << nodes << ", minimal 86 extensions "
           << found << endl;
  }
  assert(r == 941 && histogram[50] == 1 && histogram[52] == 4 &&
         histogram[53] == 56 && histogram[54] == 880);
  cout << r << " bases; nodes " << nodes << "; minimal 84 " << small
       << "; minimal 86 " << found << "; two singleton-private " << two
       << "; exceptions 0" << endl;
  assert(small == 46 && found == 19048 && two == 10998);
}
