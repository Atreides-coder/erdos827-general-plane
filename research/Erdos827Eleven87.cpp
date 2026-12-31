// Compile as C++17. See Erdos827Eleven87.py for the inputs and modes.
// Reuse canonical relabelling, incidence arrays and the integer dual check.
#define E827_LIBRARY
#include "Erdos827CoverHierarchy.cpp"
int pc(int t) { return __builtin_popcount(t); }
vector<int> sets[6], opts[1024], H, D, holes;
int wt[1024], lim, K;
set<vector<int>> sols;

long long leaves = 0;
int rootSize;
// The three modes prefixed by "triple-" use the stricter star pattern
// and 84 ordinary blocks. See Erdos827Star131.py.
bool triple = false;
// Nine-point partial tables for the 88-purchase test.
int small = 0;
int target() { return triple ? 3 : 4; }
bool independent(int t) {
  for (int u : holes)
    if (pc(u & t) >= 4)
      return false;
  return true;
}
// A partial ten-point cover must be minimal for its non-hole pentads.
void storeY() {
  for (int x : B) {
    bool p = false;
    for (int y : opts[x])
      if (wt[y] == 1) {
        p = true;
        break;
      }
    if (!p)
      return;
  }
  leaves++;
  int size = B.size() + K;
  if (!triple && size > 54 && (K > 2 || (K == 2 && !(holes[0] & holes[1]))))
    return;
  for (int t : holes)
    B.push_back(t);
  for (auto &r : pairs)
    fill_n(r, 13, 0);
  for (int t : B)
    for (int x = t; x; x &= x - 1)
      for (int y = t; y; y &= y - 1)
        pairs[__builtin_ctz(x)][__builtin_ctz(y)] += pc(t) == 4 ? 1 : 64;
  vector<int> all(n+1);
  iota(all.begin(), all.end(), 0);
  auto r = canon(Parts{all});
  sols.insert(r);
  B.resize(B.size() - K);
}
void change(int x, int val) {
  if (val > 0)
    B.push_back(x);
  else
    B.erase(find(B.begin(), B.end(), x));
  for (int y : opts[x])
    wt[y] += val;
}
// Each missing non-hole pentad needs another block. A different block
// can help each of the deleted facets on at most one pentad.
void repair(int money) {
  for (int v : D) {
    int req = 0;
    for (int w : opts[v])
      if (!wt[w])
        req++;
    if (req - 1 > money)
      return;
  }

  int u = 0, need = 0;
  for (int t : sets[5])
    if (!wt[t] && find(holes.begin(), holes.end(), t) == holes.end()) {
      if (++need > 6 * money)
        return;
      u = t;
    }
  if (!need)
    return storeY();
  for (int b : opts[u]) {
    if (any_of(holes.begin(), holes.end(), [b](int t) { return (b & t) == b; }))
      continue;
    change(b, 1);
    repair(money - 1);
    change(b, -1);
  }
}
// In a minimal completed core the chosen holes must be private,
// each with a distinct facet. Choose these facets in increasing order.
void selectHoles(int idx) {
  if (int(holes.size()) == K) {
    if (!triple || K < 3 || pc(holes[0] & holes[1] & holes[2]) == 1)
      repair(lim - rootSize);
    return;
  }
  for (int j = idx; j < int(H.size()); j++) {
    int b = H[j];
    vector<int> p;
    for (int t : opts[b])
      if (wt[t] == 1 && independent(t)) {
        bool valid = true;
        for (int v : D)
          if ((v & t) == v)
            valid = false;
        if (valid)
          p.push_back(t);
      }
    if (p.empty() || int(p.size()) > lim - rootSize + 1)
      continue;
    // Each already uncovered group that isn't a hole still needs another facet.

    D.push_back(b);
    change(b, -1);
    for (int t : p) {
      holes.push_back(t);
      bool ok = true;
      for (int v : D) {
        int req = 0;
        for (int w : opts[v])
          if (!wt[w])
            req++;
        if (req - 1 > lim - rootSize) {
          ok = false;
          break;
        }
      }
      if (triple)
        for (int u : holes)
          if (u != t && pc(u & t) != 3)
            ok = false;
      if (ok)
        selectHoles(j + 1);
      holes.pop_back();
    }
    change(b, 1);
    D.pop_back();
  }
}
void generate10() {
  n = small ? small-1 : 9;
  for (int u = 0; u < (2<<n); u++)
    if (pc(u) == 5) {
      sets[5].push_back(u);
      for (int w = u; w; w &= w - 1) {
        int b = u ^ (w & -w);
        opts[b].push_back(u);
        opts[u].push_back(b);
      }
    }
  string s;
  int idx = 0;
  while (getline(cin, s)) {
    H.clear();
    B.clear();
    int x;
    istringstream is(s);
    while (is >> x) {
      assert(x > 0 && x < (2<<n) && pc(x) == 4);
      H.push_back(x);
      change(x, 1);
    }
    rootSize = H.size();
    for (K = 0; K <= 4; K++) {
      if (triple && K != 0 && K != 1 && K != 3)
        continue;
      lim = triple ? (K == 3 ? 55 : 54) : (K <= 2 ? 55 : 54);
      if (small) lim = small==9 ? 33 : 18;
      if (rootSize <= lim)
        selectHoles(0);
    }
    for (int b : H)
      change(b, -1);
    if (++idx % 1000 == 0 || rootSize <= 52)
      cerr << idx << " " << leaves << " " << sols.size() << endl;
  }
  if (small) assert(idx == (small==9 ? 11049 : 122));
  else assert(idx == 24165 && sols.size() == (triple ? 1636 : 58846));
  for (auto &r : sols) {
    for (int x : r)
      cout << x << " ";
    cout << "\n";
  }
  cerr << idx << " " << leaves << " " << sols.size() << endl;
}
int oldholes, oldblocks;
long long roots;
// The last row can be paid for by a triple, an extra old block,
// or one of the exact missing pentads. In the latter two cases forbid
// every triple in the row. Exit on ANY completion, without testing geometry.
void emit87() {
  assert(int(B.size()) == 87 - target() && int(holes.size()) == target());
  for (int s = 0; s < 2048; s++)
    if (pc(s) == 5) {
      bool hit = false;
      for (int t = s; t; t &= t - 1)
        if (inB[s ^ (t & -t)])
          hit = true;
      assert(hit == (find(holes.begin(), holes.end(), s) == holes.end()));
    }
  cerr << "Unresolved completion" << endl;
  for (int x : B)
    cerr << x << " ";
  for (int x : holes)
    cerr << x << " ";
  cerr << endl;
  exit(2);
}
void go(int budget, int last, int h) {
  nodes++;
  if (triple && holes.size() == 3) {
    // The ten-point search found no surviving full star at cost <=55.
    int mask = holes[0] | holes[1] | holes[2];
    for (int j = 0; j < 10; j++)
      if (!(mask >> j & 1) && d[j] > 32)
        return;
  }
  int W[221] = {}, k = 0;
  for (int i = 0; i < m; i++)
    if (!covered[i]) {
      k++;
      for (int j : a[i])
        W[j]++;
    }
  if (budget == 0) {
    if (!k)
      emit87();
    return;
  }
  if (k < budget)
    return;
  int score = 100000, row = -1, lower = 0;
  for (int i = 0; i < m; i++)
    if (!covered[i]) {
      int s = 0, mx = 1;
      for (int j : a[i])
        if (!used[j]) {
          mx = max(mx, W[j]);
          s += W[j] * W[j];
        }
      lower += 2520 / mx;
      if (s < score)
        score = s, row = i;
    }
  if (lower > 2520 * budget)
    return;
  if (dual(budget, W, h))
    return;
  bool changed[4] = {};
  for (int t = 0; t < 4; t++) {
    int j = a[row][t];
    if (used[j])
      continue;
    used[j] = changed[t] = true;
    if (budget <= h)
      continue;
    int x = U[j];
    bool ok = true;
    for (int v = x; v; v &= v - 1)
      if (d[__builtin_ctz(v)] >= last)
        ok = false;
    if (!ok)
      continue;
    int touched[7], ct = 0;
    for (int r = 0; r < sz[j]; r++)
      if (!covered[b[j][r]])
        covered[touched[ct++] = b[j][r]] = true;
    add(x + 1024, 1);
    go(budget - 1, last, h);
    add(x + 1024, -1);
    while (ct)
      covered[touched[--ct]] = false;
  }
  int f = F[row];
  bool can = true;
  for (int v = f; v; v &= v - 1)
    if (d[__builtin_ctz(v)] >= last)
      can = false;
  if (can) {
    covered[row] = true;
    for (int v = f; v; v &= v - 1)
      d[__builtin_ctz(v)]++;
    if (h) {
      int w = f + 1024;
      bool ok = true;
      for (int z : holes)
        if (triple ? pc(w & z) != 3 : pc(w & z) >= 4)
          ok = false;
      if (triple && holes.size() == 2 && pc(holes[0] & holes[1] & w) != 1)
        ok = false;
      if (ok) {
        holes.push_back(w);
        go(budget - 1, last, h - 1);
        holes.pop_back();
      }
    }
    if (budget > h &&
        (last > 33 ||
         (!triple && last == 33 &&
          (oldholes <= 1 || (oldholes == 2 && (holes[0] & holes[1])))))) {
      bool ok = true;
      for (int v = 0; v < 10; v++)
        if (d[v] >= last)
          ok = false;
      for (int z : holes)
        if ((f & z) == f)
          ok = false;
      if (ok) {
        inB[f] = true;
        B.push_back(f);
        go(budget - 1, last - 1, h);
        B.pop_back();
        inB[f] = false;
      }
    }
    for (int v = f; v; v &= v - 1)
      d[__builtin_ctz(v)]--;
    covered[row] = false;
  }
  for (int t = 0; t < 4; t++)
    if (changed[t])
      used[a[row][t]] = false;
}
void extend11(int preset) {
  n = 10;
  reserve_rows = 1;
  int l = 0;
  for (int u = 0; u < 1024; u++)
    if (pc(u) == 3)
      U[l++] = u;
  string s;
  while (getline(cin, s)) {
    istringstream ss(s);
    int x;
    holes.clear();
    B.clear();
    fill_n(d, 13, 0);
    fill_n(inB, 8192, false);
    fill_n(sz, 220, 0);
    while (ss >> x) {
      assert(x > 0 && x < 1024 && (pc(x) == 4 || pc(x) == 5));
      if (pc(x) == 4)
        add(x, 1);
      else {
        holes.push_back(x);
        for (int v = x; v; v &= v - 1)
          d[__builtin_ctz(v)]++;
      }
    }
    oldholes = holes.size();
    oldblocks = B.size();
    if (triple)
      assert(oldholes <= 1 && oldblocks + oldholes <= 54);
    m = 0;
    for (int j = 0; j < 1024; j++)
      if (pc(j) == 4 && !inB[j]) {
        F[m] = j;
        int c = 0;
        for (int h = 0; h < l; h++)
          if ((j & U[h]) == U[h])
            a[m][c++] = h, b[h][sz[h]++] = m;
        m++;
      }
    for (int j = 0; j < l; j++)
      fill(b[j] + sz[j], b[j] + 9, 499);
    int budget = 87 - oldholes - oldblocks;
    fill_n(parent[budget + 1], 500, .19f);
    assert(budget >= 32 && budget <= 37 && oldholes <= 4);
    assert((budget == 37) == (preset != 0));
    if (preset) {
      assert(!oldholes);
      for (int u = 0; u < preset; u++) {
        int f;
        cin >> f;
        assert(cin);
        int i = find(F, F + m, f) - F;
        assert(i < m && !covered[i]);
        covered[i] = true;
        for (int j : a[i])
          used[j] = true;
        holes.push_back(f + 1024);
        for (int v = f; v; v &= v - 1)
          d[__builtin_ctz(v)]++;
      }
      getline(cin, s);
    }
    go(budget - preset, budget, target() - oldholes - preset);
    fill_n(used, 220, false);
    fill_n(covered, 500, false);
    if (++roots % 5000 == 0 || preset)
      cerr << "rows " << roots << " nodes " << nodes << endl;
  }
  assert(roots == (preset == 0 ? (triple ? 1635 : 58845) : preset == 1 ? 3 : 10));
  cerr << "checked " << roots << " nodes " << nodes << endl;
}
int main(int argc, char **argv) {
  assert(argc == 2);
  string mode = argv[1];
  if (mode.rfind("triple-", 0) == 0) {
    triple = true;
    mode.erase(0, 7);
    assert(mode == "generate" || mode == "regular" || mode == "star");
  }
  if (mode == "nine" || mode == "eight") {
    small = mode == "nine" ? 9 : 8;
    generate10();
    return 0;
  }
  if (mode == "generate")
    generate10();
  else if (mode == "regular")
    extend11(0);
  else if (mode == "star")
    extend11(3);
  else if (mode == "any")
    extend11(1);
  else
    return 1;
}
