// Extend an intersection-two double mark from seven to thirteen labels.
// Variables p[i] are bitsets on 27 old triples. The edge domains for
// pairs of outside vertices are bitsets on the 21 old pairs.
#ifdef NDEBUG
#error "Assertions must be enabled"
#endif
#include <algorithm>
#include <array>
#include <vector>
#include <cassert>
#include <iostream>
#include <fstream>
#include <map>
using namespace std;
using T=unsigned;
using V=vector<T>;

const int D=71,E=89;
int pop(T t){return __builtin_popcount(t);}
bool sub(int a,int b){return (a&~b)==0;}
int ti[128],tr[27];
V genpool[8],v[4378];
// Sizes 5..7 keep all partial triple systems without a table test.
void gen(T m,int k,int i=0){
 if(pop(m)==k){genpool[k].push_back(m);return;}
 for(int j=i;j<27;j++){
    int z=tr[j];bool ok=true;
    for(T h=m;h;h&=h-1)if(pop(tr[__builtin_ctz(h)]&z)>=2){ok=false;break;}
    if(ok)gen(m|(1<<j),k,j+1);
 }
}
long long nodes=0,hist[100][10],cnt=0,ns[10][10];
T p[6];int base;
bool considered[4378];
using Opts=vector<T>;
int ip[21],nt;
T flag[27],ang[128];
void init(){
 for(int i=0;i<128;i++)if(pop(i)==2)ip[nt++]=i;
 assert(nt==21);
 for(int i=0;i<128;i++)for(int j=0;j<21;j++)if(sub(ip[j],i))ang[i]|=1<<j;
 for(int i=0;i<27;i++)flag[i]=ang[tr[i]];
}
map<pair<T,T>,Opts> options;
long long ntests,ngood,passed1,passed2;
T edge(T x){T r=0;for(;x;x&=x-1)r|=flag[__builtin_ctz(x)];return r;}
// If two five-mark eight-sets intersect in an A, they give two k=3 extensions.
// Alternative local test. Use masks of the marks that omit a given
// vertex; count every 8- and 7-subset literally. No degree formula or
// lower bound on nine used here.
#ifdef DIRECT_SUBSETS
template<int N> bool direct(const int *m,int n){
   assert(n<63);
   unsigned long long omit[N]={},pair[N][N]={};
   for(int i=0;i<N;i++){
      for(int j=0;j<n;j++)if(!(m[j]&(1<<i)))omit[i]|=1ULL<<j;
   }
   auto count=[](unsigned long long v){return __builtin_popcountll(v);};
   auto check7=[&](unsigned long long rows,int fives){
      int k=count(rows);
      if(k!=2)return k>=2;
      if(fives<=1)return true;
      int a=__builtin_ctzll(rows), b=__builtin_ctzll(rows&(rows-1));
      return pop(m[a]&m[b])==1;
   };
   for(int i=0;i<N;i++){
      if(N==9&&count(omit[i])<5)return false;
      for(int j=0;j<i;j++){
         auto v=pair[i][j]=omit[i]&omit[j];
         if(N==9){
            if(!check7(v,(count(omit[i])==5)+(count(omit[j])==5)))return false;
         }else{
            if(count(v)<5)return false;
            for(int k=0;k<j;k++){
               if(!check7(v&omit[k],(count(v)==5)+(count(pair[i][k])==5)+(count(pair[j][k])==5)))return false;
            }
         }
      }
   }
   return true;
}
#endif
bool valid(T a,T b,T mask){
 int mark[22]={D,E},n=2;
 for(;a;a&=a-1)mark[n++]=128|tr[__builtin_ctz(a)];
 for(;b;b&=b-1)mark[n++]=256|tr[__builtin_ctz(b)];
 for(;mask;mask&=mask-1)mark[n++]=384|ip[__builtin_ctz(mask)];
#ifdef DIRECT_SUBSETS
 return direct<9>(mark,n);
#endif
 int h[9]={},in[9][9]={};
 for(int l=0;l<n;l++){
   int m=mark[l];for(int t=m;t;t&=t-1){
      int i=__builtin_ctz(t);h[i]++;
      for(int u=t&(t-1);u;u&=u-1)in[i][__builtin_ctz(u)]++;
   }
 }
 for(int i=0;i<9;i++){
   if(n-h[i]<5)return false;
   for(int j=i+1;j<9;j++){
      int k=n-h[i]-h[j]+in[i][j];if(k<2)return false;
      if(k==2&&n-h[i]==5&&n-h[j]==5){
         int g=511;for(int z=0;z<n;z++)if(!(mark[z]&((1<<i)|(1<<j))))g&=mark[z];
         if(pop(g)==2)return false;
      }
   }
 }
 return true;
}
const Opts& fixed(T a,T b){
 auto key=minmax(a,b);auto it=options.find(key);if(it!=options.end())return it->second;
 auto& f=options[key]; T allow=((1<<21)-1)^(edge(a)|edge(b));
 auto rec=[&](auto&&rec,T r,T used,T g)->void{
    ntests++;
    if(valid(a,b,g)){ngood++;f.push_back(g);}
    while(r){T bit=r&-r;r-=bit;int e=ip[__builtin_ctz(bit)];if(!(used&e))rec(rec,r,used|e,g|bit);}
 };
 rec(rec,allow,0,0);return f;
}
struct Job{int i,j;Opts mm;};
long long fin[10][10];

