// c++ -std=c++17 -O3 -fsanitize=undefined Erdos827JointFlags.cpp -o check
// ./check < Erdos827JointFlags.txt
// ./check reverse < Erdos827JointFlags.txt
#ifdef NDEBUG
#error Run with enabled assertions
#endif
#include <algorithm>
#include <array>
#include <cassert>
#include <iomanip>
#include <iostream>
#include <limits>
#include <numeric>
#include <vector>
using namespace std;
using I=long long;
using Big=__int128;
static constexpr int N=1<<15;
int bit(int a,int b) {
    assert(a!=b);
    if(a<b)swap(a,b);
    return 1<<(a*(a-1)/2+b);
}
int id[N],code[N][6];
vector<int> reps;
int deg(int g,int a) {
    int h=0;
    for(int b=0;b<6;b++)if(a!=b)h+=!!(g&bit(a,b));
    return h;
}
void init() {
    fill(id,id+N,-1);
    for(int g=0;g<N;g++){
        if(id[g]<0) {
            int h=int(reps.size());reps.push_back(g);
            array<int,6> p;
            iota(p.begin(),p.end(),0);
            do {
                int y=0;
                for(int a=0;a<6;a++)for(int b=0;b<a;b++)if(g&bit(a,b))y|=bit(p[a],p[b]);
                id[y]=h;
            }while(next_permutation(p.begin(),p.end()));
        }
        for(int a=0;a<6;a++){
            int i=0,p[5];
            for(int h=1;h>=0;h--)for(int b=0;b<6;b++)if(b!=a&&!!(g&bit(a,b))==h)p[i++]=b;
            int v=deg(g,a)<<10;
            for(int j=0;j<5;j++)for(int k=0;k<j;k++)if(g&bit(p[j],p[k]))v|=bit(j,k);
            code[g][a]=v;
        }
    }
    assert(reps.size()==156);
}
I D,lambda,price[156],fee[6144][1024];
void read_table() {
    int n4,n5;
    cin>>D>>lambda>>n4>>n5;
    assert(cin && D==100000000000LL && 0<=lambda && lambda<=2*D && n4==0);
    for(int i=0;i<156;i++){
        int g=reps[i],e=__builtin_popcount(g),z=0;
        for(int a=0;a<6;a++)z+=deg(g,a)==0;
        price[i]=120*(14*(4*D+lambda)*e+63*D*z);
    }
    for(int t=0;t<n5;t++){
        I w,l;int k,c;
        cin>>w>>k>>l>>c;
        assert(cin && w>0 && 0<=k && k<=5 && c>0 && c<=1024);
        int s[1024]={}; I unary[1024]={};
        for(int b=0;b<c;b++){
            int j,h;cin>>j>>h;assert(cin && 0<=j && j<1024 && h && !s[j]);s[j]=h;
        }
        int mul=1;
        for(int b=0;b<k;b++)mul=mul*(5-b)/(b+1);
        array<int,5> p={0,1,2,3,4};
        int den=0;
        do {
            if(any_of(p.begin(),p.begin()+k,[k](int j){return j>=k;}))continue;
            den+=mul;
            vector<pair<int,I>> v;
            for(int j=0;j<1024;j++)if(s[j]){
                int y=0;
                for(int a=0;a<5;a++)for(int b=0;b<a;b++)if(j&bit(a,b))y|=bit(p[a],p[b]);
                I x=s[j];
                unary[y]+=mul*(8*x*x-8*(2*l+1)*x);
                v.emplace_back(y,x);
            }
            for(auto [i,x]:v)for(auto [j,y]:v)
                fee[1024*k+i][j]+=112*w*mul*x*y;
        }while(next_permutation(p.begin(),p.end()));
        assert(den==120);
        for(int i=0;i<1024;i++)for(int j=0;j<1024;j++)
            fee[1024*k+i][j]+=w*(unary[i]+unary[j]+240*l*(l+1));
    }
    I v=0,h=0;
    for(I y:price)v=max(v,abs(y));
    for(auto &a:fee)for(I &y:a){y*=504;h=max(h,abs(y));}
    assert(Big(7)*v+Big(21)*h<=numeric_limits<I>::max());
}
unsigned short links[1<<20][6];
I least=numeric_limits<I>::max(),counted=0;
void run(bool rev) {
    int t=0;
    for(int a=0;a<6;a++)for(int b=0;b<a;b++)for(int c=0;c<b;c++) {
        int m=1<<t++;
        for(int j=0;j<m;j++){
            auto f=links[j+m];copy_n(links[j],6,f);
            f[a]|=bit(b,c);f[b]|=bit(a-1,c);f[c]|=bit(a-1,b-1);
        }
    }
    for(int h=0;h<156;h++) {
        int g=reps[h],add[6]={};
        for(int i=0;i<6;i++)for(int j=0;j<6;j++)if(j!=i && (g&bit(i,j)))add[i]|=bit(5,j-(j>i));
        for(int j=0;j<(1<<20);j++){
            int v[7],i=0;v[6]=g;
            for(;i<6;i++){
                int x=v[i]=links[j][i]|add[i];
                if(rev ? id[x]<h : id[x]>h)break;
            }
            if(i<6)continue;
            counted++;
            I sc=0;
            for(int a=0;a<7;a++){
                sc+=price[id[v[a]]];
                for(int b=0;b<a;b++){
                    int x=code[v[a]][b],y=code[v[b]][a-1];
                    assert((x>>10)==(y>>10));
                    sc-=fee[x][y&1023];
                }
            }
            least=min(least,sc);
        }
    }
}
int main(int argc,char**argv){
    init();read_table();run(argc>1);
    Big den=Big(7)*120*504*D;
    cout<<"checked "<<counted<<" minimum "<<least<<" lambda "<<lambda<<"/"<<D<<"\n";
    Big rhs=Big(1716)*least;
    assert(lambda*4==3*D);
    assert(4*rhs>3429*den);
    cout<<"19 J + 4 Z >= "<<(I)((4*rhs+den-1)/den)<<"\n";
    // Integer consequences, without assuming that J is near 152.
    int threshold=3430;
    for(int L=0;L<20;L++) {
        int xmax=(286+L)/2;
        int ymax=(1430+3*L)/2;
        assert(3*xmax+4*ymax<threshold);
    }
    cout<<"L >= 20\n";
}
