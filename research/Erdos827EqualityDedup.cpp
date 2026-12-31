#include <iostream>
#include <array>
#include <set>
#include <algorithm>
using namespace std;
set<array<int,12>> reps;
int main(){ ios::sync_with_stdio(false);cin.tie(nullptr);
 int b[9];
 long long iters=0,seen=0;
 while(cin>>b[0]){
   seen++;for(int i=1;i<9;i++)cin>>b[i];
   int R[9]={},C[12]={};
   for(int t=0;t<4;t++){
     array<array<int,10>,12> D={};
     for(int i=0;i<12;i++)for(int j=0;j<9;j++)if(b[j]>>i&1)D[i][R[j]]++;
     for(int i=0;i<12;i++)C[i]=count_if(D.begin(),D.end(),[&](auto &v){return v<D[i];});
     array<array<int,12>,9> W={};
     for(int i=0;i<9;i++)for(int j=0;j<12;j++)if(b[i]>>j&1)W[i][C[j]]++;
     for(int i=0;i<9;i++)R[i]=count_if(W.begin(),W.end(),[&](auto &v){return v<W[i];});
   }
   array<int,9> P={0,1,2,3,4,5,6,7,8};
   stable_sort(P.begin(),P.end(),[&](int i,int j){return R[i]<R[j];});
   int lim[9]={};
   for(int i=0;i<9;i++)lim[i]=(i&&R[P[i]]==R[P[i-1]])?lim[i-1]:i;
   array<int,12> v,mx={};
   int n;
   do{
     iters++;v.fill(0);
     for(int i=0;i<9;i++)for(int w=b[P[i]];w;w&=w-1)v[__builtin_ctz(w)]|=1<<i;
     sort(v.begin(),v.end());
     mx=max(mx,v);
     n=9;while(n>0&&!next_permutation(P.begin()+lim[n-1],P.begin()+n))n=lim[n-1];
   }while(n>0);
   if(reps.insert(mx).second){for(int x:b)cout<<x<<" ";cout<<'\n';}
 }
 cerr<<seen<<" rows "<<iters<<" perm "<<reps.size()<<" unique\n";
}
