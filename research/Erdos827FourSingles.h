// Called from Erdos827CoverHierarchy.cpp, in the special twelve-point mode.
// B contains a fixed core of size N and a partial list of actual or
// substituted triples through vertex 11. A row not covered by these
// triples must be an independently assigned five-set.
long long completed = 0, independent_leaves = 0, tight_leaves = 0;
void check_four_singles(int last) {
  assert(n == 11 && (cap == 131 || cap == 132) && (N == 84 || N == 86));
  ++completed;
  vector<int> holes;
  int deg[13];
  copy(d,d+13,deg);
  for (int i=0; i<m; i++) {
    bool hit=false;
    for (int j:a[i]) if (inB[U[j]+(1<<n)]) hit=true;
    if (hit) continue;
    for (int x:holes) if (__builtin_popcount(x&F[i])>=3) return;
    for (int u=0;u<n;u++) if ((F[i]>>u&1) && ++deg[u]>last) return;
    holes.push_back(F[i]);
  }
  assert(int(holes.size())<=reserve_rows);
  ++independent_leaves;
  if (cap==131 && N==84) {
    int priv[4096]={};
    for (int t=0;t<4096;t++) if (__builtin_popcount(t)==5) {
      int count=0, x=0;
      for (int u=t;u;u&=u-1) if (inB[t^(u&-u)]) {
        x=t^(u&-u);
        ++count;
      }
      if (count==1) ++priv[x];
    }
    // At most one ordinary purchase outside the chosen list of 126.
    // Look only at private pentads of blocks through the pivot.
    int high=0;
    for(int x:B)
      if ((x & (1<<n)) && priv[x]>=4) ++high;
    if (holes.empty() && B.size()==127 && high>=42) return;
    if (holes.empty() && B.size()==126 && high==42 &&
        all_of(B.begin(), B.end(), [&](int x){return priv[x]>=5;})) {
      ++tight_leaves;
      return;
    }
  }
  cerr << "Unresolved leaf, " << holes.size() << " holes" << endl;
  for (int x:B) cerr << x << ' ';
  cerr << endl;
  exit(3);
}
