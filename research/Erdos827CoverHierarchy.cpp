// See Erdos827CoverHierarchy.py for running and checking all stages.
// B consists of old and new blocks. N counts blocks without the new vertex.
// Each row F needs a triple U contained in it, or the old block F itself.
// Arrays a and b are the two incidence directions. 499 pads short columns.
// last is the upper bound on the new vertex degree, cap - N.
#ifdef NDEBUG
#error Enable assertions
#endif
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdlib>
#include <iostream>
#include <map>
#include <numeric>
#include <set>
#include <sstream>
#include <string>
#include <vector>
using namespace std;
int cap, n, m, N = 0, F[500], U[220], a[500][4], b[220][9], sz[220];
bool used[220], covered[500], inB[8192];
int d[13];
vector<int> B;
long long nodes = 0, found = 0;

using Cover = vector<int>;
using Parts = vector<Cover>;
set<Cover> tables;
int pairs[13][13];
// Canonicalize by pair counts. Resolve all ties by individualization.
Cover canon(const Parts &p) {
  if (p.size() == size_t(n + 1)) {
    int bits[13];
    for (int j = 0; j <= n; j++)
      bits[p[j][0]] = 1 << j;
    Cover result;
    for (int b : B) {
      int x = 0;
      while (b) {
        x |= bits[__builtin_ctz(b)];
        b &= b - 1;
      }
      result.push_back(x);
    }
    sort(result.begin(), result.end());
    return result;
  }
  Parts refined;
  for (auto &part : p) {
    map<Cover, Cover> groups;
    for (int x : part) {
      Cover sig;
      for (auto &v : p) {
        int pos = sig.size();
        for (int y : v)
          sig.push_back(pairs[x][y]);
        sort(sig.begin() + pos, sig.end());
      }
      groups[sig].push_back(x);
    }
    for (auto &pr : groups)
      refined.push_back(pr.second);
  }
  if (refined.size() > p.size())
    return canon(refined);
  int k = -1;
  for (int j = 0; j < int(p.size()); j++)
    if (p[j].size() > 1 && (k < 0 || p[j].size() < p[k].size()))
      k = j;
  assert(k >= 0);
  Cover best;
  for (int i : p[k]) {
    Parts z = p;
    z[k].erase(find(z[k].begin(), z[k].end(), i));
    z.insert(z.begin() + k, Cover{i});
    auto val = canon(z);
    if (best.empty() || val < best)
      best = val;
  }
  return best;
}
void save_cover() {
  for (auto &r : pairs)
    fill_n(r, 13, 0);
  for (int b : B)
    for (int x = b; x; x &= x - 1)
      for (int y = b; y; y &= y - 1)
        pairs[__builtin_ctz(x)][__builtin_ctz(y)]++;
  Cover all(n + 1);
  iota(all.begin(), all.end(), 0);
  tables.insert(canon(Parts{all}));
}
void emit() {
  int priv[8192] = {};
  for (int S = 0; S < (2 << n); S++)
    if (__builtin_popcount(S) == 5) {
      int first = -1;
      for (int A = S; A; A &= A - 1)
        if (inB[S - (A & -A)]) {
          if (first != -1) {
            first = -2;
            break;
          }
          first = S - (A & -A);
        }
      assert(first != -1);
      if (first >= 0)
        priv[first]++;
    }
  for (int x : B)
    if (!priv[x])
      return;
  save_cover();
  found++;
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
// Floating point proposes prices only. Recheck their sum and every
// excess at scale 10^6 in integers. All sums fit in signed 32 bits.
static float parent[70][500];
int reserve_rows = 0;
bool dual(int money, int *W, int single) {
  float top = reserve_rows ? .25f : 1.f;
  int I[500], J[220], k = 0, l = 0;
  float y[500] = {}, z[500] = {}, x[220] = {};
  for (int i = 0; i < m; i++)
    if (!covered[i]) {
      I[k++] = i;
      y[i] = z[i] = parent[money + 1][i];
    }
  for (int j = 0; j < 220; j++)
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
          min(top, max(0.f, y[i] + (1 - x[A[0]] - x[A[1]] - x[A[2]] - x[A[3]]) /
                                       (20.f * (n - 3))));
      parent[money][i] = y[i];
      y[i] = min(top, max(0.f, r + rate * (r - z[i])));
      z[i] = r;
    }
    if (cost > money - .75f * single + 0.0002f) {
      int v[500] = {}, u = 0;
      for (int h = 0; h < k; h++) {
        int i = I[h];
        v[i] = int(parent[money][i] * 1000000);
        assert(v[i] >= 0 && v[i] <= (reserve_rows ? 250000 : 1000000));
        u += v[i];
      }
      for (int h = 0; h < l; h++) {
        int j = J[h], r = -1000000;
        for (int q = 0; q < sz[j]; q++)
          r += v[b[j][q]];
        u -= max(r, 0);
      }
      if (u > money * 1000000 - single * 750000)
        return true;
    }
  }
  return false;
}

