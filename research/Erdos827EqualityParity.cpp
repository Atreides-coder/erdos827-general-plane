// Coloured supports at a point x. Input: all representatives of nine
// five-subsets of 12 with intersections <=2. Six-row case generated here.
// X[i] = support excluding x. E[i] = endpoints excluding x. If |E[i]|=1,
// x is the other endpoint. See Erdos827EqualityParity.md for the proof.
#include <iostream>
#include <array>
#include <cassert>
#ifdef NDEBUG
#error "Assertions required"
#endif
#include <vector>
#include <algorithm>
using namespace std;
int n=9,pc[4096],X[10],E[10],M[10];
int O[10][15],B[10][10][15];
using Arr=array<int,10>;
long long N[10][10][10];
bool pairtest(int a,int b,int e,int f){
 int w=a&b;
 if(pc[w]<=1)return true;
 if(pc[e]==1&&pc[f]==1)return false;
 if(pc[e]==1)return !(f&w)||(!(e&w)&&pc[f&w]==1);
 if(pc[f]==1)return !(e&w)||(!(f&w)&&pc[e&w]==1);
 return !(e&f);
}
// Count possible H0 rows, keeping only necessary tests for H1,H2.
void check(int a){
 int c=0;
 for(int i=0;i<n;i++)if(pc[E[i]]==2){
  bool good=0;
  for(int k=0;k<n;k++)if(!(X[i]&X[k])){
    for(int j=0;j<n;j++)if(j!=i && pc[X[i]&X[j]]==2&&!(E[i]&X[j])&&!(E[j]&~X[i])&&(X[k]&X[j])&&!(X[k]&E[j])&&!(X[j]&E[k]))good=true;
  }
  c+=good;
 }

 assert(c<=1 && (c==0 || a==2));
 cout<<n<<" "<<a<<" "<<c;
 for(int i=0;i<n;i++)cout<<" "<<X[i]<<" "<<E[i];
 cout<<"\n";
 N[n][a][c]++;
}
// Each row has 5 + 10 endpoint choices. 'odd' is the XOR of its coloured
// incidence masks so far. opt stores the permitted choices per future row.
void rec(int d,Arr opt,int odd,int a){
 if(d==n){if(!odd)check(a);return;}
 if(d==n-1&&(pc[odd]!=2&&pc[odd]!=4))return;
 for(int u=opt[d];u;u&=u-1){
    int p=__builtin_ctz(u);
    E[d]=O[d][p];
    M[d]=pc[E[d]]==1?X[d]^E[d]:E[d];
    if(d==n-1 && M[d]!=odd)continue;
    Arr nx=opt;
    bool ok=true;
    for(int j=d+1;j<n;j++)if(!(nx[j]&=B[d][j][p])){ok=false;break;}
    if(ok)rec(d+1,nx,odd^M[d],a+(pc[E[d]]==1));
 }
}
void read_nine(){
 n=9;
 for(int i=0;i<4096;i++)pc[i]=__builtin_popcount(i);
 int ct=0;
 while(cin>>X[0]){
    for(int i=1;i<n;i++){cin>>X[i];assert(cin);}
    for(int i=0;i<n;i++){
       assert(X[i]>=0 && X[i]<4096 && pc[X[i]]==5);
       for(int j=0;j<i;j++)assert(pc[X[i]&X[j]]<=2);
    }

    ct++;
    for(int i=0;i<n;i++){
      int best=-1,idx=-1;
      for(int j=i;j<n;j++){
        int p=0;
        for(int a=0;a<n;a++)p+=(pc[X[j]&X[a]]==2)*(a<i?10:1);
        if(p>best){best=p;idx=j;}
      }
      swap(X[i],X[idx]);
      int m=0;for(int w=X[i];w;w=(w-1)&X[i])if(pc[w]<=2)O[i][m++]=w;
    }
    for(int i=0;i<n;i++)for(int j=0;j<n;j++)for(int p=0;p<15;p++){
        int v=0;for(int t=0;t<15;t++)if(pairtest(X[i],X[j],O[i][p],O[j][t]))v|=1<<t;
        B[i][j][p]=v;
    }
    Arr opt; opt.fill((1<<15)-1);
    rec(0,opt,0,0);
 }
 assert(cin.eof() && ct==4777);
 cerr<<"done "<<ct<<endl;
}
// Six-row search: column d is present in U[d], coloured in marked[d].
// The six-bit masks here are transposed relative to X[i], E[i].
int a,ee;
int edge[6][6],rem[6][6],slots[6];
int marked[16],U[12],cost[64],coldegree;
vector<int> opts[12];

