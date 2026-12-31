// Exact modular projection of moving pairs. See proof note. FLINT 3.x.
#include <flint/nmod.h>
#include <flint/nmod_poly.h>
#include <cassert>
#include <cstdint>
#include <bit>
#include <cstdio>
#include <array>
#include <vector>
#include <algorithm>
#include <map>
#include <iostream>
#include <cstdlib>
using namespace std;
constexpr int p=1000003;
static int inv[p];
struct F {
 int v;
 F(long long n=0):v((n%p+p)%p){}
 F operator+(F b)const{return v+b.v;}
 F operator-(F b)const{return v-b.v;}
 F operator-()const{return -v;}
 F operator*(F b)const{return 1LL*v*b.v;}
 F operator/(F b)const{assert(b.v);return *this*F(inv[b.v]);}
 F pow(int k)const{F r=1;for(F a=*this;k;k>>=1,a=a*a)if(k&1)r=r*a;return r;}
};
struct P {
 F a[9];
 P(F c=0,F b=0,F d=0){a[0]=c;a[1]=b;a[2]=d;}
 int deg()const{for(int i=8;i>=0;--i)if(a[i].v)return i;return -1;}
 P operator+(const P& b)const{P r;for(int i=0;i<=8;i++)r.a[i]=a[i]+b.a[i];return r;}
 P operator-(const P& b)const{P r;for(int i=0;i<=8;i++)r.a[i]=a[i]-b.a[i];return r;}
 P operator*(const P& b)const{
  P r;int d=deg(),e=b.deg();assert(d+e<=8);
  for(int i=0;i<=d;i++) for(int j=0;j<=e;j++)r.a[i+j]=r.a[i+j]+a[i]*b.a[j];
  return r;
 }
};
template<class T> struct Vec{
 T x,y;
 Vec operator+(Vec b)const{return {x+b.x,y+b.y};}
 Vec operator-(Vec b)const{return {x-b.x,y-b.y};}
 Vec operator*(T t)const{return {x*t,y*t};}
 Vec mul(Vec b)const{return {x*b.x-y*b.y,x*b.y+y*b.x};}
 T dot(Vec b)const{return x*b.x+y*b.y;}
 T det(Vec b)const{return x*b.y-y*b.x;}
 T norm()const{return dot(*this);}
};
using V=Vec<F>;
using W=Vec<P>;
W w(V a){return {P(a.x),P(a.y)};}
V rot(V a){return {-a.y,a.x};}
int label[5][3]={{2,3,4},{2,4,3},{3,2,4},{3,4,2},{4,2,3}};
int ix(int m){return countr_zero(unsigned(m));}
int strip(int& m){int i=ix(m);m&=m-1;return i;}
struct Spec { int A,B,order,lo,full; };
constexpr int Y=1<<6,X=1<<5;
vector<Spec> specs(int T,int ty,bool skip=true){
 vector<Spec> L;
 const int e=1<<label[ty][0], f=1<<label[ty][1];
 for(int a=1;a<128;++a)if(popcount(unsigned(a))==3 && !(a&~(T|X|Y)))
 for(int b=a+1;b<128;++b)if(popcount(unsigned(b))==3 && !(b&~(T|X|Y)) && ((a|b)&(X|Y))==(X|Y)){
  bool full=popcount(unsigned(a|b))==5;
  int q=a&b;
  auto rem=[&](int g,int id)->int{
    if(full)return 2*(!!(a&g && a&id)+!!(b&g && b&id));
    return !!((a|b)&g && ((q&id)||(q&g)));
  };
  auto d=[&](int id){return full?4*(!!(a&id)+!!(b&id)):((q&id)?4:2);};
  int order=d(Y)-rem(f,Y)-rem(e,Y);
  if(skip && (!order || d(X)-rem(4,X)-rem(8,X)==0))continue;
  L.push_back({a,b,order,rem(f,Y),full});
 }
 return L;
}
struct Setup{
 V U[7]; F C[7]; F h; F alpha[2],den[2];
 bool make(int ty,int variable,int val){
   F R[4]={7,13,18,31};R[variable]=val;h=val;
   for(int i=0;i<5;i++){
    C[i]=i==1?-R[0]:R[i?i-1:0]; U[i]={C[i]*h,h/C[i]};
   }
   for(int i=0;i<5;i++)for(int j=0;j<i;j++)if(C[i].v==C[j].v)return false;
   for(int l=0;l<=1;l++){
    auto [i,j,k]=array<int,3>{label[l*ty][0],label[l*ty][1],label[l*ty][2]};
    F a=C[0]*C[0],b=C[i]*C[i],c=C[k]*C[k];
    F rad=h*h*(F(1)+a*b)*(F(1)+a*c)*(F(1)+b*c)/(a*b*c);
    den[l]=(U[i]-U[j]).norm();
    if(!den[l].v)return false;
    F d=rad/den[l]-F(1);
    F r=d.pow((p+1)/4);
    if((r*r-d).v || !r.v)return false;
    alpha[l]=r;
   }
   return true;
 }
};
struct Row {
 V u[7],L,M;
 W B;
 P D;
 pair<P,P> values[128];
 void init(const Setup& z,int ty,int sign,int slope) {
    copy(z.U,z.U+5,u);
    F a=(sign&1)?-z.alpha[0]:z.alpha[0],b=(sign&2)?-z.alpha[1]:z.alpha[1];
    V v=u[3]-u[2],r={1,slope};
    u[5]=u[2]+r*(r.dot(v+rot(v)*a)/r.norm());
    L=u[label[ty][0]];v=u[label[ty][1]]-L;
    M=v+rot(v)*b;
    B=w(v)+w(rot(v)-v*b)*P(0,1);
    D=P(1,F(-2)*b,b*b+F(1));
    for(int t=1;t<128;t++)if(popcount(unsigned(t))==3){
        int c=t;int i=strip(c),j=strip(c),k=strip(c);V x=u[i],y=u[j],d=x-y;
        if(k==6){
          auto len=[&](V x){return P((x-L).norm())*D+B.dot(w(M-(x-L)*F(2)));};
          auto area=P((x-L).det(y-L))*D+B.det(w(d));
          values[t]={P(d.norm())*len(x)*len(y),area*area};
        }else{
          V e=u[k]-x,f=u[k]-y;
          F area=f.det(e);
          values[t]={P(d.norm()*e.norm()*f.norm()),P(area*area)};
        }
    }
 }
 P get(Spec l)const{
    P ans;
    if(l.full){
       const auto& [a,b]=values[l.A]; const auto& [g,h]=values[l.B];
       ans=a*h-b*g;
    }else{
       int e=l.A&l.B, s=l.A^l.B;
       if(e&Y){
           int i=ix(e),j=strip(s),k=ix(s);
           W v=(B-w(u[j]-L)*D).mul(B-w(u[k]-L)*D);
           V c=(u[i]-u[j]).mul(u[i]-u[k]);
           ans=v.det(w(c));
       }else{
           int i=strip(e),j=ix(e),k=ix(s);
           V x=u[i]-L,y=u[j]-L;
           P dot=P(x.dot(y))*D+B.dot(w(M-x-y));
           P det=P(x.det(y))*D+B.det(w(x-y));
           V a=u[i]-u[k],b=u[j]-u[k];
           ans=dot*P(a.det(b))+det*P(a.dot(b));
       }
    }
    assert(ans.deg()<=l.order+l.lo);
    for(int k=0;k<l.lo;k++)assert(!ans.a[k].v);
    for(int k=0;k<=l.order;k++)ans.a[k]=ans.a[k+l.lo];
    for(int k=l.order+1;k<=8;k++)ans.a[k]=0;
    return ans;
 }
};
F result(P f,int m,P g,int n){
   int a=f.deg(), b=g.deg();
   if(a<0||b<0||(a<m&&b<n))return 0;
   F r=1;
   if(a<m)r=g.a[b].pow(m-a)*F((n*(m-a))%2?-1:1);
   if(b<n)r=f.a[a].pow(n-b);
   while(b>0){
     if(a*b%2)r=-r;
     int old=a;
     while(a>=b){
        F t=f.a[a]/g.a[b];
        for(int j=0;j<=b;j++)f.a[a-b+j]=f.a[a-b+j]-t*g.a[j];
        while(a>=0&&!f.a[a].v)--a;
     }
     if(a<0)return 0;
     r=r*g.a[b].pow(old-a);
     swap(f,g);swap(a,b);
   }
   return r*g.a[0].pow(a);
}
struct Bound{int a,b,d;};
Bound sizes(Spec l){
    int ax=(!(l.full))?2:((l.A&l.B&X)?6:4);
    int by=(!(l.full))?4:((l.A&l.B&Y)?8:4);
    return {ax,by,l.full?20:8};
}
Bound bounds(Spec f, Spec g){
 auto [x,y,z]=sizes(f);auto [a,b,d]=sizes(g);
 int A=2*(x*g.order+a*f.order),B=2*(y*g.order+b*f.order);
 return {A,B,4*(z*g.order+d*f.order+A+B)};
}
struct Interp{
    nn_ptr *tree;
    slong N;
    vector<ulong>w;
    nmod_t mod;
    Interp(slong n,vector<ulong>& a):N(n),w(n){
        nmod_init(&mod,p);
        tree=_nmod_poly_tree_alloc(n);
        _nmod_poly_tree_build(tree,a.data(),n,mod);
        _nmod_poly_interpolation_weights(w.data(),tree,n,mod);
    }
    ~Interp(){_nmod_poly_tree_free(tree,N);}
    void apply(nmod_poly_t r,vector<ulong>& v){
        nmod_poly_fit_length(r,N);
        _nmod_poly_interpolate_nmod_vec_fast_precomp(r->coeffs,v.data(),tree,w.data(),N,mod);
        r->length=N;
        _nmod_poly_normalise(r);
    }
};
void simple(nmod_poly_t f){
 nmod_poly_t g,h; nmod_poly_init(g,p); nmod_poly_init(h,p);
 nmod_poly_derivative(g,f); nmod_poly_gcd(h,g,f); nmod_poly_div(f,f,h);
 nmod_poly_clear(g);nmod_poly_clear(h);
}
int main(int argc,char**argv){
 assert(argc>=3);
 inv[1]=1;for(int i=2;i<p;i++)inv[i]=p-(1LL*(p/i)*inv[p%i])%p;
 int ty=atoi(argv[1]),var=atoi(argv[2]); assert(ty>=1&&ty<=4&&var>=0&&var<=3);
 vector<Spec> L=specs(7,ty),R=specs(28,ty);
 assert(L.size()==33 && R.size()==28);
 int ns=0;
 for(auto f:L)for(auto g:R)ns=max(ns,bounds(f,g).d+1);
 int size=L.size()*R.size();
 vector<Setup>Z; vector<ulong> values;
 for(int i=1;i<p&&int(Z.size())<ns+2;i++){
     Setup z;
     if(!z.make(ty,var,i))continue;
     Z.push_back(z); values.push_back(i);
 }
 assert(int(values.size())==ns+2);
 vector<vector<ulong>> A(size,vector<ulong>(ns+2)),D=A;
 for(int d=0;d<2;d++){
   for(int i=0;i<ns+2;i++){
     P f[4][33],g[4][28]; Row row;
     for(int k=0;k<4;k++){
       row.init(Z[i],ty,k,d?37:19);
       for(int j=0;j<33;j++)f[k][j]=row.get(L[j]);
       for(int j=0;j<28;j++)g[k][j]=row.get(R[j]);
     }
     F pw[2][257];
     for(int k=0;k<2;k++){
       pw[k][0]=1;for(int j=1;j<=256;j++)pw[k][j]=pw[k][j-1]*Z[i].den[k];
     }
     for(int j=0;j<33;j++)for(int r=0;r<28;r++){
        Bound b=bounds(L[j],R[r]);
        F res=pw[0][b.a]*pw[1][b.b];
        for(int k=0;k<4;k++)res=res*result(f[k][j],L[j].order,g[k][r],R[r].order);
        (d?D:A)[j*28+r][i]=res.v;
     }
   }
 }
 nmod_poly_t f,g,e,all,uni;
 for(auto a:{f,g,e,all,uni})nmod_poly_init(a,p);
 nmod_poly_one(all);
 map<int,Interp*> tables;
 int maxextr=0;
 // Remove the obvious singular values of the old parameter and its signed/inverted copies.
 vector<int> q={7,13,18,31};
 nmod_poly_one(uni);
 auto add=[&](int d){nmod_poly_zero(e);nmod_poly_set_coeff_ui(e,0,F(-d).v);nmod_poly_set_coeff_ui(e,1,1);nmod_poly_mul(uni,uni,e);};
 add(0);
 auto sq=[&](F t){nmod_poly_zero(e);nmod_poly_set_coeff_ui(e,0,t.v);nmod_poly_set_coeff_ui(e,2,1);nmod_poly_mul(uni,uni,e);};
 for(int i=0;i<4;i++)if(i!=var){add(q[i]);add(-q[i]);sq(F(inv[q[i]])*F(inv[q[i]]));}
 int ct=0;
 for(int j=0;j<size;j++){
    int bound=bounds(L[j/28],R[j%28]).d;
    if(!tables.count(bound))tables[bound]=new Interp(bound+1,values);
    Interp *T=tables[bound];
    T->apply(f,A[j]); T->apply(g,D[j]);
    for(int b=1;b<=2;b++){
       assert(nmod_poly_evaluate_nmod(f,values[bound+b])==A[j][bound+b]);
       assert(nmod_poly_evaluate_nmod(g,values[bound+b])==D[j][bound+b]);
    }
    assert(f->length&&g->length);
    nmod_poly_gcd(e,f,g);
    if(e->length>1){
        simple(e);nmod_poly_gcd(g,e,uni); nmod_poly_div(e,e,g);
        maxextr=max(maxextr,int(e->length-1));
        if(e->length>1){
            if(argc>3){printf("pair %d %d ",j/28,j%28);nmod_poly_print(e);printf("\n");}
            nmod_poly_gcd(g,all,e); nmod_poly_div(e,e,g);nmod_poly_mul(all,all,e);ct++;
        }
    }
 }
 printf("%d %d samples %d residual pairs %d max %d total %ld ",ty,var,ns,ct,maxextr,all->length-1);
 nmod_poly_print(all);printf("\n");
 for(auto &x:tables)delete x.second;
 for(auto a:{f,g,e,all,uni})nmod_poly_clear(a);
}
