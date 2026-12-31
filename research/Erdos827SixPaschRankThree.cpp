// Rank-three obstruction for any six signed parameters in a Pasch class.
// Build with c++ -std=c++17 -O2 Erdos827SixPaschRankThree.cpp -o /tmp/E827PaschSix
#include <cassert>
#include <iostream>
#include <vector>
#include <algorithm>
#include <set>
#include <array>
using namespace std;
#undef assert
#define assert(x) do{if(!(x)){cerr<<"Failed "<<#x<<" at "<<__LINE__<<endl;exit(2);}}while(false)
using ll=long long;
#ifndef PRIME
#define PRIME 1103
#endif
constexpr int p=PRIME;
int md(ll a){a%=p;return a<0?a+p:a;}
int pw(int a,int k){int b=1;for(;k;k>>=1,a=md(ll(a)*a))if(k&1)b=md(ll(b)*a);return b;}
int iv(int a){assert(md(a));return pw(md(a),p-2);}
struct U:vector<int>{
  U(int a=0){if(md(a))push_back(md(a));}
  int d()const{return int(size())-1;}
  void norm(){while(size()&&!back())pop_back();}
  int a(int i)const{return i<0||i>d()?0:(*this)[i];}
  int operator()(int x)const{int y=0;for(int i=d();i>=0;i--)y=md(ll(x)*y+(*this)[i]);return y;}
};
U operator+(U a,const U&b){if(a.size()<b.size())a.resize(b.size());for(int i=0;i<=b.d();i++)a[i]=md(a[i]+b[i]);a.norm();return a;}
U operator-(U a,const U&b){if(a.size()<b.size())a.resize(b.size());for(int i=0;i<=b.d();i++)a[i]=md(a[i]-b[i]);a.norm();return a;}
U operator*(const U&a,const U&b){U c;if(!a.size()||!b.size())return c;c.resize(a.size()+b.size()-1);for(int i=0;i<=a.d();i++)if(a[i])for(int j=0;j<=b.d();j++)c[i+j]=md(c[i+j]+ll(a[i])*b[j]);c.norm();return c;}
const U T=[](){U a;a.push_back(0);a.push_back(1);return a;}();
U rem(U a,const U&b){assert(b.size());int j=iv(b.back());while(a.d()>=b.d()){int c=md(ll(j)*a.back()),h=a.d()-b.d();for(int i=0;i<=b.d();i++)a[i+h]=md(a[i+h]-ll(c)*b[i]);a.norm();}return a;}
U gcdU(U a,U b){while(b.size()){a=rem(a,b);swap(a,b);}return a;}
U drop(U a,int x){assert(a.size()&&a(x)==0);for(int i=a.d()-1;i>=0;--i)a[i]=md(a[i]+ll(a[i+1])*x);assert(!a[0]);a.erase(a.begin());return a;}
int resultant(U a,U b){
 int r=1;
 while(true){
   if(!a.size()||!b.size())return 0;
   if(!b.d())return md(ll(r)*pw(b.back(),a.d()));
   int m=a.d(),n=b.d();
   if((m*n)&1)r=md(-r);
   if(m>=n){a=rem(a,b);r=md(ll(r)*pw(b.back(),m-a.d()));}
   swap(a,b);
 }
}
struct B{
 int c[7][7]={}; B(int a=0){c[0][0]=md(a);}
 int d()const{int d=-1;for(int i=0;i<7;i++)for(int j=0;j+i<7;j++)if(c[i][j])d=max(d,i+j);return d;}
 U slice(int x,int slope)const{U z,m(1);for(int i=0;i<7;i++){U v;for(int j=0;j+i<7;j++)v.push_back(c[i][j]);v.norm();z=z+m*v;m=m*(x+slope*T);}return z;}
 U top()const{U z;int n=d();for(int j=0;j<=n;j++)z.push_back(c[n-j][j]);z.norm();return z;}
 int value(int x,int y)const{return slice(x,0)(y);}
 int deriv(int x,int y,bool second)const{int r=0;for(int i=0;i<=6;i++)for(int j=0;j+i<=6;j++){int n=second?j:i;if(n&&c[i][j])r=md(r+ll(c[i][j])*n*pw(x,i-!second)*pw(y,j-second));}return r;}
};
B operator+(B a,const B&b){for(int i=0;i<7;i++)for(int j=0;j+i<=6;j++)a.c[i][j]=md(a.c[i][j]+b.c[i][j]);return a;}
B operator-(B a,const B&b){for(int i=0;i<7;i++)for(int j=0;j+i<=6;j++)a.c[i][j]=md(a.c[i][j]-b.c[i][j]);return a;}
B operator*(const B&a,const B&b){B r;for(int i=0;i<7;i++)for(int j=0;j+i<=6;j++)if(a.c[i][j])for(int u=0;u<=6;u++)for(int v=0;v+u<=6;v++)if(b.c[u][v]){
  assert(i+j+u+v<=6);r.c[i+u][j+v]=md(r.c[i+u][j+v]+ll(a.c[i][j])*b.c[u][v]);
}return r;}
const B X=[](){B a;a.c[1][0]=1;return a;}(), Y=[](){B a;a.c[0][1]=1;return a;}();
struct P{int x=0,y=0;};
P H(int t){return {md(t),iv(t)};}
P operator+(P a,P b){return {md(a.x+b.x),md(a.y+b.y)};}
P operator-(P a,P b){return {md(a.x-b.x),md(a.y-b.y)};}
P operator*(int c,P a){return {md(ll(c)*a.x),md(ll(c)*a.y)};}
int det(P a,P b){return md(ll(a.x)*b.y-ll(a.y)*b.x);}
int dot(P a,P b){return md(ll(a.x)*b.x+ll(a.y)*b.y);}
int norm(P v){return dot(v,v);}
int len(P a,P b){return norm(a-b);}
int score(P a,P b,P d){return md(ll(len(a,b))*len(b,d)%p*len(d,a)%p*iv(pw(det(b-a,d-a),2)));}
B line(P a,P b){return B(b.x-a.x)*(Y-B(a.y))-B(b.y-a.y)*(X-B(a.x));}
B dist(P a){return (X-B(a.x))*(X-B(a.x))+(Y-B(a.y))*(Y-B(a.y));}
B conic(P a,P b,P d){
 P u=d-a,v=d-b;
 return B(md(ll(u.x)*v.y+ll(u.y)*v.x))*((X-B(a.x))*(X-B(b.x))-(Y-B(a.y))*(Y-B(b.y)))
     -B(md(ll(u.x)*v.x-ll(u.y)*v.y))*((X-B(a.x))*(Y-B(b.y))+(Y-B(a.y))*(X-B(b.x)));
}
B mirror(P a,P b,P d){
 P e=b-a,f=d-a, right={md(e.y),md(-e.x)};
 P w=iv(det(f,e))*(md(len(a,d))*right-md(len(a,b))*P{f.y,md(-f.x)});
 // w: vector 2*centre - 2a for circle through a,b,d
 assert(dot(e,w)==norm(e)&&dot(f,w)==norm(f));
 P s=2*e-w;
 return dist(a)-B(s.x)*(X-B(a.x))-B(s.y)*(Y-B(a.y));
}
bool zero,twozero;struct Row{
 int mask;
 vector<B> F;
};
Row row(vector<P> const&h,int mask){
 Row r;r.mask=mask;
 vector<P> w;for(int i=0;i<(int)h.size();i++)if(mask>>i&1)w.push_back(h[i]);
 assert(w.size()==4);set<int> scores;
 for(int i=0;i<4;i++)for(int j=i+1;j<4;j++){
 P a=w[i],b=w[j];vector<P> v;
 for(int k=0;k<4;k++)if(i!=k&&j!=k){
 P d=w[k];scores.insert(score(a,b,d));v.push_back(d);
 r.F.push_back(conic(a,b,d));r.F.push_back(mirror(a,b,d));
 }
 auto c=v[0],d=v[1];auto D=dist(a)*dist(b)*B(len(a,b)),L=line(a,b)*line(a,b);
 for(auto z:{a,b})r.F.push_back(D-B(score(z,c,d))*L);
 if(!i)r.F.push_back(D*line(c,d)*line(c,d)-dist(c)*dist(d)*B(len(c,d))*L);
 }
 assert(r.F.size()==39&&scores.size()==4);
 int total=0,hyper=0;for(auto &f:r.F){total+=f.d();if(f.d()==2&&rem(f.top(),T*T+1).size())hyper++;}assert(total==(twozero&&mask==60?113:114)&&hyper==12);
 return r;
}
vector<Row> make(vector<P> const&h){vector<Row> r;for(int i=1;i<(1<<(int)h.size());i++)if(__builtin_popcount(i)==4&&(!zero||i!=15)&&(!twozero||i!=51))r.push_back(row(h,i));return r;}
int binom(int a,int b){int q=1;for(int j=0;j<b;j++)q=q*(a-j)/(j+1);return q;}
U isotropic(B f){
 // X=t,Y=i*t+w, i^2=-1. Use norm to the prime field.
 for(int k=f.d();k>=0;k--){
 U a,b;
 for(int j=0;j<=f.d()-k;j++){
 int x=0,y=0;
 for(int l=0;l<=k;l++){
 int c=md(f.c[k-l][j+l]*binom(j+l,l));int &h=(l&1)?y:x;
 h=md(h+((l&2)?-c:c));}
 a.push_back(x);b.push_back(y);
 }
 a.norm();b.norm();U g=a*a+b*b;
 if(g.size()){assert(k==(f.d()==2?(rem(f.top(),T*T+1).size()?2:1):(f.d()==4?2:4)));assert(g.d()==2*(f.d()-k));return g;}
 }
 assert(false);return {};
}
template<class F> U rowsGcd(const vector<Row>&r,F phi){
 U g;for(auto &w:r){
 U t(1);
 for(auto &f:w.F){t=t*phi(f);if(!t.size())break;if(g.size())t=rem(t,g);}
 g=gcdU(g,t);if(!g.d())break;}
 return g;
}
bool infinity(const vector<Row>&r){
 U g=rowsGcd(r,[](const B&f){return f.top();});
 U iso=T*T+1;
 while(g.d()>0&&!rem(g,iso).size()){
 U h;while(g.size()){int d=g.d()-2;assert(d>=0);U t(g.back());t.insert(t.begin(),d,0);h=h+t;g=g-iso*t;}g=h;
 }
 if(g.d()!=0)return false;
 if(!any_of(r.begin(),r.end(),[](const Row&w){return all_of(w.F.begin(),w.F.end(),[](const B&f){return f.top().d()==f.d();});}))return false;
 return rowsGcd(r,[](const B&f){return isotropic(f);}).d()==0;
}
U noold(U g,vector<P> const&h,int c){
 if(g.size())for(auto a:h)for(int e:{1,-1}){int x=md(ll(e)*(a.x-c*a.y));while(!g(x))g=drop(g,x);}
 return g;
}
struct Fslice{
 int d;
 U F[37];
 Fslice(const B& f,int c):d(f.d()){
 for(int i=0;i<=6*d;i++){F[i]=f.slice(i,c);assert(d==F[i].d());}
 }
};
U pairres(const Fslice&f,const Fslice&g){
 int n=f.d*g.d;
 int a[37];for(int j=0;j<=n;j++)a[j]=resultant(f.F[j],g.F[j]);
 U z,b(1);
 for(int j=0;j<=n;j++){
   if(a[0])z=z+a[0]*b;
   for(int k=0;k<n-j;k++)a[k]=md(a[k+1]-a[k]);
   b=b*(T-j)*iv(j+1);
 }
 return z;
}
int shear(const vector<P>&h,const vector<Row>&r){
 for(int c=1;c<p;c++){
 bool ok=true;
 for(auto &w:r)for(auto &f:w.F)if(f.slice(0,c).d()!=f.d())ok=false;
 if(ok)return c;
 }return 0;
}
bool old(const vector<P>&h,const vector<Row>&r);
int verify(const vector<P>&h,const vector<Row>&r,bool (*oldCheck)(const vector<P>&,const vector<Row>&)=old){
 if(!infinity(r)){cerr<<"infinity";return -1;}
 if(!oldCheck(h,r))return -2;
 int c=shear(h,r);assert(c);
 vector<vector<Fslice>> a;
 for(auto&w:r){a.emplace_back();for(auto&f:w.F)a.back().emplace_back(f,c);}
 U G;
 for(int seed=0;seed<(int)r.size();seed++){
 U block(1);
 for(auto &f:a[seed]){
 U g;
 for(int k=(int)r.size()-1;k>=0;k--)if(k!=seed){
 U u(1);
 for(auto&b:a[k]){
   auto d=pairres(f,b);
   if(!d.size()){u=U();break;}
   u=u*d;if(g.size()){u=rem(u,g);if(!u.size())break;}
 }
 g=noold(gcdU(u,g),h,c);
 if(!g.d())break;
 }
 block=block*g;
 if(!block.size())break;
 }
 G=gcdU(G,block);
 if(!G.d())break;
 }
 if(G.d()!=0){cerr<<"proj "<<G.d()<<" ";return -3;}
 for(auto a:h)for(int sign:{1,-1}){
 int s=md(ll(sign)*(a.x-c*a.y));
 auto g=rowsGcd(r,[&](const B&f){return f.slice(s,c);});
 assert(g.size());
 for(auto b:h)for(int e:{1,-1})if(md(ll(e)*(b.x-c*b.y))==s)while(!g(md(e*b.y)))g=drop(g,md(e*b.y));
 if(g.d()!=0){cerr<<"fiber "<<g.d();return -4;}
 }
 return c;
}
bool old(const vector<P>&h,const vector<Row>&r){
 for(int k=0;k<6;k++)for(int s:{1,-1}){
 P e=s*h[k];vector<P> first;bool passed=false;
 for(auto &w:r)if(!(w.mask>>k&1)){
 vector<P> q;
 for(auto &f:w.F)if(!f.value(e.x,e.y))q.push_back({f.deriv(e.x,e.y,false),f.deriv(e.x,e.y,true)});
 if(!q.size()){passed=true;break;}
 if((zero && ((w.mask|(1<<k))&15)==15)||(twozero && ((w.mask|(1<<k))&51)==51)){
   if(s!=1 || q.size()!=6) continue;
 }else if(q.size()!=1) continue;
 if(!all_of(q.begin(),q.end(),[](P z){return norm(z);}))continue;
 if(first.empty())first=q;
 else{
 vector<P> keep;
 for(auto i:first)for(auto j:q)if(!det(i,j))keep.push_back(i);
 if(keep.empty()){passed=true;break;}first=keep;
 }
 }
 if(!passed){cerr<<" old="<<k<<","<<s;return false;}
 }return true;
}
void check(const array<int,6>& sample,int mode){
 zero=mode!=0;twozero=mode==3;
 int n=twozero?8:zero?16:32,sh=0;
 for(int q=0;q<n;q++){
 vector<P> h;
 for(int k=0;k<6;k++){
 int s=(q>>k)&1;
 if(zero&&k==3)s=__builtin_popcount(q&7)&1;
 if(zero&&k==4)s=twozero?(__builtin_popcount(q&3)&1):(q>>3)&1;
 int t=sample[k];h.push_back(H(s?-t:t));
 }
 for(int i=0;i<6;i++)for(int j=0;j<i;j++)assert(h[i].x!=h[j].x&&h[i].x+h[j].x!=p);
 auto R=[&](int i,int j,int k){return score(h[i],h[j],h[k]);};
 if(twozero){
  assert(md(ll(h[0].x)*h[1].x*h[2].x*h[3].x)==p-1);
  assert(md(ll(h[0].x)*h[1].x*h[4].x*h[5].x)==p-1);
  assert(R(0,2,3)==R(2,4,5));
 }else if(!zero){
  assert(R(0,2,4)==R(0,3,5)&&R(0,2,4)==R(1,2,3)&&R(0,2,4)==R(1,4,5));
 }else{
  assert(md(ll(h[0].x)*h[1].x*h[2].x*h[3].x)==p-1);
  assert(R(0,1,2)==R(3,4,5));
  assert(R(0,1,4)==(mode==1?R(0,2,5):R(2,4,5)));
 }
 auto x=make(h);assert((int)x.size()==(twozero?13:zero?14:15));
 int rc=verify(h,x);if(rc<=0)cerr<<"Failed mode="<<mode<<" signs="<<q<<" rc="<<rc<<endl;assert(rc==1);sh+=rc;
 }
 cout<<"Mode "<<mode<<": "<<sh<<" sign patterns, all projections, fibers, forbidden locations and infinity passed."<<endl;
}
#ifndef RANK_THREE_NO_MAIN
int main(){
 check({314,483,3,736,7,473},3);
 check({276,456,161,144,2,394},0);
 check({-1096,3,9,747,875,979},1);
 check({-4,3,9,623,441,1025},2);
}
#endif
