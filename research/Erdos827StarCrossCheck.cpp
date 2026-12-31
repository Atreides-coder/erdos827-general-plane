// Independent check: append one entire star at a time. The current
// point classes are words over 0 (absent), 1 (leaf) and 2 (center).
#include <algorithm>
#include <cassert>
#include <iostream>
#include <vector>
#ifdef NDEBUG
#error Assertions required
#endif
using Types = std::vector<std::pair<int, int>>;
int size_goal, least, words[81], miss[81][81], supports[81], centers[81];
long long checked;
void evaluate(const Types &state) {
  ++checked;
  int total = 0;
  for (auto [x, n] : state) {
    int f = words[x];
    int need = f;
    // Sum the individual lower costs, omitting i itself.
    for (auto [y, k] : state) {
      int z = miss[x][y];
      int cost = z >= 4 ? 88 : z >= 2 ? 87 : z == 1 ? 86 : 84;
      if (f >= 8)
        cost = std::max(cost, 87);
      need += (k - (x == y)) * cost;
    }
    int b = 131;
    if (f >= 5 || (f == 4 && state.front().first == 0))
      b = 132;
    // Test each possible row value directly. Above 132 the conditional
    // strengthening may fail, so assign no more than 133.
    while (b < 133 && 8 * b < need)
      ++b;
    total += n * b;
  }
  least = std::min(least, total);
}
void addStar(const Types &s, int d);
void fill(const Types &s, int d, int i, int left, int leaves, int owner,
          Types &next) {
  if (i == int(s.size())) {
    if (leaves || owner)
      return;
    for (int k = 0; k < d; k++) {
      int common = 0;
      bool same = false;
      for (auto [x, m] : next)
        if ((supports[x] & 1) && (supports[x] & (2 << k))) {
          common += m;
          if ((centers[x] & 1) && (centers[x] & (2 << k)))
            same = true;
        }
      if (common > 6 || (same && common > 5))
        return;
    }
    addStar(next, d + 1);
    return;
  }
  auto [x, n] = s[i];
  auto old = next.size();
  for (int p = 0; p <= owner; p++)
    for (int q = 0; q <= std::min(n - p, leaves); q++) {
      if (leaves - q + owner - p > left - n)
        continue;
      if (n - p - q)
        next.emplace_back(x * 3, n - p - q);
      if (q)
        next.emplace_back(x * 3 + 1, q);
      if (p)
        next.emplace_back(x * 3 + 2, 1);
      fill(s, d, i + 1, left - n, leaves - q, owner - p, next);
      next.resize(old);
    }
}
void addStar(const Types &s, int d) {
  if (d == size_goal)
    return evaluate(s);
  Types next;
  next.reserve(13);
  fill(s, d, 0, 13, 6, 1, next);
}
int main() {
  for (int n : {3, 4}) {
    size_goal = n;
    least = 2000;
    checked = 0;
    for (int i = 0; i < 81; i++) {
      supports[i] = centers[i] = words[i] = 0;
      int t = i;
      for (int r = 0; r < n; r++, t /= 3) {
        if (t % 3)
          supports[i] |= 1 << r;
        if (t % 3 == 2)
          centers[i] |= 1 << r;
        words[i] += t % 3 == 0 ? 3 : t % 3 == 1 ? 1 : 0;
      }
      for (int j = 0; j < 81; j++) {
        miss[i][j] = 0;
        int x = i, y = j;
        for (int r = 0; r < n; r++, x /= 3, y /= 3) {
          if (x % 3 == 0 && y % 3 == 0)
            miss[i][j] += 3;
          else if (x % 3 + y % 3 == 1)
            miss[i][j]++;
        }
      }
    }
    addStar({{0, 13}}, 0);
    std::cout << n << " columns, " << checked << " states, lower bound "
              << least << std::endl;
    assert(least == (n == 3 ? 1712 : 1717));
  }
}
