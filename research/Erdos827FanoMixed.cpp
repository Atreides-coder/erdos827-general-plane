// Exhaust all coverage improvements on two clean seven-sets meeting in five.
#ifdef NDEBUG
#error Enable assertions
#endif
#include <algorithm>
#include <array>
#include <cassert>
#include <iostream>
#include <vector>
using namespace std;
using Bits=unsigned __int128;
int pc(Bits v){return __builtin_popcountll((unsigned long long)v)+__builtin_popcountll((unsigned long long)(v>>64));}
long long nodes=0;
int cost,limit;
void check(Bits left,Bits *list,int n,int paid){
    ++nodes;
    assert(pc(left)+paid>=limit);
    Bits options[61],possible=0;
    int m=0,best=-1;
    for(int i=0;i<n;i++){
        Bits y=list[i]&left;
        int count=pc(y);
        if(count<=cost)continue;
        if(count>best){
            best=count;
            options[m]=m?options[0]:y;
            options[0]=y;
        }else options[m]=y;
        ++m;possible|=y;
    }
    if(!m)return;
    int r=pc(possible);
    // At most best new pentads per purchase. Unreachable pentads stay unpaid.
    if(paid+pc(left)-r+(r/best)*cost+min(r%best,cost)>=limit)return;
    if(paid+cost<limit)check(left&~options[0],options+1,m-1,paid+cost);
    check(left,options+1,m-1,paid);
}
void run(bool different){
    // W=01234, old marked block 0123. Complementary pairs on 0123.
    int P[3][2]={{3,12},{5,10},{9,6}};
    vector<int> blocks{15};
    for(int side=0;side<2;side++){
        int a=1<<(5+2*side),b=2*a;
        int extras[3]={16|a,16|b,a|b};
        if(side&&different)swap(extras[1],extras[2]);
        for(int j=0;j<3;j++)for(int pair:P[j])blocks.push_back(extras[j]|pair);
    }
    int X=96,Y=384;
    vector<int> miss;
    for(int w=0;w<512;w++)if(pc(w)==5){
        int hit=0;for(int x:blocks)hit+=(x&w)==x;
        if(!(w&X)||!(w&Y))assert(hit==1);
        if(!hit)miss.push_back(w);
    }
    assert(miss.size()==(different?63:65));
    Bits columns[61];int n=0;
    for(int b=0;b<512;b++)if(pc(b)==4&&(b&X)&&(b&Y)){
        Bits y=0;
        for(int j=0;j<(int)miss.size();j++)if((miss[j]&b)==b)y|=Bits(1)<<j;
        assert(n<61&&pc(y)<=5);
        columns[n++]=y;
    }
    assert(n==61);
    for(int w:{4,3,2}){
        nodes=0;cost=w;limit=w==4?60:w==3?(different?47:49):34;
        check((Bits(1)<<miss.size())-1,columns,n,0);
        cout<<"different "<<different<<" cost "<<w<<" lower "<<limit<<" nodes "<<nodes<<endl;
    }
}
int main(){run(false);run(true);}
