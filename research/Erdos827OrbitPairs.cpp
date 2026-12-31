// Scalar necessary tests on every Frobenius phase. Integers under 2^63.
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <vector>
#include <array>
#include <numeric>
#include <algorithm>
using namespace std;
using ll=int64_t;
constexpr int P=1000003, D=24;
struct Node {
    int d,mask;
    array<vector<int>,D+1> left,right;
};
struct Tri{
    int a[3],e[3],r;
    unsigned bit;
};
int n,m,tcount,nrows;
vector<Tri> tr;
int readint(){
    int32_t v=0;auto k=fread(&v,sizeof(v),1,stdin);assert(k==1);return v;
}
void readmat(vector<int>&a,int n0){
    a.resize(n0);
    auto k=fread(a.data(),4,n0,stdin);assert(k==size_t(n0)); 
    for(int x:a)assert(0<=x&&x<P);
}
inline ll dot(const int *L,const int *R,int d0,int i,int j){
    ll u=0; L+=i*d0;R+=j*d0;
    for(int k=0;k<d0;k++)u+=ll(L[k])*R[k];
    return u;
}
// The three pairs of pure, cross, and joint values in one 5-set.
inline bool may(const Tri&T,const int *L,const int *R,int g){
    int off=1+6*n, block=3+3*n;
    for(int e:T.e) {
        int i=off+block*e;
        ll u=dot(L,R,g,i+2,0);
        for(int h:T.e) if((u-dot(L,R,g,0,off+block*h+2))%P==0)return true;
        if((dot(L,R,g,i,i+1)-dot(L,R,g,i+1,i))%P==0)return true;
    }
    auto area=[&](int a,int b){
        return dot(L,R,g,a,b+1)+dot(L,R,g,a+1,b)-2*dot(L,R,g,a+2,b+2);
    };
    for(int k:T.a){
        int i=1+6*k;
        ll N=dot(L,R,g,i+5,i+2)+dot(L,R,g,i+2,i+5)-dot(L,R,g,i+3,i+4)-dot(L,R,g,i+4,i+3);
        if((N-(area(i,i)%P)*T.r)%P==0)return true;
        for(int e:T.e){
            int j=off+block*e+3+3*k;
            if((N-area(i,j))%P==0||(N-area(j,i))%P==0)return true;
        }
    }
    return false;
}
int main(){
    static_assert(sizeof(int)==4);
    assert(readint()==P);
    n=readint();m=readint();tcount=readint();
    assert(n>=3&&n<=6&&m>=1&&tcount==n*(n-1)*(n-2)/6);
    nrows=1+6*n+n*(n-1)/2*(3+3*n);
    for(int j=0;j<tcount;j++){
        Tri T;for(int&x:T.a){x=readint();assert(x>=0&&x<n);}
        for(int&x:T.e){x=readint();assert(x>=0&&x<n*(n-1)/2);}
        T.r=readint(); assert(T.r>0&&T.r<P);
        T.bit=1u<<j;tr.push_back(T);
    }
    vector<Node>v(m);
    for(auto& a:v){
        a.d=readint();a.mask=readint();
        assert(a.d>=1&&a.d<=D);
        for(int g=1;g<=a.d;g++)if(a.d%g==0){
            readmat(a.left[g],g*nrows);
            readmat(a.right[g],g*g*nrows);
        }
    }
    assert(getchar()==EOF);
    for(int i=0;i<m;i++)for(int j=i;j<m;j++){
        const Node &a=v[i],&b=v[j];
        int g=gcd(a.d,b.d), mask=a.mask&b.mask;
        unsigned bits=0;
        for(int ell=(i==j);ell<g;ell++){
            const int*L=a.left[g].data();
            const int*R=b.right[g].data()+ell*g*nrows;
            bool pass=true;
            for(auto&T:tr) if((mask&T.bit)&&!may(T,L,R,g)){pass=false;break;}
            if(pass)bits|=1u<<ell;
        }
        if(bits)printf("%d %d %u\n",i,j,bits);
    }
}
