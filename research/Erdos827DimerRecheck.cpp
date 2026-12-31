// Independent check. Integer vectors in the indicated direction order,
// direct powers at the two trial centers, a full turn of semicircle counts.
#include <array>
#include <cassert>
#include <cstdio>
#include <vector>
using namespace std;
struct V {
    long long x,y;
    V operator+(V b) const { return {x+b.x,y+b.y}; }
    V operator-(V b) const { return {x-b.x,y-b.y}; }
    long long norm() const { return x*x+y*y; }
};
int power[16][16][16], label[8];
void directions() {
    // Eight distinct unoriented lines, in strictly increasing order.
    constexpr long long L=65;
    V u[16]={{65,0},{60,25},{52,39},{25,60},{0,65},{-25,60},{-52,39},{-60,25}};
    for(int k=0;k<8;k++){
        u[k+8]=V{0,0}-u[k];
        assert(u[k].norm()==L*L);
    }
    for(int i=0;i<16;i++)for(int j=0;j<16;j++)for(int k=0;k<16;k++){
        long long q=(u[i]+u[j]-u[k]).norm()-L*L;
        power[i][j][k]=(q>0)-(q<0);
    }
}
bool centered(const int *a) {
    int h[16]={},first=0,prev=0,turns=0;
    for(int i=0;i<8;i++) h[(a[i]+8*(i/4))%16]++;
    int count=0;
    for(int i=0;i<8;i++) count+=h[i];
    for(int i=0;i<16;i++) {
        int d=count-4;
        if(d) {
            if(!first) first=d;
            if(prev*d<0) turns++;
            prev=d;
        }
        count+=h[(i+8)%16]-h[i];
    }
    if(first*prev<0) turns++;
    return !first || turns>=6;
}
int mn[3][5];
long long N=0,pass=0,eq=0;
void examine(int *a) {
    N++;
    if(!centered(a)) return;
    auto opp=[](int z){return (z+8)%16;};
    for(int b=0;b<=4;b+=4) {
        int P=a[b],S=a[b+1],Q=a[b+2],T=a[b+3];
        if(Q==T || Q==opp(T) || a[4-b]==P || a[5-b]==S) return;
        for(auto z: {Q,T}) if(z==opp(P)||z==opp(S)||z==a[4-b]||z==a[5-b]) return;
    }
    if(a[0]==opp(a[1]) && a[4]==opp(a[5])) return;
    int h=0;
    for(int i=2;i<=3;i++)for(int j=6;j<=7;j++)h+=a[i]==a[j];
    if(h==2 && !(a[0]==a[5] && a[1]==a[4])) return;
    pass++;
    int l=0,z=0;
    for(int b=0;b<=4;b+=4) for(int j=2;j<=3;j++) {
        int q=a[b+j],t=a[b+5-j],p=a[b],s=a[b+1];
        l+=power[s][t][opp(q)]*power[p][s][opp(t)]<0;
        z+=power[p][q][a[4-b]]*power[s][t][a[5-b]]<0;
        if(b==0) for(int k=6;k<=7;k++){
            z+=power[a[4]][a[k]][p]*power[a[4]][a[k]][q]<0;
            z+=power[a[5]][a[13-k]][s]*power[a[5]][a[13-k]][t]<0;
        }
    }
    if(mn[h][l]>z)mn[h][l]=z;
    if(z+l==2)eq++;
    assert(z+l>=2 && (z+l>=3 || h==2));
}
int main(){
    directions();
    for(auto &r:mn)for(int &x:r)x=99;
    long long end=1;
    for(int k=1;k<=8;k++) {
        end=1;
        for(int j=0;j<7;j++)end*=k;
        for(long long code=0;code<end;code++){
            int used=1;
            long long t=code;
            for(int j=1;j<=7;j++){label[j]=int(t%k);used|=1<<label[j];t/=k;}
            if(used+1!=1<<k)continue;
            for(int signs=0;signs<128;signs++){
                int a[8]={};
                for(int j=1;j<=7;j++)a[j]=label[j]+8*((signs>>(j-1))&1);
                examine(a);
            }
        }
    }
    printf("total %lld retained %lld two lower %lld\n",N,pass,eq);
    for(auto &r:mn){for(auto v:r)printf("%3d",v);puts("");}
}