int graphbit;int cap;
void search(int d,int limit){
 if(d==12){
    for(int i=0;i<6;i++)if(slots[i])return;
    for(int i=a;i<6;i++)for(int j=0;j<a;j++){
       int common=0;bool good=true;
       for(int d=0;d<12;d++)if((U[d]>>i&1)&&(U[d]>>j&1)){
         common++;
         if(edge[i][j]) {if(!(marked[d]>>j&1))good=false;}
         else if(marked[d]>>i&1)good=false;
       }
       if(common==2&&!good)return;
    }

    for(int i=0;i<6;i++){
        X[i]=E[i]=0;
        for(int k=0;k<12;k++)if(U[k]>>i&1) {
            X[i]|=1<<k;
            if(bool(marked[k]>>i&1)==(i>=a))E[i]|=1<<k;
        }
        assert(pc[X[i]]==5 && pc[E[i]]==(i<a?1:2));
        for(int j=0;j<i;j++)assert(pairtest(X[i],X[j],E[i],E[j]));
    }
    check(a);
    return;
 }
 int x=marked[d];
 for(int y:opts[d]){
    if(cost[y]>limit)continue;
    if(x==0&&d&&marked[d-1]==0&&y<U[d-1])continue;
    U[d]=y;
    int z=y^x;
    bool ok=true;
    for(int i=0;i<6;i++)if(z>>i&1){
        if(slots[i]==0){ok=false;break;}
        for(int j=0;j<6;j++)if(i!=j&&(y>>j&1)&&rem[i][j]<=0)ok=false;
    }
    if(!ok)continue;
    for(int i=0;i<6;i++)if(z>>i&1){
       slots[i]--;
       for(int j=0;j<6;j++)if((y>>j&1)&& (z>>j&1?i<j:true)){
          rem[i][j]--;rem[j][i]--;
       }
    }
    search(d+1,limit-cost[y]);
    for(int i=0;i<6;i++)if(z>>i&1){
       slots[i]++;
       for(int j=0;j<6;j++)if((y>>j&1)&& (z>>j&1?i<j:true)){
          rem[i][j]++;rem[j][i]++;
       }
    }
 }
}
void six(){
 n=6;
 for(int i=0;i<64;i++){pc[i]=__builtin_popcount(i);cost[i]=(pc[i]-2)*(pc[i]-3)/2;}
 for(a=0;a<=4;a++){
    ee=(1<<a)-1;
    vector<int> perm{0,1,2,3,4,5};
    for(graphbit=0;graphbit<(1<<15);graphbit++){
       int deg[6]={},k=0;coldegree=0;cap=6;
       for(int i=0;i<6;i++)for(int j=0;j<i;j++){
         int e=(graphbit>>k++)&1;
         edge[i][j]=edge[j][i]=e;
         deg[i]+=e;deg[j]+=e;
         bool small=(i<a)||(e&&j>=a);
         // Pair capacity, predebit one for each prescribed colour.
         rem[j][i]=rem[i][j]=2-e-small;
         cap-=small;
         if(e)marked[coldegree++]=(1<<i)|(1<<j);
       }
       if(cap<0)continue;
       bool ok=true;
       for(int i=0;i<6;i++){if(deg[i]!=(i<a?4:2))ok=false;slots[i]=5-deg[i];}
       if(!ok)continue;
       do {
          if(!all_of(perm.begin(),perm.begin()+a,[](int i){return i<a;}))continue;
          int m=0; k=0;
          for(int i=0;i<6;i++)for(int j=0;j<i;j++)m|=edge[perm[i]][perm[j]]<<k++;
          if(m<graphbit)ok=false;
       }while(next_permutation(perm.begin(),perm.end()));
       if(!ok)continue;
       fill(marked+coldegree,marked+12,0);
       for(int d=0;d<12;d++){
          opts[d].clear(); int x=marked[d];
          for(int y=x;y<64;y++)if((y&x)==x&&cost[y]<=cap){
             int z=y^x;
             // At most two rows on one pair can have the same endpoint.
             if(pc[z&ee]+max(pc[x&ee],pc[x&~ee])>2)continue;
             bool good=true;
             for(int i=a;i<6;i++)if(x>>i&1)for(int j=0;j<a;j++)if(z>>j&1) {
                 if(edge[i][j])good=false;
             }
             if(!good)continue;
             opts[d].push_back(y);
          }
       }
       search(0,cap);
    }
 }
}
int main(){
    ios::sync_with_stdio(false);cin.tie(nullptr);
    for(int i=0;i<4096;i++)pc[i]=__builtin_popcount(i);
    six();read_nine();
    for(int k:{6,9})for(int i=0;i<=k;i++)for(int j=0;j<=k;j++)
        if(N[k][i][j]) cerr<<k<<" "<<i<<" "<<j<<" "<<N[k][i][j]<<"\n";
}