map<array<T,6>,T> memo10;
long long hits10;
bool valid10(const int*m,int n){
  #ifdef DIRECT_SUBSETS
 return direct<10>(m,n);
#endif
 int rem[10][10]={},deg[10]={};
   for(int z=0;z<n;z++){
     for(int t=m[z];t;t&=t-1){
        int i=__builtin_ctz(t);deg[i]++;
        for(int b=t&(t-1);b;b&=b-1)rem[i][__builtin_ctz(b)]++;
     }
   }
   int e[10][10]={};
   for(int i=0;i<10;i++){
      if(n-deg[i]<9)return false;
      for(int j=i+1;j<10;j++){
         int d=e[i][j]=n-deg[i]-deg[j]+rem[i][j];
         if(d<5)return false;
      }
   }
   for(int i=0;i<10;i++)for(int j=i+1;j<10;j++)for(int k=j+1;k<10;k++){
      // This expression overestimates the seven-count by at most one.
      if(e[i][j]-deg[k]+rem[i][k]+rem[j][k]>=4)continue;
      int f=(1<<i)|(1<<j)|(1<<k),c=0,g=1023;
      for(int z=0;z<n;z++)if(!(m[z]&f)){c++;g&=m[z];if(c>=3)break;}
      if(c<2)return false;
      if(c==2&&pop(g)==2&&(e[i][j]==5)+(e[i][k]==5)+(e[j][k]==5)>1)return false;
   }
   return true;
}
// Bit t < 7 permits an extra mark with old point t. Bit 7 means no
// such mark is needed, so no label need be reserved here.
T test10(int i,int j,int k,T a,T b,T c){
   array<T,6> key={p[i],p[j],p[k],a,b,c};
   auto it=memo10.find(key);if(it!=memo10.end())return it->second;
   if(memo10.size()>1000000)memo10.clear();
   hits10++;
   int m[40]={D,E},n=2,pot=127;
   for(int z=0;z<3;z++)for(T h=key[z];h;h&=h-1)m[n++]=tr[__builtin_ctz(h)]|(128<<z);
   for(int z=0;z<3;z++)for(T h=key[3+z];h;h&=h-1){
       int t=ip[__builtin_ctz(h)];m[n++]=t|(896^(512>>z));pot&=~t;
   }
   T ret=0;
   if(valid10(m,n))ret=128;
   else for(int r=pot;r;r&=r-1){m[n]=896|(r&-r);if(valid10(m,n+1))ret|=r&-r;}
   memo10[key]=ret;return ret;
}

