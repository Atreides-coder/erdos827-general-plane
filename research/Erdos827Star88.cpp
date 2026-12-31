// All purchases are now ordinary blocks or exact holes. Three holes must
// form a star. The final low-degree step uses a prescribed outside pivot.
// See Erdos827Star88.py for the coverage of the modes.
#define E827_LIBRARY
#include "Erdos827CoverHierarchy.cpp"
int pc(int x) { return __builtin_popcount(x); }
int extraOld, goal, minLast, total, oldblocks, oldholes;
bool outside = false;
long long roots;
vector<int> holes;
bool possibleStar(vector<int> &H, int rem) {
  if (rem >= 2)
    return true;
  for (int u : H)
    for (int v : H)
      if (u < v && pc(u & v) == 3) {
        if (rem == 1)
          return true;
        for (int w : H)
          if (w > v && pc(u & w) == 3 && pc(v & w) == 3 && pc(u & v & w) == 1)
            return true;
      }
  return false;
}
bool canComplete(int left) {
  if (left == 0)
    return possibleStar(holes, 0);
  // With two old holes and a pivot inside the star at least two
  // star holes contain the pivot, so one must already have appeared.
  if (n == 10 && !outside && oldholes == 2 && holes.size() == 3) {
    int w = holes[2];
    return pc(w & holes[0]) == 3 || pc(w & holes[1]) == 3;
  }
  return possibleStar(holes, left);
}
void emitStar() {
  if (!possibleStar(holes, 0))
    return;
  assert(holes.size() == goal && B.size() == total - goal);
  int p[2048] = {};
  for (int w = 0; w < (2 << n); w++)
    if (pc(w) == 5) {
      int c = 0, v = 0;
      for (int a = w; a; a &= a - 1)
        if (inB[w ^ (a & -a)]) {
          c++;
          v = w ^ (a & -a);
        }
      assert((c == 0) == (find(holes.begin(), holes.end(), w) != holes.end()));
      if (c == 1)
        p[v]++;
    }
  for (int x : B)
    if (!p[x])
      return;
  for (int h : holes)
    B.push_back(h);
  save_cover();
  B.resize(B.size() - holes.size());
}
void go(int budget, int last, int h) {
  nodes++;
  int W[221] = {}, k = 0;
  for (int i = 0; i < m; i++)
    if (!covered[i]) {
      k++;
      for (int j : a[i])
        W[j]++;
    }
  if (budget == 0) {
    if (!k)
      emitStar();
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
    add(x + (1 << n), 1);
    go(budget - 1, last, h);
    add(x + (1 << n), -1);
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
      int w = f + (1 << n);
      bool ok = true;
      for (int z : holes)
        if (pc(w & z) >= 4)
          ok = false;

      if (ok) {
        holes.push_back(w);
        if (canComplete(h - 1))
          go(budget - 1, last, h - 1);
        holes.pop_back();
      }
    }
    if ((!outside || (n == 9 && !extraOld && oldblocks + oldholes == 33)) &&
        budget > h && last > minLast) {
      bool ok = true;
      for (int v = 0; v < n; v++)
        if (!outside && d[v] >= last)
          ok = false;
      for (int z : holes)
        if ((f & z) == f)
          ok = false;
      if (ok) {
        inB[f] = true;
        B.push_back(f);
        // For a prescribed degree-22 pivot the cap on other points
        // stays 23 even after adding the one possible extra old block.
        extraOld++;
        go(budget - 1, outside ? last : last - 1, h);
        extraOld--;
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

  reserve_rows = 1;
  int l = 0;
  for (int u = 0; u < (1 << n); u++)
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
      assert(x > 0 && x < (1 << n) && (pc(x) == 4 || pc(x) == 5));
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
    if (oldholes > goal ||
        (oldholes >= goal - 1 && !possibleStar(holes, goal - oldholes)))
      continue;
    m = 0;
    for (int j = 0; j < (1 << n); j++)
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
    int budget = total - oldholes - oldblocks;
    assert(budget >= minLast);
    if (outside)
      assert(oldholes >= 3 &&
             (n == 9 ? budget == 22 || budget == 23 : budget == 32));
    if (n == 10 && !outside)
      assert(oldholes <= 2);
    fill_n(parent[budget + 1], 500, .19f);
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
        holes.push_back(f + (1 << n));
        for (int v = f; v; v &= v - 1)
          d[__builtin_ctz(v)]++;
      }
      getline(cin, s);
    }
    go(budget - preset, outside ? (n == 9 ? 23 : 33) : budget,
       goal - oldholes - preset);
    fill_n(used, 220, false);
    fill_n(covered, 500, false);

    if (++roots % 500 == 0)
      cerr << roots << " " << nodes << " " << tables.size() << endl;
  }
  cerr << roots << " " << nodes << " " << tables.size() << endl;
  for (auto &row : tables) {
    for (int t : row)
      cout << t << " ";
    cout << "\n";
  }
}
// Fill the fourth hole by any one facet. A 56-item table containing
// the star cannot become redundant (the ten-point lower bound is 56).
// To invert this, delete a block with exactly one private pentad.
void fourth() {
  n = 9;
  string s;
  while (getline(cin, s)) {
    B.clear();
    holes.clear();
    fill_n(inB, 8192, false);
    istringstream ss(s);
    int x;
    while (ss >> x) {
      assert(0 < x && x < 1024);
      if (pc(x) == 4) {
        B.push_back(x);
        inB[x] = true;
      } else {
        assert(pc(x) == 5);
        holes.push_back(x);
      }
    }
    assert(B.size() == 53 && holes.size() == 3 && possibleStar(holes, 0));
    for (size_t i = 0; i < 53; i++) {
      const int block = B[i];
      int priv = 0, row = 0;
      for (int v = 1; v < 1024; v *= 2)
        if (!(block & v)) {
          int w = block | v;
          bool sole = true;
          for (int t = block; t; t &= t - 1)
            if (inB[w ^ (t & -t)])
              sole = false;
          if (sole) {
            priv++;
            row = w;
          }
        }
      if (priv != 1)
        continue;
      bool ok = true;
      for (int w : holes)
        if (pc(row & w) >= 4)
          ok = false;
      if (ok) {
        B[i] = row;
        B.insert(B.end(), holes.begin(), holes.end());
        save_cover();
        B.resize(53);
        B[i] = block;
      }
    }
  }
  for (auto &line : tables) {
    for (int w : line)
      cout << w << " ";
    cout << "\n";
  }
}
int main(int argc, char **argv) {
  assert(argc == 2);
  string mode = argv[1];
  if (mode == "fourth") {
    fourth();
    return 0;
  }
  if (mode == "nine3" || mode == "symmetric") {
    n = 8;
    total = 34;
    minLast = 16;
    goal = 3;
  } else if (mode == "regular") {
    n = 9;
    total = 56;
    minLast = 22;
    goal = 3;
    outside = true;
  } else if (mode == "ten3" || mode == "ten4") {
    n = 9;
    total = 56;
    minLast = 23;
    goal = mode == "ten3" ? 3 : 4;
  } else {
    assert(mode == "high" || mode == "fifty" || mode == "outside");
    n = 10;
    total = 88;
    goal = 4;
    outside = mode == "outside";
    minLast = outside ? 32 : 34;
  }
  extend11((mode == "fifty" || mode == "symmetric") ? 3 : 0);
}
