// 5 variables: slope s and four hyperbola parameters.
#include <flint/fmpz_mpoly.h>
#include <flint/fmpz_mpoly_factor.h>
#include <flint/nmod_poly.h>
#include <flint/nmod.h>
#include <array>
#include <vector>
#include <algorithm>
#include <map>
#include <cassert>
#include <iostream>
#include <string>
#ifdef NDEBUG
#error Assertions are required
#endif
using namespace std;
fmpz_mpoly_ctx_t ctx;
struct P{
 fmpz_mpoly_t p;
 P(long t=0){fmpz_mpoly_init(p,ctx);fmpz_mpoly_set_si(p,t,ctx);}
 ~P(){fmpz_mpoly_clear(p,ctx);}
 P(const P &x):P(){fmpz_mpoly_set(p,x.p,ctx);}
 P(P&&x) noexcept:P(){fmpz_mpoly_swap(p,x.p,ctx);}
 P& operator=(P x){fmpz_mpoly_swap(p,x.p,ctx);return *this;}
 bool zero()const{return fmpz_mpoly_is_zero(p,ctx);}
 long deg(int i=0)const{return fmpz_mpoly_degree_si(p,i,ctx);}
 long len()const{return fmpz_mpoly_length(p,ctx);}
 string fmt()const{const char* names[]={"s","a","b","c","d"};char *u=fmpz_mpoly_get_str_pretty(p,names,ctx);string s=u;flint_free(u);return s;}
};
P var(int i){P x;fmpz_mpoly_gen(x.p,i,ctx);return x;}
P operator+(const P&x,const P&y){P z;fmpz_mpoly_add(z.p,x.p,y.p,ctx);return z;}
P operator-(const P&x,const P&y){P z;fmpz_mpoly_sub(z.p,x.p,y.p,ctx);return z;}
P operator-(const P&x){return P()-x;}
P operator*(const P&x,const P&y){P z;fmpz_mpoly_mul(z.p,x.p,y.p,ctx);return z;}
P operator/(const P&x,const P&y){P z;assert(fmpz_mpoly_divides(z.p,x.p,y.p,ctx));return z;}
P prim(const P&x){P c;slong v=0;assert(fmpz_mpoly_content_vars(c.p,x.p,&v,1,ctx));return x/c;}
P gcdp(const P&x,const P&y){P z;assert(fmpz_mpoly_gcd(z.p,x.p,y.p,ctx));return z;}
struct Rat{P n,d;};
Rat red(P n,P d){assert(!d.zero());P g=gcdp(n,d);return {n/g,d/g};}
using Pt=array<P,2>;using Rpt=array<Rat,2>;
Pt operator-(const Pt&a,const Pt&b){return {a[0]-b[0],a[1]-b[1]};}
Pt operator+(const Pt&a,const Pt&b){return {a[0]+b[0],a[1]+b[1]};}
Pt operator*(const Pt&a,const P&b){return {a[0]*b,a[1]*b};}
Pt times(const Pt&a,const Pt&b){return {a[0]*b[0],a[1]*b[1]};}
P det(const Pt&a,const Pt&b){return a[0]*b[1]-a[1]*b[0];}
P mark(Pt a,Pt b,Pt c,Pt d){return det(times(c-a,c-b),times(d-a,d-b));}
using Tri=array<int,3>;using W=array<int,4>;
bool has(Tri t,int v){return find(t.begin(),t.end(),v)!=t.end();}
Pt A[6];Rpt U[8];Rat slope[8][8];
P at(W w,Pt x){auto a=[&](int i){return i==6?x:A[i];};return mark(a(w[0]),a(w[1]),a(w[2]),a(w[3]));}
void setup(Tri T,W w){
 auto a=A[T[0]],b=A[T[1]],c=A[T[2]],v=b-a,r=c-a;
 auto u=A[w[1]==6?w[2]:w[0]];P s=var(0);Pt dir{1+3*s,2+7*s};
 assert(at(w,u).zero());P f=at(w,u+dir),g=at(w,u-dir);
 P q=f+g,l=g-f;P h=gcdp(q,l);q=q/h;l=l/h;assert(q.deg()==2);
 Pt x=u*q+dir*l;
 for(int i:{0,1})U[6][i]=red(x[i],q);
 P D=det(v,r);Pt H,B,C,F;
 for(int i:{0,1}){
    int j=1-i;P L=v[i]*(a[i]+b[i]),M=r[i]*(a[i]+c[i]);
    H[i]=(1-2*i)*(L*r[j]-M*v[j]);B[i]=(1-2*i)*(L*r[i]-M*v[i]);
    C[i]=H[i]*a[i]-B[i]*a[j]-D*a[i]*a[i];
    F[i]=x[i]*(D*x[i]-q*H[i])+q*(B[i]*x[j]+C[i]*q);
 }
 for(int i:{0,1})U[7][i]=red((H[i]*q-D*x[i])*F[1-i]+q*B[1-i]*F[i],D*q*F[1-i]);
 for(int i=1;i<8;i++)for(int j=0;j<i;j++){
    auto diff=[&](int k){auto &m=U[i][k],&n=U[j][k];return red(m.n*n.d-n.n*m.d,m.d*n.d);};
    auto m=diff(0),n=diff(1);slope[i][j]=slope[j][i]=red(m.n*n.d,m.d*n.n);
 }
}
P eq(W w){
 auto [a,b,c,d]=w;
 auto &u=slope[a][c],&v=slope[b][c],&m=slope[a][d],&n=slope[b][d];
 return u.n*v.n*m.d*n.d-u.d*v.d*m.n*n.n;
}
constexpr ulong prime=1000003;
struct Uni{
 nmod_poly_t p;
 Uni(){nmod_poly_init(p,prime);}
 Uni(const Uni &x):Uni(){nmod_poly_set(p,x.p);}
 Uni(Uni&&x)noexcept:Uni(){nmod_poly_swap(p,x.p);}
 Uni& operator=(Uni x){nmod_poly_swap(p,x.p);return *this;}
 long deg()const{return nmod_poly_degree(p);}
 ~Uni(){nmod_poly_clear(p);}
};
Uni image(const P&x){
 nmod_t mod;nmod_init(&mod,prime);
 Uni r;slong v=0;ulong alpha[]={0,67,149,233};
 for(slong j=0;j<=x.deg();j++){
    ulong i=j;P c;fmpz_mpoly_get_coeff_vars_ui(c.p,x.p,&v,&i,1,ctx);
    nmod_poly_set_coeff_ui(r.p,i,fmpz_mpoly_evaluate_all_nmod(c.p,alpha,ctx,mod));
 }
 assert(r.deg()==x.deg());return r;
}
Uni ugcd(const Uni&x,const Uni&y){Uni r;nmod_poly_gcd(r.p,x.p,y.p);return r;}
long removed=0,checked=0,leftover=0;
void solve(Tri T,W w,int id){
 setup(T,w);
 for(int i:{1,2})assert(eq({6,7,T[0],T[i]}).zero());
 vector<P> bad;
 for(int i=6;i<8;i++)for(int j=0;j<2;j++){
    auto &x=U[i][j];bad.push_back(prim(x.d));
    for(int k=0;k<6;k++)bad.push_back(prim(x.n-x.d*A[k][j]));
 }
 for(int j:{0,1})bad.push_back(prim(U[6][j].n*U[7][j].d+U[6][j].d*U[7][j].n));
 for(int j:{0,1})bad.push_back(prim(U[6][j].n*U[7][j].d-U[6][j].d*U[7][j].n));
 vector<int> mn,uv;int e=-1,l=-1;
 for(int x:w)if(x<6){if(has(T,x))e=x;else mn.push_back(x);}
 for(int x:T)if(x!=e)uv.push_back(x);
 for(int i=0;i<6;i++)if(!has(T,i)&&i!=mn[0]&&i!=mn[1])l=i;
 assert(mn.size()==2&&uv.size()==2&&l>=0);
 int m=mn[0],n=mn[1];
 vector<P> fac;
 for(auto &b:bad)if(b.deg()>0){
   fmpz_mpoly_factor_t z;fmpz_mpoly_factor_init(z,ctx);assert(fmpz_mpoly_factor(z,b.p,ctx));assert(fmpz_mpoly_factor_matches(b.p,z,ctx));
   for(int j=0;j<fmpz_mpoly_factor_length(z,ctx);j++){
     P h;fmpz_mpoly_factor_get_base(h.p,z,j,ctx);
     if(h.deg()>0)fac.push_back(h);
   }
   fmpz_mpoly_factor_clear(z,ctx);
 }
 bad=fac;
 vector<Uni> badU;for(auto &b:bad)badU.push_back(image(b));
 vector<P> content;

 auto edge=[&](int a,int b,bool cross){
    vector<Uni> s;W all={a,b,6,7};
    for(int i:all)for(int j:all)if(i<j&&!(cross&&i==6&&j==7)){
      W y{i,j};int d=2;for(int z:all)if(z!=i&&z!=j)y[d++]=z;
      P f=eq(y);
      assert(!f.zero());
      slong t=0;P q;assert(fmpz_mpoly_content_vars(q.p,f.p,&t,1,ctx));content.push_back(q);
      f=f/q;
      Uni r=image(f);
      for(int k=0;k<(int)bad.size();k++)while(r.deg()>0&&ugcd(r,badU[k]).deg()>0){
          P q;if(!fmpz_mpoly_divides(q.p,f.p,bad[k].p,ctx))break;f=q;r=image(f);removed+=bad[k].deg();
      }
      s.push_back(r);
    }
    return s;
 };
 vector<Uni> cross,out;
 for(int i:uv)for(int j:mn)for(auto &f:edge(i,j,true))cross.push_back(f);
 for(int j:mn)for(auto &f:edge(l,j,true))out.push_back(f);
 int rem=0;
 vector<P> forbid{var(1),var(2),var(3)};
 for(int i=0;i<6;i++)for(int j=0;j<i;j++)forbid.push_back((A[i][0]-A[j][0])*(A[i][1]-A[j][1]));
 for(int i=0;i<6;i++)for(int j=0;j<i;j++)for(int k=0;k<j;k++)for(int h=0;h<k;h++){
    auto v=A[i]-A[h],r=A[j]-A[h],u=A[k]-A[h];
    forbid.push_back(v[0]*v[1]*det(r,u)-r[0]*r[1]*det(v,u)+u[0]*u[1]*det(v,r));
 }
 for(int i=0;i<20;i++)for(int j=10;j<30;j++){
   if(j<20&&(i>=10||i/5==j/5-2))continue;
   checked++;
   auto h=ugcd(cross[i],j<20?cross[j]:out[j-20]); if(h.deg()!=0){rem++;leftover++;if(rem<6)cerr<<"r3 "<<id<<" "<<i<<" "<<j<<" "<<h.deg()<<endl;}
   P g=gcdp(content[i],content[j]);
   for(auto &q:forbid){
     if(g.len()==1)break;
     if(q.zero())continue;
     for(;;){P v=gcdp(g,q);if(v.deg(1)+v.deg(2)+v.deg(3)<=0)break;g=g/v;}
   }
   if(g.len()!=1){if(rem<6)cerr<<"r2 "<<id<<" "<<i<<" "<<j<<" "<<g.fmt()<<endl;rem++;leftover++;}
 }
 cout<<id<<" "<<T[0]<<T[1]<<T[2]<<" ";for(int a:w)cout<<a;cout<<" left "<<rem<<" removed "<<removed<<endl;
}
int main(int argc,char**argv){
 fmpz_mpoly_ctx_init(ctx,4,ORD_LEX);
 {P k=var(1)*var(2)*var(3);
 for(int i=0;i<6;i++){
   P u=var(i/2+1)*(1-2*(i%2));A[i]={k*u+k/u,k*u-k/u};
   for(int j:{0,1})U[i][j]={A[i][j],1};
 }
 int id=0;
 for(Tri T:{Tri{0,1,2},Tri{0,2,4}})for(int i=0;i<6;i++)for(int j=0;j<6;j++)for(int a=0;a<j;a++){
   if(i==j||i==a||has(T,i)+has(T,j)+has(T,a)!=1)continue;
   auto run=[&](W w){
    W best={9,9,9,9};int pi[]={0,1,2,3,4,5};do{
      if((pi[0]^1)!=pi[1]||(pi[2]^1)!=pi[3]||(pi[4]^1)!=pi[5])continue;
      if(!has(T,pi[T[0]])||!has(T,pi[T[1]])||!has(T,pi[T[2]]))continue;
      W y=w;for(int &k:y)if(k<6)k=pi[k];
      if(y[0]<y[1]&&y[1]!=6)swap(y[0],y[1]);
      if(y[2]<y[3]&&y[3]!=6)swap(y[2],y[3]);
      best=min(best,y);
    }while(next_permutation(pi,pi+6));
    if(w==best&&(argc==1||id==atoi(argv[1])))solve(T,w,id);id++;
   };
   if((i^1)==j||(i^1)==a)run({i,6,j,a});
   if((j^1)!=a)run({j,a,i,6});
 }
 assert(id==65);if(argc==1)assert(checked==4250&&!leftover);cout<<"comparisons "<<checked<<" remaining "<<leftover<<endl;}
 fmpz_mpoly_ctx_clear(ctx);
}
