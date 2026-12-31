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

int pop(K m){return __builtin_popcountll(m)+__builtin_popcountll(m>>64);}
int least(K m){return uint64_t(m)?__builtin_ctzll(m):64+__builtin_ctzll(m>>64);}
int n;
Node R[14];
long long nodes[6]={},pass=0;
vector<Node> cand;
vector<int> opt[66];
// "single" is the set of edges with odd multiplicity, not necessarily 1.
// Each of m unchosen rows shares at most m-1 of its eight colours
// with another unchosen row. Thus at least m*(9-m) colours are odd.
void dfs(int d,K single){
 nodes[d]++;
 if(d==5){
    assert(!single);cout<<"answer "<<n;for(int i=9;i<14;i++)cout<<" "<<R[i].x<<" "<<R[i].e;cout<<endl;
    return;
 }
 assert(single && pop(single)>=(5-d)*(4+d));int u=least(single);
 for(K z=single;z;z&=z-1)if(opt[least(z)].size()<opt[u].size())u=least(z);
 for(int k:opt[u]){
    const auto &a=cand[k];
    K sn=single^a.col;
    if(pop(sn)>8*(4-d)||pop(sn)<(4-d)*(5+d))continue;
    bool ok=true;
    for(int j=9;j<9+d;j++)if(!comp(a,R[j])){ok=false;break;}
    if(!ok)continue;
    R[9+d]=a;
    dfs(d+1,sn);
 }
}
int main(){ ios::sync_with_stdio(false);cin.tie(nullptr);
 for(int i=1;i<8192;i++)pc[i]=pc[i/2]+(i&1);
 for(int x=0;x<4096;x++)if(pc[x]==6)
    for(int e=x;e;e=(e-1)&x)if(pc[e]==2)all.push_back({x,e,color(x,e)});
 int b,h,lim, hist[7]={}; long long tot=0;
 while(cin>>h>>lim>>b){
    if(h==6 && lim==3){
       int count[12]={};
       for(int i=0;i<6;i++){
          int x,e;cin>>x>>e;assert(cin && pc[x]==5);
          for(int j=0;j<12;j++)count[j]+=x>>j&1;
       }
       hist[*max_element(count,count+12)]++;
       continue;
    }
    if(h!=9){string s;getline(cin,s);continue;}
    K single=0;++n;
    for(int i=0;i<9;i++){
       Node &v=R[i];cin>>v.x>>v.e;v.x|=4096;if(pc[v.e]==1)v.e|=4096;v.col=color(v.x,v.e);
       assert(cin && pc[v.x]==6 && pc[v.e]==2);single^=v.col;
    }
    if(pop(single)<20||pop(single)>40)continue;
    pass++;cand.clear();for(auto&v:opt)v.clear();
    for(auto&v:all){
       if(pop(single&v.col)<4)continue;
       if(pop(v.col^single)>32)continue;
       bool ok=true;
       for(int j=0;j<9;j++){
          if(!comp(v,R[j])){ok=false;break;}
       }
       if(!ok)continue;
       for(K z=v.col;z;z&=z-1)opt[least(z)].push_back(cand.size());
       cand.push_back(v);
    }
    tot+=cand.size();
    dfs(0,single);
 }
 assert(cin.eof() && hist[3]+hist[4]==709 && hist[5]+hist[6]==0);
 cerr<<"h=6 a=3 max columns";for(int k=0;k<=6;k++)cerr<<" "<<k<<":"<<hist[k];cerr<<"\n";
 assert(n==7040 && nodes[5]==0);
 cerr<<"total "<<n<<" pass "<<pass<<" candidates "<<tot<<" nodes ";for(auto s:nodes)cerr<<s<<" ";cerr<<endl;
}
