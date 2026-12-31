// Compute the 45 window norms in F_10009[t]/(f) by modular resultants.
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <algorithm>
#include <vector>
using namespace std;
constexpr int P=10009, M=16;
int d,inv[P];
int mod(int64_t x){x%=P;return int(x<0?x+P:x);}
struct Pol{int a[M+1]={}; int deg()const{for(int i=d;i>=0;--i)if(a[i])return i;return -1;}};
Pol f;
int power(int x,int k){int y=1;for(;k;k>>=1,x=x*x%P)if(k&1)y=x*y%P;return y;}
int norm(Pol g){
 Pol a=f;
 int sign=1,n=d,m=g.deg();
 if(m<0)return 0;
 while(m>0){
    int b=g.a[m];
    for(int i=n;i>=m;--i){
        int c=mod(int64_t(a.a[i])*inv[b]);
        for(int j=0;j<m;j++)a.a[i-m+j]=mod(a.a[i-m+j]-c*g.a[j]);
        a.a[i]=0;
    }
    int r=a.deg();if(r<0)return 0;
    sign=sign*power(b,n-r)%P;
    if((n*m)%2)sign=P-sign;
    n=m;m=r;swap(a,g);
 }
 return sign*power(g.a[0],n)%P;
}
Pol operator-(const Pol&a,const Pol&b){
 Pol r;for(int i=0;i<d;i++)r.a[i]=mod(a.a[i]-b.a[i]);return r;
}
Pol operator*(const Pol&a,const Pol&b){
 Pol r;
 if(a.deg()<=0||b.deg()<=0){
    bool sa=a.deg()<=0;
    int v=sa?a.a[0]:b.a[0];const Pol&o=sa?b:a;
    for(int i=0;i<d;i++)r.a[i]=v*o.a[i]%P;
    return r;
 }
 int64_t x[2*M]={};
 for(int i=0;i<d;i++)for(int j=0;j<d;j++)x[i+j]+=a.a[i]*b.a[j];
 for(int i=2*d-2;i>=d;i--){
    int v=mod(x[i]);
    for(int j=0;j<d;j++)x[i-d+j]-=v*f.a[j];
 }
 for(int i=0;i<d;i++)r.a[i]=mod(x[i]);
 return r;
}
using Pt=array<Pol,2>;
using Tri=array<int,3>;
vector<Tri> triangles;
Pt delta[5][5],R[10];
int main(){
 ios::sync_with_stdio(false);cin.tie(nullptr);
 for(int i=1;i<P;i++)inv[i]=power(i,P-2);
 for(int i=0;i<5;i++)for(int j=i+1;j<5;j++)for(int k=j+1;k<5;k++)triangles.push_back({i,j,k});
 int count,samples;cin>>d>>samples>>count;
 assert(d>=2&&d<=M&&count>=1&&samples>0);
 vector<array<int,4>> data(count);
 for(auto &a:data)for(auto&v:a)cin>>v;
 Pt Z[5]={};
 for(int k=0;k<samples;k++){
    for(int i=0;i<d;i++)cin>>f.a[i];f.a[d]=1;
    for(int j=3;j<5;j++)for(auto&a:Z[j])for(int i=0;i<d;i++)cin>>a.a[i];
    for(auto&a:data){
        for(int i=0;i<4;i++)Z[1+i/2][i%2].a[0]=a[i];
        for(int i=0;i<5;i++)for(int j=0;j<5;j++)if(i!=j)for(int h=0;h<2;h++)delta[i][j][h]=Z[i][h]-Z[j][h];
        for(int i=0;i<10;i++){
            auto [x,y,z]=triangles[i];
            auto [p,q]=delta[x][y];auto [r,s]=delta[x][z];auto [a1,b1]=delta[y][z];
            auto area=p*s-q*r;
            R[i]={p*q*r*s*a1*b1,area*area};
        }
        for(int i=0;i<10;i++)for(int j=i+1;j<10;j++){
            auto A=triangles[i],B=triangles[j];int J[3],K[6];
            int len=int(set_intersection(A.begin(),A.end(),B.begin(),B.end(),J)-J);
            Pol v;
            if(len==1)v=R[i][0]*R[j][1]-R[i][1]*R[j][0];
            else{
                set_symmetric_difference(A.begin(),A.end(),B.begin(),B.end(),K);
                auto [p,q]=delta[J[0]][K[0]];auto [r,s]=delta[J[0]][K[1]];
                auto [aa,bb]=delta[J[1]][K[0]];auto [cc,dd]=delta[J[1]][K[1]];
                v=p*r*bb*dd-q*s*aa*cc;
            }
            cout<<norm(v)<<' ';
        }
        cout<<'\n';
    }
 }
 assert(cin);return 0;
}
