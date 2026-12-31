// Linear 3-uniform families on 13 vertices. No four edges on seven
// or five on nine. Maximum point degree 4. Seek minimum intersection degree 4.
#include <iostream>
#include <algorithm>
#include <vector>
#include <cassert>
#ifdef NDEBUG
#error "Assertions required"
#endif
using namespace std;
int pc[8192];vector<int> F; long long nodes[12],hits=0;
// Only monotone necessary conditions are applied to partial families.
bool add(int x){
    int y[13]={};
    for(int v:F)if(pc[x&v]>=2)return 0;
    for(int a=0;a<(int)F.size();a++) {
        for(int b=0;b<a;b++)for(int c=0;c<b;c++){
            int w=x|F[a]|F[b]|F[c];if(pc[w]<8)return 0;
            for(int d=0;d<c;d++)if(pc[w|F[d]]<10)return 0;
        }
    }
    F.push_back(x);
    for(int v:F){
        int cnt=0;
        for(int a:F)if(v&a)cnt++;
        if(cnt>6){F.pop_back();return 0;}
        for(int i=0;i<13;i++)if((v>>i&1)&& ++y[i]>4){F.pop_back();return 0;}
    }
    return 1;
}
vector<int> opts;
void go(int it){
    ++nodes[F.size()];
    bool ok=1;
    for(int v:F){
        int cnt=0;
        for(int w:F)if(v&w)cnt++;
        ok &=cnt>=5;
    }
    if(ok){++hits;return;}
    if(F.size()==11)return;
    for(int i=it;i<(int)opts.size();i++)if(add(opts[i])){go(i+1);F.pop_back();}
}
int main(){
    for(int i=1;i<8192;i++){pc[i]=pc[i/2]+i%2;if(pc[i]==3&&!(i&7))opts.push_back(i);}
    assert(opts.size()==120);
    // All k neighbours of 012 have disjoint outside pairs, except for
    // at most one repeat of one point. Relabel pairs and try all apices.
    for(int k=4;k<=5;k++)for(int t=0;t<2;t++)for(int i=0;i<(k==4?81:243);i++){
        int z=i;F={7};
        for(int j=0;j<k;j++,z/=3){
            int x=(1<<(z%3))|(3<<(3+2*j-(t&&j>0)));
            if(!add(x))break;
        }
        if(F.size()==k+1)go(0);
    }
    for(int i=5;i<=11;i++)cout<<"size="<<i<<" tested="<<nodes[i]<<"\n";
    cout<<"minimum degree >=4: "<<hits<<endl;
    assert(nodes[5]>0 && hits==0);
}
