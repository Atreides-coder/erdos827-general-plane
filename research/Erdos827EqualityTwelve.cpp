// A=12, max h=6. Add six curves, each must match at least three initial colors.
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
int pop(K m){return __builtin_popcountll(m)+__builtin_popcountll(m>>64);}
int least(K m){return uint64_t(m)?__builtin_ctzll(m):64+__builtin_ctzll(m>>64);}
int n,lim,xc[13],ec[13];
Node R[16];
long long nodes[8]={},pass=0;
vector<Node> cand;
vector<int> opt[66];

void dfs(int d,K single,K twice,K pending){
 nodes[d]++;
 if(d==6){
    assert(!single && !pending);cout<<"answer "<<n;for(int i=6;i<12;i++)cout<<" "<<R[i].x<<" "<<R[i].e;cout<<endl;
    return;
 }
 assert(pending && pop(pending)>=3*(6-d));int u=least(pending);
 for(K z=pending;z;z&=z-1)if(opt[least(z)].size()<opt[u].size())u=least(z);
 for(int k:opt[u]){
    auto &a=cand[k];
    if((a.col&twice))continue;
    K sn=single^a.col,pn=pending&~a.col;
    if(pop(sn)>8*(5-d)||pop(pn)<(5-d)*3)continue;
    bool ok=true;
    for(int j=6;j<6+d;j++)if(!comp(a,R[j])||a.e==R[j].e){ok=false;break;}
    if(!ok)continue;
    for(int j=0;j<12;j++){
       int z=xc[j]+(a.x>>j&1);
       if(z>6||(a.e>>j&1 && ec[j]==lim)){ok=false;break;}
    }
    if(!ok)continue;
    R[6+d]=a;
    for(int j=0;j<12;j++){xc[j]+=a.x>>j&1;ec[j]+=a.e>>j&1;}
    dfs(d+1,sn,twice|(single&a.col),pn);
    for(int j=0;j<12;j++){xc[j]-=a.x>>j&1;ec[j]-=a.e>>j&1;}
 }
}

int main(){ ios::sync_with_stdio(false);cin.tie(nullptr);
 for(int i=1;i<8192;i++)pc[i]=pc[i/2]+(i&1);
 for(int x=0;x<4096;x++)if(pc[x]==6)
    for(int e=x;e;e=(e-1)&x)if(pc[e]==2)all.push_back({x,e,color(x,e)});
 int b,h; long long tot=0;
 while(cin>>h>>lim>>b){
    if(h!=6 ||lim<2){string s;getline(cin,s);continue;}
    fill(xc,xc+13,0);fill(ec,ec+13,0);
    K single=0,twice=0;++n;
    for(int i=0;i<6;i++){
       Node &v=R[i];cin>>v.x>>v.e;v.x|=4096;if(pc[v.e]==1)v.e|=4096;v.col=color(v.x,v.e);
       assert(cin && pc[v.x]==6 && pc[v.e]==2 && !(v.col & twice));twice|=single&v.col;single^=v.col;
       for(int j=0;j<12;j++){xc[j]+=v.x>>j&1;ec[j]+=v.e>>j&1;}
    }
    if(*max_element(ec,ec+12)>lim ||pop(single)<18)continue;
    pass++;cand.clear();for(auto&v:opt)v.clear();
    for(auto&v:all){
       if((v.col&twice)||pop(single&v.col)<3)continue;
       bool ok=true;
       for(int j=v.e;j;j&=j-1)if(ec[__builtin_ctz(j)]==lim){ok=false;break;}
       if(!ok)continue;

       for(int j=0;j<6;j++){
          if(!comp(v,R[j])||v.e==R[j].e){ok=false;break;}

       }
       if(!ok)continue;
       for(K z=single&v.col;z;z&=z-1)opt[least(z)].push_back(cand.size());
       cand.push_back(v);
    }
    tot+=cand.size();
    dfs(0,single,twice,single);
 }
 assert(n==62927 && nodes[6]==12);cerr<<"total "<<n<<" pass "<<pass<<" candidates "<<tot<<" nodes ";for(auto s:nodes)cerr<<s<<" ";cerr<<endl;
}