#include "Erdos827FourSingles.h"
int core_check=0;
void dfs(int money, int last, int single=reserve_rows) {
  nodes++;
  if (n == 12 && N > 130)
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
    if (core_check) return check_four_singles(last);
    if (n == 12) {
      cerr << "Reached a full cover; further checks required." << endl;
      for (int v : B)
        cerr << v << " ";
      cerr << endl;
      exit(2);
    }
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
      if ((block >> x & 1) && d[x] >= last)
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
    if (money > single) dfs(money - 1, last, single);
    add(block, -1);
    for (int l = 0; l < ct; l++)
      covered[touched[l]] = false;
  }
  if (reserve_rows) {
    // Reserved purchases are each assigned at most one row. They do not
    // count as triples, even if their blocks also meet other rows.
    if (single) {
      covered[row] = true;
      dfs(money - 1, last, single - 1);
      covered[row] = false;
    }
  } else if (last >= int(B.size()) - N + 1) {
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
#ifndef E827_LIBRARY
int main(int argc, char **argv) {
  assert(argc >= 3 && argc <= 5);
  n = atoi(argv[1]) - 1;
  int limit = atoi(argv[2]);
  if (argc==5) {
    core_check=atoi(argv[4]);
    reserve_rows=atoi(argv[3]);
    assert(n==11 && (limit==131 || limit==132));
    if(limit==132) assert((core_check==84 && reserve_rows==8) || (core_check==86 && reserve_rows==7));
    else assert((core_check==84 && reserve_rows==4) ||
           (core_check==86 && (reserve_rows==3 || reserve_rows==4)));
  } else if (n>=5 && n<=9) {
    const int levels[5]={3,9,18,33,55};
    assert(argc==3 && limit==levels[n-5]);
  } else assert((n == 10 && (limit == 86 || limit == 87)) || (n == 11 && limit == 130) ||
         (n == 12 && (limit >= 189 && limit <= 192)));
  if (argc == 4) {
    reserve_rows = atoi(argv[3]);
    assert(n==12 && ((limit==190 && (reserve_rows==4 || reserve_rows==6)) ||
           (limit==191 && (reserve_rows==7 || reserve_rows==9)) ||
           (limit==192 && (reserve_rows==10 || reserve_rows==12))));
  }
  if (limit>190) assert(argc==4);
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
    cap = limit;
    if (n == 11 && !core_check) {
      // If a core has 14 blocks with >=3 private pentads even after
      // 86-|B| further old blocks, it cannot underlie a 130-block core.
      int priv[2048] = {};
      for (int t = 0; t < 2048; t++)
        if (__builtin_popcount(t) == 5) {
          int cnt = 0, f = 0;
          for (int u = t; u; u &= u - 1)
            if (inB[t ^ (u & -u)])
              cnt++, f = t ^ (u & -u);
          if (cnt == 1)
            priv[f]++;
        }
      for (int t = 0; t < 2048; t++)
        if (__builtin_popcount(t) == 6) {
          int cnt = 0;
          for (int v : B)
            cnt += ((v & t) == v && priv[v] >= 3 + 86 - int(B.size()));
          if (cnt >= 14)
            cap = 129;
        }
    }
    N = B.size();
    if (core_check) assert(N==core_check);
    else if (limit>190) {
      bool large_reserve=reserve_rows==9 || reserve_rows==12;
      assert(large_reserve ? N==126 : (N==129 || N==130));
    } else if (reserve_rows) assert(N == 130);
    assert(cap > N && cap - N + 1 < 70);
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

    // The two symmetric cores have an extra line of orbit representatives.
    bool orbitTen = n == 10 && N == 50 && limit == 87;
    if (orbitTen || (n == 12 && N == 126 && limit<=190)) {
      string line;
      getline(cin, line);
      istringstream extra(line);
      vector<int> G(orbitTen ? 20 : 12);
      int w, count = 0;
      for (int &t : G) {
        extra >> t;
        assert(extra && __builtin_popcount(t) == 3);
      }
      while (extra >> w) {
        count++;
        for (int i = 0; i < int(G.size()); i++) {
          int j = find(U, U + l, G[i]) - U;
          assert(j < l && !used[j]);
          used[j] = true;
          if (w >> i & 1) {
            add(G[i] | (1 << n), 1);
            for (int h = 0; h < sz[j]; h++)
              covered[b[j][h]] = true;
          }
        }
        int left = cap - int(B.size());
        fill_n(parent[left + 1], 500, .19f);
        dfs(left, cap - N);
        while (int(B.size()) > N)
          add(B.back(), -1);
        fill_n(covered, m, false);
        fill_n(used, l, false);
      }
      assert(count == (orbitTen ? 5466 : 112));
    } else {
      fill_n(parent[cap - N + 1], 500, .19f);
      dfs(cap - N, cap - N);
    }
    if (++r % 100 == 0 || (n>=10 && N <= 52))
      cerr << r << " bases, nodes " << nodes << ", output types "
           << tables.size() << endl;
  }
  if (core_check)
    cerr << "core=" << core_check << " reserved=" << reserve_rows
         << " completed=" << completed << " independent=" << independent_leaves
         << " tight=" << tight_leaves << endl;
  for (auto &T : tables) {
    for (int v : T)
      cout << v << ' ';
    cout << '\n';
  }
  cerr << "n=" << n + 1 << " bases=" << r << " nodes=" << nodes
       << " labeled=" << found << " types=" << tables.size() << endl;
}
#endif
