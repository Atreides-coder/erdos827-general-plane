// See Erdos827SharedPacking.py. The prefix may include duplicate purchases.
// Stop on first coverage, reserving all remaining purchases for conflict tests.
#define E827_LIBRARY
#include "Erdos827CoverHierarchy.cpp"

int dupes[4096];
long long tried=0;
void audit12(int left) {
  ++tried;
  int priv[4096]={},full[792], k=0;
  for(int m=31;m<4096;m++)if(__builtin_popcount(m)==5){
     int b=0,w=0;
     for(int q=m;q;q&=q-1) if(inB[m^(q&-q)]) {++b; w=m^(q&-q);}
     assert(b>0);
     if(b==1)++priv[w];
     if(b==5)full[k++]=m;
  }
  int j=0;
  for(int a=0;a<k;a++){
    int m=full[a]; bool real=true;
    for(int q=m;q;q&=q-1){
     int t=m^(q&-q);
     if(priv[t]<=2+2*dupes[t]+2*left)real=false;
    }
    if(real){
      for(int b=0;b<j;b++)if(__builtin_popcount(m&full[b])>=4)return;
      full[j++]=m;
    }
  }
  ++found;
  cout << left;
  for (int x : B) cout << " " << x;
  cout << "\n";
}

void visitCover(int money, int last) {
  nodes++;
  if (N>87)
    return;
  int W[221] = {};
  int k = 0;
  for (int i = 0; i < m; i++)
    if (!covered[i]) {
      k++;
      for (int j : a[i])
        W[j]++;
    }
  if (k == 0) return audit12(money);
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
  if (dual(money, W, 0))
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
    visitCover(money - 1, last);
    add(block, -1);
    for (int l = 0; l < ct; l++)
      covered[touched[l]] = false;
  }
  if (N<87 && last >= int(B.size()) - N + 1) {
    bool ok = true;
    for (int x = 0; x < n; x++)
      if ((F[row] >> x & 1) && d[x] >= last - 1)
        ok = false;
    if (ok) {
      covered[row] = true;
      add(F[row], 1);
      ++N;
      visitCover(money - 1, last - 1);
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
  n=11;
  int limit=132;
  string s;
  int r=0;
  while(getline(cin,s)){
    istringstream ss(s);
    int x;
    B.clear();
    fill_n(d,13,0);
    fill_n(inB,8192,false);
    fill_n(sz,220,0);
    fill_n(dupes,4096,0);
    while(ss>>x){
      if(x==-1)continue;
      assert(x>0 && x<2048 && __builtin_popcount(x)==4);
      dupes[x]+=inB[x];
      add(x,1);
    }
    cap=limit;N=B.size();
    assert(N>=84 && N<=87);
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


    fill_n(parent[cap-N+1],500,.19f);
    visitCover(cap-N,cap-N);
    ++r;
  }
  assert(r == 87);
  cerr << r << " prefixes, " << nodes << " nodes, " << tried << " covered, "
       << found << " left" << endl;
}
