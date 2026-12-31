// Exact cyclotomic reduction and rank certificates from coprime univariate
// reductions with leading coefficient protected.  Each output row keeps
// the original phase and exponent data. The final number is diagnostic only.
#include <algorithm>
#include <iostream>
#include <numeric>
#include <string>
#include <vector>
#include <array>
#include <map>
#include <set>
#include <sstream>
#include <cassert>
#ifdef NDEBUG
#error "Assertions required"
#endif
using namespace std;
int n,h,m,P;
int e[7][7];
struct Q {int d[6];};
vector<Q> conditions;
vector<array<int,4>> forbid;
int cyc[80][80];
int perm[17], xp[17][5];
int powm(int a,int p){int r=1;for(;p;p/=2,a=(long)a*a%P)if(p&1)r=(long)r*a%P;return r;}
int prim[80],root[80];
void init(){
 int p=0;
 for(int i=0;i<7;i++)for(int j=i+1;j<7;j++){
   if(i==3&&j==6||i==4&&j==5)e[i][j]=e[j][i]=-1;
   else if(i>=3){
    int a=(i==3&&j==4||i==5&&j==6)?16:15;
    e[i][j]=e[j][i]=a;
   }else e[i][j]=e[j][i]=p++;
 }
 for(int i=0;i<7;i++)for(int j=0;j<7;j++)for(int k=j+1;k<7;k++)
   if(i!=j&&i!=k&&e[i][j]>=0&&e[i][k]>=0)forbid.push_back({e[i][j],16,e[i][k],16});
 for(int i=0;i<7;i++)for(int j=i+1;j<7;j++)for(int k=j+1;k<7;k++)for(int l=k+1;l<7;l++){
  int f[3][2]={{e[i][j],e[k][l]},{e[i][k],e[j][l]},{e[i][l],e[j][k]}};
  for(int u=0;u<3;u++)for(int v=0;v<u;v++)if(min({f[u][0],f[u][1],f[v][0],f[v][1]})>=0)forbid.push_back({f[u][0],f[u][1],f[v][0],f[v][1]});
  if(e[i][j]>=0&&e[i][k]>=0&&e[i][l]>=0&&e[j][k]>=0&&e[j][l]>=0&&e[k][l]>=0){
    conditions.push_back({e[i][k],e[k][l],e[i][j],e[j][k],e[i][l],e[j][l]});
    conditions.push_back({e[i][l],e[k][l],e[i][j],e[j][l],e[i][k],e[j][k]});
  }
 }
 for(int i=0;i<3;i++){
  // P3=0,P4=1,P5=b*t,P6=b*t+1
  conditions.push_back({e[i][3],e[i][5],16,e[i][4],15,e[i][6]});
  conditions.push_back({e[i][4],e[i][6],16,e[i][3],15,e[i][5]});
 }
 for(int n=1;n<=72;n++){
  P=((20000/n)+1)*n+1;
  for(;;P+=n){
   int i=2;while(i*i<=P&&P%i)i++;
   if(i*i>P)break;
  }
  prim[n]=P;
  for(int i=1;i<P;i++){
   int z=powm(i,(P-1)/n),t=1,k=1;
   for(;k<n;k++){t=(long)t*z%P;if(t==1)break;}
   if(k==n){root[n]=z;break;}
  }
  assert(root[n]);
  vector<int> a(n+1);a[0]=-1;a[n]=1;
  for(int k=1;k<n;k++)if(n%k==0){
   int d=k;while(!cyc[k][d])d--;
   vector<int> b(a.size()-d);
   for(int i=(int)b.size()-1;i>=0;i--){
    b[i]=a[i+d];for(int j=0;j<=d;j++)a[i+j]-=b[i]*cyc[k][j];
   }
   for(int i:a)assert(!i);
   a=b;
  }
  copy(a.begin(),a.end(),cyc[n]);
 }
}
using PP=vector<int>;
void clean(PP&v){while(v.size()&&!v.back())v.pop_back();}
PP gcdp(PP a, PP b){
 while(!b.empty()){
  int x=powm(b.back(),P-2);
  while(a.size()>=b.size()){
   int d=a.size()-b.size(),k=(long)a.back()*x%P;
   for(int j=0;j<b.size();j++)a[j+d]=(a[j+d]+(long)(P-k)*b[j])%P;
   clean(a);
  }
  swap(a,b);
 }
 return a;
}
int ord;
int W[160][80], evals[80];
void setup(){
 P=prim[n];ord=n;while(!cyc[n][ord])ord--;
 for(int i=0;i<n;i++){
  evals[i]=powm(root[n],i);
  for(int j=0;j<ord;j++)W[i][j]=(j==i);
  if(i>=ord){
   int t=W[i-1][ord-1];
   for(int j=0;j<ord;j++)W[i][j]=(j?W[i-1][j-1]:0)-cyc[n][j]*t;
  }
 }
}
using V=array<int,4>;
using C=array<int,48>;
map<V,C> poly;
int calc(int k){
 poly.clear();
 for(int i=0;i<16;i++){
  auto A=conditions[k+(i>>3)];
  int a=A.d[i&1],b=A.d[2+(i>>1&1)],c=A.d[4+(i>>2&1)];
  V f={};for(int j=0;j<h;j++)f[j]=xp[a][j]+xp[b][j]+xp[c][j];
  int q=(perm[a]+perm[b]+perm[c])%n;
  auto&v=poly[f];int s=__builtin_parity(i)?-1:1;
  for(int j=0;j<ord;j++)v[j]+=s*W[q][j];
 }
 for(auto i=poly.begin();i!=poly.end();)if(i->second==C{})i=poly.erase(i);else ++i;
 return poly.size();
}
PP gcd1;
int process(){
 if(!h){
  for(int k=0;k<conditions.size();k+=2){
   int tot=0;
   for(int i=0;i<16;i++){
    auto A=conditions[k+(i>>3)];
    int a=A.d[i&1],b=A.d[2+(i>>1&1)],c=A.d[4+(i>>2&1)];
    int val=evals[(perm[a]+perm[b]+perm[c])%n];
    tot+=(__builtin_parity(i)?-val:val);
   }
   if(tot%P)return 1;
  }
  return 0;
 }
 gcd1.clear(); bool lf=false;
 for(int k=0;k<conditions.size();k+=2){
  int sz=calc(k);if(!sz)continue;
  if(sz==1)return 2;
  if(h==1){
   int lo=poly.begin()->first[0], hi=poly.rbegin()->first[0];
   PP a(hi-lo+1);
   for(auto &p:poly){
    long z=0;
    for(int j=0;j<ord;j++)z+=(long)p.second[j]*evals[j];a[p.first[0]-lo]=((z%P)+P)%P;
   }
   if(a.back())lf=true;
   clean(a);
   gcd1=gcdp(gcd1,a);
   if(lf&&gcd1.size()==1)return 3;
  }
  if(sz==2){
   V v;
   for(int j=0;j<h;j++)v[j]=poly.rbegin()->first[j]-poly.begin()->first[j];
   for(auto &q:forbid){
    for(int s:{1,-1}){
     int j=0;while(j<h&&v[j]==s*(xp[q[0]][j]+xp[q[1]][j]-xp[q[2]][j]-xp[q[3]][j]))j++;
     if(j<h)continue;
     int shift=(-s*(perm[q[0]]+perm[q[1]]-perm[q[2]]-perm[q[3]])+2*n)%n;
     C z=poly.begin()->second;
     for(int u=0;u<ord;u++)for(int l=0;l<ord;l++)z[l]+=poly.rbegin()->second[u]*W[(u+shift)%n][l];
     if(z==C{})return 4;
    }
   }
  }
 }
 return 0;
}
int main(){
 ios::sync_with_stdio(0);cin.tie(nullptr);
 init();string line;long total=0;int stat[5][6]={};int prev=-1;
 while(getline(cin,line)){
  istringstream s(line);string z;
  for(int i=0;i<4;i++)s>>z;
  s>>h>>n;
  assert(s && h>=0 && h<=4 && n>=1 && n<=72);
  for(int i=0;i<16;i++){s>>perm[i];for(int j=0;j<h;j++)s>>xp[i][j];}
  assert(s); if(n!=prev)setup();
  prev=n;assert(ord<=48);
  int q=process();stat[h][q]++;
  if(!q)cout<<line<<' '<<gcd1.size()<<'\n';
  total++;
 }
 assert(total==539236 && stat[0][0]==0 && stat[1][0]==60614 && stat[2][0]==32198 && stat[3][0]==1588 && stat[4][0]==38);
 cerr<<"input "<<total<<'\n';for(auto&r:stat){for(auto i:r)cerr<<i<<' ';cerr<<'\n';}
}
