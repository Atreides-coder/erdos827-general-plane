// The distinguished point occupies bit 12. Its incident colors already cancel.
#include <cassert>
#ifdef NDEBUG
#error "Keep assertions enabled"
#endif
#include <string>
#include <algorithm>
#include <array>
#include <vector>
#include <iostream>
#include <unordered_map>
#include <cstdint>
using namespace std;
int pc[8192];
using K=__uint128_t;
struct Node {int x,e;K col;};
vector<Node> all;
bool comp(const Node&A,const Node&B){
 int t=A.x&B.x;if(pc[t]<3)return true;
 if(pc[t]>3)return false;
 int i=t&A.e,j=t&B.e;
 if(!i||!j)return true;
 return pc[i]==1&&pc[j]==1&&i!=j;
}
K color(int x,int e){
 K c=0;for(int a=e&4095;a;a&=a-1)for(int b=(x^e)&4095;b;b&=b-1){
   int i=__builtin_ctz(a),j=__builtin_ctz(b);
   if(i<j)swap(i,j);
   c|=K(1)<<(i*(i-1)/2+j);
 }
 return c;
}
struct Hash{size_t operator()(K x)const{return uint64_t(x)^(uint64_t(x>>64)*0x9e3779b97f4a7c15ULL);}};
int main(){ ios::sync_with_stdio(false);cin.tie(nullptr);
 for(int i=1;i<8192;i++)pc[i]=pc[i/2]+(i&1);
 for(int x=0;x<4096;x++)if(pc[x]==6)
    for(int e=x;e;e=(e-1)&x)if(pc[e]==2)all.push_back({x,e,color(x,e)});
 int a,b,n=0,step=0,sol=0,worst=0;
 int h;while(cin>>h>>a>>b){if(h!=9){string s;getline(cin,s);continue;}
    Node row[9];K p=0;++n;
    for(auto&v:row){cin>>v.x>>v.e;v.x|=4096;if(pc[v.e]==1)v.e|=4096;v.col=color(v.x,v.e);p^=v.col;}
    assert(cin);if(__builtin_popcountll(p)+__builtin_popcountll(p>>64)>32)continue;
    step++;vector<Node> may;
    for(auto&v:all){
       K y=p^v.col;
       if(__builtin_popcountll(y)+__builtin_popcountll(y>>64)>24)continue;
       if(all_of(row,row+9,[&](auto&w){return comp(w,v);}))may.push_back(v);
    }
    int m=may.size();worst=max(worst,m);
    unordered_multimap<K,pair<int,int>,Hash> tab;
    for(int k=1;k<m-1;k++){
       for(int j=k-1,i=0;i<j;i++)if(comp(may[i],may[j]))tab.emplace(may[i].col^may[j].col,pair{i,j});
       for(int l=k+1;l<m;l++)if(comp(may[k],may[l])){
          auto [it,end]=tab.equal_range(p^may[k].col^may[l].col);
          for(;it!=end;it++){
            auto [i,j]=it->second;
            if(!comp(may[i],may[k])||!comp(may[i],may[l])||!comp(may[j],may[k])||!comp(may[j],may[l]))continue;
            sol++;cout<<n<<" ";for(int q:{i,j,k,l})cout<<may[q].x<<" "<<may[q].e<<" ";cout<<"\n";
          }
       }
    }
 }
 assert(n==7040 && sol==0);cerr<<"total "<<n<<" step "<<step<<" max "<<worst<<" hits "<<sol<<"\n";
}
