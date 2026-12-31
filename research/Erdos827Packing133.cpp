// One new vertex. B contains an eleven-point prefix and then the triples
// with the new vertex adjoined. "single" reserves single-row capacity.
#define E827_LIBRARY
#include "Erdos827CoverHierarchy.cpp"

long long leaves = 0;
void visit(int money, int single, int last) {
  ++nodes;
  int W[221] = {}, k = 0;
  for (int i = 0; i < m; ++i)
    if (!covered[i]) {
      ++k;
      for (int j : a[i])
        ++W[j];
    }
  if (k <= single) {
    ++leaves;
    cout << single << " " << money << " " << N;
    for (int x : B)
      cout << " " << x;
    cout << "\n";
    return;
  }
  if (money <= single)
    return;
  int row = -1, score = 1000000, lower = 0;
  for (int i = 0; i < m; i++)
    if (!covered[i]) {
      int s = 0, mx = 4;
      for (int j : a[i])
        if (!used[j]) {
          mx = max(mx, W[j]);
          s += W[j] * W[j];
        }
      lower += 2520 / mx;
      if (s < score)
        score = s, row = i;
    }
  if (lower > 2520 * (money - single) + 630 * single || dual(money, W, single))
    return;
  bool changed[4] = {};
  for (int h = 0; h < 4; ++h) {
    int j = a[row][h];
    if (used[j])
      continue;
    changed[h] = used[j] = true;
    bool ok = true;
    for (int x = U[j]; x; x &= x - 1)
      if (d[__builtin_ctz(x)] >= last)
        ok = false;
    if (!ok)
      continue;
    int t[9], ct = 0;
    for (int i = 0; i < sz[j]; ++i)
      if (!covered[b[j][i]])
        covered[t[ct++] = b[j][i]] = true;
    add(U[j] + (1 << n), 1);
    visit(money - 1, single, last);
    add(U[j] + (1 << n), -1);
    while (ct)
      covered[t[--ct]] = false;
  }
  if (single) {
    covered[row] = true;
    visit(money - 1, single - 1, last);
    covered[row] = false;
  }
  for (int h = 0; h < 4; ++h)
    if (changed[h])
      used[a[row][h]] = false;
}

int main(int argc, char **argv) {
  bool check = argc == 2 && string(argv[1]) == "check-star";
  assert(check || argc == 1);
  n = check ? 10 : 11;
  reserve_rows = 1;
  string s;
  int it = 0;
  while (getline(cin, s)) {
    istringstream ss(s);
    int x, v;
    ss >> v;
    assert(ss && 0 <= v && v <= 3);
    B.clear();
    fill_n(d, 13, 0);
    fill_n(inB, 8192, false);
    fill_n(sz, 220, 0);
    while (ss >> x) {
      assert(0 < x && x < (1 << n) && __builtin_popcount(x) == 4);
      add(x, 1);
    }
    N = B.size();
    if (check)
      assert((v == 1 && N == 53) || (v == 0 && N == 52));
    else
      assert(N == 86 || N == 87);
    int l = 0;
    for (int j = 0; j < (1 << n); ++j)
      if (__builtin_popcount(j) == 3)
        U[l++] = j;
    if (check)
      reverse(U, U + l);
    m = 0;
    for (int j = 0; j < (1 << n); ++j)
      if (__builtin_popcount(j) == 4 && !inB[j]) {
        F[m] = j;
        int c = 0;
        for (int h = 0; h < l; ++h)
          if ((j & U[h]) == U[h])
            a[m][c++] = h, b[h][sz[h]++] = m;
        assert(c == 4);
        ++m;
      }
    for (int j = 0; j < l; ++j)
      fill(b[j] + sz[j], b[j] + 9, 499);
    if (check) {
      // Relax the last step: ignore degree caps, minimality, and
      // independence of the new hole. At most v single-row payments.
      fill_n(parent[33], 500, .20f);
      visit(32, v, 100);
    } else {
      fill_n(parent[133 - N + 1], 500, .19f);
      visit(133 - N, 5 - v, 133 - N);
    }
    if (++it % 10 == 0)
      cerr << it << " prefixes, " << nodes << " nodes, " << leaves
           << " leaves\n";
  }
  assert(it == (check ? 172 : 76));
  cerr << it << " prefixes, " << nodes << " nodes, " << leaves << " leaves\n";
}