void done(T cur,int a3,int a4){
 T miss=((1<<27)-1)^cur,allow=ang[D]|ang[E]|edge(miss);
 T busy[6]={};vector<Job> jobs;
 for(int i=1;i<6;i++)for(int j=0;j<i;j++){
    auto&L=fixed(p[i],p[j]);if(L.empty())return;

    Job x{i,j,{}};
    for(T m:L)if(!(m&~allow))x.mm.push_back(m);
    if(x.mm.empty())return;
    jobs.push_back(x);
 }
 passed1++;
 // Each old pair occurs in at most five marks on thirteen points.
 int left[21]={};
 for(int e=0;e<21;e++)left[e]=sub(ip[e],D)+sub(ip[e],E);
 for(T r=miss;r;r&=r-1)for(T z=flag[__builtin_ctz(r)];z;z&=z-1)left[__builtin_ctz(z)]++;
 stable_sort(jobs.begin(),jobs.end(),[](auto&a,auto&b){return a.mm.size()<b.mm.size();});
 int stage[6][6];for(auto &row:stage)fill(row,row+6,-1);
 T used3[6][6]={};
 auto go=[&](auto&&go,int k)->bool{
   if(k==jobs.size())return true;
   auto &q=jobs[k]; int a=q.i,b=q.j;
   for(auto h:q.mm)if(!(h&(busy[a]|busy[b]))){
      bool ok=true;for(T z=h;z;z&=z-1)if(!left[__builtin_ctz(z)])ok=false;
      if(!ok)continue;
      for(T z=h;z;z&=z-1)left[__builtin_ctz(z)]--;
      busy[a]|=h;busy[b]|=h;
      stage[a][b]=stage[b][a]=h;
      // Test a triangle of outside vertices when its last pair is fixed.
      // Propagate only forced labels and restore them on backtracking.
      int tmp[6]={};
      for(int i=5;i>=0;i--)if(stage[i][a]>=0&&stage[i][b]>=0){
         int d[]={a,b,i};sort(d,d+3);
         int x=d[0],y=d[1],z=d[2];
         T v=test10(x,y,z,stage[x][y],stage[x][z],stage[y][z]);
         v&=~(used3[a][b]|used3[i][a]|used3[i][b]);
         if(!v){ok=false;break;}
         if(v<128&&pop(v)==1){
            tmp[i]=v;used3[a][b]|=v;used3[b][a]|=v;
            used3[i][a]|=v;used3[a][i]|=v;used3[i][b]|=v;used3[b][i]|=v;
         }
      }
      if(ok&&go(go,k+1))return true;
      for(int i=0;i<6;i++)if(int v=tmp[i]){
        used3[a][b]^=v;used3[b][a]^=v;used3[i][a]^=v;used3[a][i]^=v;used3[i][b]^=v;used3[b][i]^=v;
      }
      stage[a][b]=stage[b][a]=-1;
      busy[a]^=h;busy[b]^=h;
      for(T z=h;z;z&=z-1)left[__builtin_ctz(z)]++;
   }
   return false;
 };
 if(!go(go,0))return;
 passed2++;fin[a3][a4]++;
 cout<<base;for(T z:p)cout<<" "<<z;cout<<"\n";
}

void seq(const V&a,int i,T cur,int a3,int a4){
 if(i==6){
   cnt++;done(cur,a3,a4);hist[27-pop(cur)][a3]++;ns[a3][a4]++;
   considered[base]=true;return;
 }
 for(int j=0;j+6-i<=a.size();j++){
    T x=a[j];int k=pop(x);if((6-i)*k+pop(cur)>27)return;
    if(k==3&&a3==1)continue;
    V b;
    for(int l=j+1;l<a.size();l++)if(!(x&a[l]))b.push_back(a[l]);
    p[i]=x;nodes++;seq(b,i+1,cur|x,a3+(k==3),a4+(k==4));
 }
}
int main(){
 int n=0;
 for(int i=1;i<128;i++)if(pop(i)==3&&!sub(i,D)&&!sub(i,E)){tr[n]=i;ti[i]=1<<n++;}
 assert(n==27);init();

 for(int k=5;k<=7;k++){gen(0,k);cerr<<k<<" "<<genpool[k].size()<<endl;}
 for(int k:{3,4}){
    ifstream in(k==3?"Erdos827DoubleSeven.txt":"Erdos827DoubleFour.txt");
    assert(in);int row,lines=0;
    while(in>>row){
       assert(row>=0&&row<4378);
       T m=0;
       for(int j=0;j<k;j++){
          int t;in>>t;
          assert(in&&t>0&&t<128&&ti[t]&&!(m&ti[t]));
          assert(!(edge(m)&ang[t]));
          m|=ti[t];
       }
       v[row].push_back(m);lines++;
    }
    assert(in.eof()&&lines==(k==3?14277:188836));
 }
 assert(genpool[5].size()==182&&genpool[6].size()==22&&genpool[7].size()==2);
 for(base=0;base<4378;base++){
    for(int k=5;k<=7;k++)v[base].insert(v[base].end(),genpool[k].begin(),genpool[k].end());
    seq(v[base],0,0,0,0);
    if(base%100==0)cerr<<base<<" "<<nodes<<" "<<cnt<<" "<<passed1<<" "<<passed2<<" "<<hits10<<endl;
 }
 for(int i=0;i<=1;i++)for(int j=0;j<=6;j++)if(ns[i][j])cerr<<i<<"+"<<j<<" "<<ns[i][j]<<" -> "<<fin[i][j]<<endl;
 for(int i=0;i<5;i++)cerr<<"h="<<i<<" "<<hist[i][0]<<" "<<hist[i][1]<<endl;
 cerr<<"total "<<passed1<<" "<<passed2<<" of "<<cnt<<" "<<count(considered,considered+4378,true)<<endl;
 assert(cnt==4919407&&passed1==3283730&&passed2==0);
}
