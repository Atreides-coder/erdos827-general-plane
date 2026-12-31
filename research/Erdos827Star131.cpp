// Enumerate prefix covers after removing a leaf of a seven-point star.
// Old ordinary purchases: 84 core + one extra, or 85 old with one hole.
// The 43 columns through the leaf can omit at most 3 or 2 rows, respectively.
#define E827_LIBRARY
#include "Erdos827CoverHierarchy.cpp"
void search_leaf(int money, int single) {
  ++nodes;
  if (count(d, d + n, 44) > 1)
    return;
  int W[221] = {};
  int k = 0;
  for (int i = 0; i < m; i++)
    if (!covered[i]) {
      k++;
      for (int j : a[i])
        W[j]++;
    }
  if (k == 0) {
    ++found;
    for (int v : B)
      cout << v << " ";
    cout << "\n";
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
      lower += 2520 / maxw;
    }
  if (lower > 2520 * money)
    return;
  if (dual(money, W, single))
    return;
  bool changed[4] = {};
  for (int h = 0; h < 4; h++) {
    int j = a[row][h];
    if (used[j])
      continue;
    int block = U[j] + (1 << n);
    bool ok = true;
    for (int x = 0; x < n; x++)
      if ((block >> x & 1) && d[x] >= 44)
        ok = false;
    if (!ok)
      continue;
    changed[h] = true;
    used[j] = true;
    int touched[9], ct = 0;
    for (int l = 0; l < sz[j]; l++)
      if (!covered[b[j][l]])
        covered[touched[ct++] = b[j][l]] = true;
    add(block, 1);
    if (money > single) search_leaf(money - 1, single);
    add(block, -1);
    for (int l = 0; l < ct; l++)
      covered[touched[l]] = false;
  }
  if (single) {
    covered[row] = true;
    search_leaf(money - 1, single - 1);
    covered[row] = false;
  }
  for (int h = 0; h < 4; h++)
    if (changed[h])
      used[a[row][h]] = false;
}
int main() {
  n = 11;
  string s;
  int r = 0;
  while (getline(cin, s)) {
    istringstream ss(s);
    int x;
    B.clear();
    fill_n(d, 13, 0);
    fill_n(inB, 8192, false);
    fill_n(sz, 220, 0);
    while (ss >> x) {
      assert(x > 0 && x < (1 << n) && __builtin_popcount(x) == 4 && !inB[x]);
      add(x, 1);
    }
    N = B.size();
    assert(N == 84 || N == 85);
    reserve_rows = 87 - N;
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
      for (int j = 0; j < 9; j++)
        if (j >= sz[&x - b])
          x[j] = 499;

    fill_n(parent[44 + reserve_rows], 500, .19f);
    search_leaf(43 + reserve_rows, reserve_rows);
    ++r;
  }
  cerr << r << " cores, " << nodes << " nodes, " << found << " leaves\n";
}
