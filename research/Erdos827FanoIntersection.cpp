// A family of 5-sets on 12 points avoiding intersection 3 has size <=25.
// To refute 26, fix a maximum degree vertex. Its link has >=11 edges.
// Enumerate that link, then look for the rest as a clique on 5-sets.
#ifdef NDEBUG
#error Enable assertions
#endif
#include <algorithm>
#include <cassert>
#include <iostream>
#include <vector>
using namespace std;
using V=vector<int>;
int pc(int x){return __builtin_popcount((unsigned)x);}
long long links=0, nodes=0, large=0;
int rows[330],deg[11],hit[331];
V fives;
void search(const V &cand,int depth,int n){
    ++nodes;
    assert(depth+n<26);
    if((int)cand.size()+n+depth<26)return;
    // In each color, every pair has intersection 3, so at most one fits.
    int stk[462],color[462],len=0;
    int c=0;
    V pool=cand,left;
    while(!pool.empty()){
        ++c;left.clear();int beg=len;
        for(int x:pool){
            bool ok=true;
            for(int i=beg;i<len;i++)if(pc(x&stk[i])!=3){ok=false;break;}
            if(ok){stk[len]=x;color[len++]=c;}else left.push_back(x);
        }
        swap(pool,left);
    }
    for(int i=len-1;i>=0;i--){
        if(color[i]+n+depth<26)return;
        int x=stk[i];bool ok=true;
        for(int k=0;k<11;k++)if((x>>k&1)&&deg[k]>=n)ok=false;
        if(!ok)continue;
        for(int k=0;k<11;k++)deg[k]+=x>>k&1;
        V nxt;
        for(int j=0;j<i;j++)if(pc(x&stk[j])!=3)nxt.push_back(stk[j]);
        search(nxt,depth+1,n);
        for(int k=0;k<11;k++)deg[k]-=x>>k&1;
    }
}
void extend(int n){
    ++large;++hit[n];assert(n<26);
    V cand;
    for(int x:fives){
        int j=0;for(;j<n;j++)if(pc(x&rows[j])==3)break;
        if(j==n)cand.push_back(x);
    }
    if(n+(int)cand.size()<26)return;
    for(int k=0;k<11;k++){
        deg[k]=0;for(int i=0;i<n;i++)deg[k]+=rows[i]>>k&1;
    }
    search(cand,0,n);
}
void dfs(int n,int last){
    ++links;
    if(n>=11)extend(n);
    // Minimum sorted mask sequence among permutations of the 11 vertices.
    int sym=0;
    for(int i=1;i<11;i++){
        bool ok=true;
        for(int j=0;j<n;j++)if(((rows[j]>>i)^(rows[j]>>(i-1)))&1)ok=false;
        if(ok)sym|=1<<i;
    }
    for(int x=15;x<2048;){
        if(x>last&&!(x&sym&~(x<<1))){
            int j=0;for(;j<n;j++)if(pc(x&rows[j])==2)break;
            if(j==n){rows[n]=x;dfs(n+1,x);}
        }
        int l=x&-x,y=x+l;x=(((x^y)/l)>>2)|y;
    }
}
int main(){
    for(int x=0;x<2048;x++)if(pc(x)==5)fives.push_back(x);
    assert(fives.size()==462);
    // The 25-set lower example uses the extra vertex on the link rows only.
    V sharp={15,23,27,29,30,225,226,228,232,240,480,736,1248,
             3920,3722,3724,3366,3721,2900,2904,2897,3365,3363,2898,2079};
    for(int i=0;i<25;i++){
        if(i<13)sharp[i]|=2048;else sharp[i]^=2048;
        assert(pc(sharp[i])==5);
        for(int j=0;j<i;j++)assert(sharp[i]!=sharp[j]&&pc(sharp[i]&sharp[j])!=3);
    }
    dfs(0,0);
    cout<<"Link prefixes "<<links<<", large "<<large<<", extension nodes "<<nodes<<endl;
    for(int n=11;n<26;n++)if(hit[n])cout<<n<<" "<<hit[n]<<endl;
    assert(links==987977&&large==538108&&nodes==6830911);
}
