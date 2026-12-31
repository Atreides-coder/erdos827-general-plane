// Compile with c++ -std=c++20 -O2, no external packages.
#include <array>
#include <vector>
#include <map>
#include <algorithm>
#include <set>
#include <iostream>
#include <tuple>
#include <random>
#include <cstdint>
#include <cassert>
using namespace std;
#ifdef NDEBUG
#error keep checks
#endif
using ll=long long;
using N=__uint128_t;
const int P=1000003;
int d;
N Q=1;
int md(ll x){x%=P;return x<0?x+P:x;}
struct K{
 array<int,6>a={};
 K(ll x=0){a[0]=md(x);}
 bool operator==(K b)const{return a==b.a;}
 bool operator!=(K b)const{return a!=b.a;}
 bool operator<(K b)const{return a<b.a;}
};
K operator+(K x,K y){for(int i=0;i<6;i++)x.a[i]=md(x.a[i]+y.a[i]);return x;}
K operator-(K x,K y){for(int i=0;i<6;i++)x.a[i]=md(x.a[i]-y.a[i]);return x;}
K operator*(K x,K y){
 ll t[12]={};for(int j=0;j<6;j++)if(x.a[j])for(int i=0;i<6;i++)t[i+j]+=ll(x.a[j])*y.a[i];
 K z;for(int j=0;j<6;j++)z.a[j]=md(t[j]+md(t[j+6])*ll(d));return z;
}
K powK(K x,N n){K y=1;for(;n;n>>=1,x=x*x)if(n&1)y=y*x;return y;}
K inv(K x){assert(x!=0);auto y=powK(x,Q-2);assert(x*y==1);return y;}
K operator/(K x,K y){return x*inv(y);}
struct U:vector<K>{
 U(K a=0){if(a!=0)push_back(a);}
 void norm(){while(size()&&back()==0)pop_back();}
 int deg()const{return int(size())-1;}
 K eval(K x)const{K v;for(int j=deg();j>=0;j--)v=v*x+at(j);return v;}
 U monic()const{U a=*this;auto z=inv(back());for(auto &x:a)x=x*z;return a;}
};
U operator+(U a,const U&b){if(b.size()>a.size())a.resize(b.size());for(int i=0;i<=b.deg();i++)a[i]=a[i]+b[i];a.norm();return a;}
U operator-(U a,const U&b){if(b.size()>a.size())a.resize(b.size());for(int i=0;i<=b.deg();i++)a[i]=a[i]-b[i];a.norm();return a;}
U operator*(const U&a,const U&b){U t;if(!a.size()||!b.size())return t;t.resize(a.size()+b.size()-1);
 for(int i=0;i<=a.deg();i++)for(int j=0;j<=b.deg();j++)t[i+j]=t[i+j]+a[i]*b[j];t.norm();return t;}
U mod(U a,const U&b){
 assert(b.back()==1);
 while(a.deg()>=b.deg()){
  auto c=a.back();int h=a.deg()-b.deg();
  for(int j=0;j<=b.deg();j++)a[j+h]=a[j+h]-c*b[j];
  a.norm();
 }
 return a;
}
U gcdU(U f,U g){while(g.size()){g=g.monic();f=mod(f,g);swap(f,g);}return f.monic();}
U drop(U a,K x){assert(a.deg()>=1&&a.eval(x)==0);for(int i=a.deg()-1;i>=0;i--)a[i]=a[i]+x*a[i+1];assert(a[0]==0);a.erase(a.begin());return a;}
mt19937 gen(3567);
K root(const U&f){
 if(f.deg()==1)return (K(0)-f[0])/f[1];
 for(int t=0;t<60;t++){
  U x(K(1)),y; y.resize(f.deg());for(K &v:y)for(int &a:v.a)a=gen()%P;y.norm();
  for(N n=(Q-1)/2;n;n>>=1,y=mod(y*y,f))if(n&1)x=mod(x*y,f);
  U g=gcdU(f,x-U(K(1)));
  if(g.deg()>0&&g.deg()<f.deg())return root(g);
 }
 cerr<<"could not split degree "<<f.deg()<<endl;abort();
}
vector<K> roots(U f){vector<K> a;f=f.monic();
 while(f.deg()>0){K x=root(f);do{a.push_back(x);f=drop(f,x);}while(f.deg()>0&&f.eval(x)==0);}
 return a;
}
struct V{K x,y;bool operator==(V q)const{return x==q.x&&y==q.y;}bool operator<(V q)const{return tie(x,y)<tie(q.x,q.y);}};
V operator+(V a,V b){return {a.x+b.x,a.y+b.y};}
V operator-(V a,V b){return {a.x-b.x,a.y-b.y};}
V operator*(V a,V b){return {a.x*b.x-a.y*b.y,a.x*b.y+a.y*b.x};}
K det(V a,V b){return a.x*b.y-a.y*b.x;}
K mark(V a,V b,V u,V v){return det((u-a)*(u-b),(v-a)*(v-b));}
int marks(V a,V b,V u,V v){
 return (mark(a,b,u,v)==0)+2*(mark(a,u,b,v)==0)+4*(mark(a,v,b,u)==0)+8*(mark(b,u,a,v)==0)+16*(mark(b,v,a,u)==0)+32*(mark(u,v,a,b)==0);
}
V turn(int t){return {K(1-t*t)/K(1+t*t),K(2*t)/K(1+t*t)};}
V B[4];
struct C{
 int skip,miss,kind;
 K F(V x)const{
  V a=B[(skip+1)%4],b=B[(skip+2)%4],c=B[(skip+3)%4];
  for(int i=0;i<miss;i++){swap(a,b);swap(b,c);}
  return kind?mark(a,b,c,x):mark(c,x,a,b);
 }
 K u;U v,w;
 void setup(){
  auto at=[this](int s,int t){return F({K(s+1729*t),K(t)});};
  K a=at(0,0),b=(at(1,0)-at(-1,0))/2,c=at(1,0)-a-b,e=(at(0,1)-at(0,-1))/2;
  u=at(0,1)-a-e;assert(u!=0);
  K h=at(1,1)-a-b-c-e-u;
  w.resize(3);w[0]=a;w[1]=b;w[2]=c;w.norm();v.resize(2);v[0]=e;v[1]=h;v.norm();
 }
};
vector<C> curves;
int main(){
 for(int i=2;i*i<=P;i++)assert(P%i);
 for(int i=0;i<6;i++)Q*=P;
 for(d=2;d<P;d++)if(powK(K(d),(P-1)/2)!=1&&powK(K(d),(P-1)/3)!=1)break;
 assert(d==2&&P%6==1);
 V a=turn(2),b=turn(7); B[0]=a+turn(13);B[1]=b+turn(18);B[2]={0,0};B[3]=a+b;
 assert(marks(B[0],B[1],B[2],B[3])==1);
 auto norm=[](V u){return u.x*u.x+u.y*u.y;};
 assert(norm(B[0]-B[2])!=norm(B[1]-B[2]));
 for(int i=0;i<4;i++)for(int k=0;k<2;k++)for(int j=0;j<3;j++){
  C f{i,j,k};f.setup();curves.push_back(f);
 }
 map<V,vector<pair<int,int>>> loc;
 int n=0,old=0;
 for(int i=0;i<24;i++)for(int j=0;j<i;j++){
  C f=curves[i],g=curves[j];if(f.skip==g.skip)continue;
  set<int> ban={1,6,16,21};if(ban.count(i)||ban.count(j))continue;
  U D=f.v*g.u-g.v*f.u,L=f.w*g.u-g.w*f.u;
  U R=L*L*f.u-f.v*L*D+f.w*D*D;
  assert(R.deg()==((f.kind||g.kind)?4:2));
  vector<K> rr=roots(R);
  for(int l=0;l<(int)rr.size();l++){
   auto s=rr[l];
   bool mult=l&&s==rr[l-1];
   if(mult)assert(l==1||s!=rr[l-2]);
   assert(D.eval(s)!=0);
   K t=(K(0)-L.eval(s))/D.eval(s);V x{s+K(1729)*t,t};assert(f.F(x)==0&&g.F(x)==0);
   ++n;
   int m=find(B,B+4,x)-B;
   if(mult)assert((j==14&&i==19&&m==1)||(j==12&&i==20&&m==0));
   if(m!=4){
     for(int c:{i,j}){
       int skip=c/6;
       int a=(skip+1+c%3)%4, b=(skip+1+(c+1)%3)%4,k=(skip+1+(c+2)%3)%4;
       if(m==skip){if(c%6<3)assert((1<<k)+(1<<m)==3);else assert((1<<a)+(1<<b)==3);}
       else assert(c%6>=3||m!=k);
     }
     old++;continue;
   }
   loc[x].push_back({j,i});
  }
 }
 assert(n==526&&old==210&&loc.size()==312);
 cout<<"roots "<<n<<" old "<<old<<" nonold "<<loc.size()<<endl;

 using Label=pair<int,int>;
 set<Label> single={{4,15},{9,17},{17,22},{15,23},{4,23},{5,10},{9,22},{3,11}},
  sameAxis={{10,15},{11,23},{3,22},{5,17},{4,9}},
  twice={{5,19},{9,20},{17,23},{5,11},{3,14},{13,22},{3,10},{15,22},{17,18},{5,23},{4,19},{11,12},{15,18},{10,20},{4,14},{9,12},{13,23},{10,22},{3,15},{11,17}};
 vector<V> pos;vector<Label> typ;vector<int>M;
 for(auto&[x,l]:loc){
   if(l.size()>1){
    assert(l.size()==3);
    if(x==B[0]+B[1]-B[2]){for(auto [j,i]:l)assert((j==2||j==7)&&(i==7||i==18));}
    else {assert(x==B[0]+B[1]-B[3]);for(auto [j,i]:l)assert((j==0||j==8)&&(i==8||i==13));}
    continue;
   }
   if(single.count(l[0])||sameAxis.count(l[0]))continue;
   int m=0;for(auto f:curves)if(f.F(x)==0)m|=1<<f.skip;
   assert(__builtin_popcount(m)==2);
   assert(m==((1<<(l[0].first/6))|(1<<(l[0].second/6))));
   assert(curves[16].F(x)!=0);
   pos.push_back(x);M.push_back(m);typ.push_back(l[0]);
 }
 const int N=pos.size();assert(N==284);
 auto orth=[&](V a,V b,V c){auto u=a-c,v=b-c;V w{v.y-u.y,u.x-v.x};K l=(u.x*v.x+u.y*v.y)/det(u,v);return c+V{w.x*l,w.y*l};};
 vector<int> orthout[2];for(int j=0;j<2;j++){
  V z=orth(B[0],B[1],B[2+j]);
  assert(marks(B[0],B[1],B[2+j],z)==63);
  map<int,int> tmp;
  for(int i=0;i<N;i++){
    int mask=M[i]|12;
    for(int a=0;a<4;a++)for(int b=0;b<a;b++)if(marks(B[a],B[b],z,pos[i]))mask|=15^(1<<a)^(1<<b);
    if(mask==15){tmp[M[i]]++;orthout[j].push_back(i);}
  }
  for(auto [a,b]:tmp)cout<<"orth "<<j<<" "<<a<<" "<<b<<endl;
 }
 {
  V z=orth(B[0],B[1],B[2]),l=orth(B[2],B[3],z);
  V s[]={B[2],B[3],z,l};int ct=0;
  assert(curves[16].F(l)==0&&marks(B[2],B[3],z,l)==63);
  for(int i=0;i<N;i++)if(M[i]==3){
   bool ok=true;
   for(int j=0;j<2;j++)for(int m=0;m<4;m++){
    V a=s[(m+1)%4],b=s[(m+2)%4],c=s[(m+3)%4],x=pos[i];
    if(!marks(a,b,c,x)&&!marks(B[j],a,b,x)&&!marks(B[j],a,c,x)&&!marks(B[j],b,c,x))ok=false;
   }
   if(ok)ct++;
  }
  assert(ct==0);cout<<"doubleOrth "<<ct<<endl;
 }
 auto full=[](V a,V b,V c,V d,V e){
   V t[]={a,b,c,d,e};
   auto sq=[](V u){return u.x*u.x+u.y*u.y;};
   auto eq=[&](V p,V q,V r,V s,V v){
    auto A=det(q-p,r-p),C=det(s-p,v-p);
    return sq(q-p)*sq(r-p)*sq(q-r)*C*C==sq(s-p)*sq(v-p)*sq(s-v)*A*A;
   };
   for(int a=0;a<5;a++){
    V p=t[a],q=t[(a+1)%5],r=t[(a+2)%5],s=t[(a+3)%5],v=t[(a+4)%5];
    if(eq(p,q,r,s,v)||eq(p,q,s,r,v)||eq(p,q,v,s,r))return true;
   }
   return false;
 };
 vector<vector<int>> h(N,vector<int>(N));
 int ko=0,tr=0,third=0,lazy=0,h33=0;map<pair<int,int>,int> mm;
 for(int i=0;i<N;i++)for(int j=0;j<i;j++){
  if(typ[i]==typ[j]&&twice.count(typ[i]))continue;
  bool same=false;for(int s:{typ[i].first,typ[i].second})if(s%6<3&&(s==typ[j].first||s==typ[j].second))same=true;
  if(same)continue;
  int mix=M[i]|M[j];
  for(int a=0;a<4;a++)for(int b=0;b<a;b++)if(marks(B[a],B[b],pos[i],pos[j]))mix|=15^(1<<a)^(1<<b);
  int ok=1;
  for(int t=0;t<4;t++)if(!(mix&(1<<t))){
    if(!full(B[(t+1)%4],B[(t+2)%4],B[(t+3)%4],pos[i],pos[j])){ok=0;break;}
  }
  if(!ok)continue;
  // Check the original equation labels, not coincidences after reduction.
  if(M[i]==3 && M[j]==3){
   auto a=typ[i],b=typ[j];
   if(b<a)swap(a,b);
   assert(a==Label(0,7) && b==Label(2,8));
   ++h33;
  }
  ko++;if(mix!=15)lazy++;else mm[minmax(M[i],M[j])]++;
  h[i][j]=h[j][i]=mix+16;
 }
 assert((mm[{3,3}]==0));
 assert(h33==4);
 cout<<"mixed mask 3+3: "<<h33<<" edges, all with labels (0,7) (2,8)"<<endl;
 for(int w:{0,1}){
  V z=orth(B[0],B[1],B[2+w]);int ct=0;
  for(int i:orthout[w])for(int j:orthout[w])if(i<j&&h[i][j]==31){
   bool ok=true;for(int a=0;a<4;a++)for(int b=0;b<a;b++)if(!marks(B[a],B[b],z,pos[i])&&!marks(B[a],B[b],z,pos[j])&&!marks(B[a],B[b],pos[i],pos[j])&&!marks(B[a],z,pos[i],pos[j])&&!marks(B[b],z,pos[i],pos[j]))ok=false;
   if(ok){ct++;assert((M[i]&M[j]&(8>>w))!=0);}
  }assert(ct==18);cout<<"orthPairs "<<ct<<endl;
 }
 auto good=[&](int i,int j,int k){
  for(int a=0;a<4;a++)for(int b=0;b<a;b++){
   if(marks(B[a],B[b],pos[i],pos[j])||marks(B[a],B[b],pos[i],pos[k])||marks(B[a],B[b],pos[j],pos[k]))continue;
   if(!marks(B[a],pos[i],pos[j],pos[k])&&!marks(B[b],pos[i],pos[j],pos[k])&&!full(B[a],B[b],pos[i],pos[j],pos[k]))return false;
  }return true;
 };
 cout<<"vertices "<<N<<" compatible "<<ko<<" full needed "<<lazy<<endl;
 for(int i=0;i<N;i++)for(int j=0;j<i;j++)if(h[i][j])for(int k=0;k<j;k++)if(h[i][k]&&h[j][k]){
  tr++;if(!good(i,j,k))continue;
  ++third;
 }
 cout<<"triangles "<<tr<<" survivors "<<third<<endl;
 assert(!third&&ko==8958&&lazy==1130&&tr==17640);
 // Functions on H, one parameter T for point 4. Point 5 completes an orthocentric system.
 struct R{U x,y,w;};
 auto fixed=[](V v){return R{U(v.x),U(v.y),U(K(1))};};
 C con=curves[16];
 auto coeff=[&](K t){
   V dir={1,t};
   return pair<K,K>{(con.F(B[0]+dir)+con.F(B[0]-dir))/2,(con.F(B[0]+dir)-con.F(B[0]-dir))/2};
 };
 auto [a0,b0]=coeff(0);auto [ap,bp]=coeff(1);auto [am,bm]=coeff(-1);
 U T;T.resize(2);T[1]=1;
 K a1=(ap-am)/2,a2=(ap+am)/2-a0,b1=bp-b0;
 auto H=[&](U n,U d){
   U A=d*d*a0+n*d*a1+n*n*a2,L=d*b0+n*b1;
   return R{A*B[0].x-L*d,A*B[0].y-L*n,A};
 };
 auto one=U(K(1));auto F=H(T,one);
 auto prime=B[2]-B[3];auto g=F.x*prime.x+F.y*prime.y;
 assert(g.size()==3);
 K uu=g[2]*a1-g[1]*a2,vv=g[2]*a0-g[0]*a2,ww=g[1]*a0-g[0]*a1;
 assert(uu*ww!=vv*vv);
 auto G=H(U()-T*vv-U(ww),T*uu+U(vv));
 vector<R> ps;for(V b:B)ps.push_back(fixed(b));ps.push_back(F);ps.push_back(G);
 auto dxy=[&](int i,int j){
  auto a=ps[i],b=ps[j];return pair<U,U>{a.x*b.w-b.x*a.w,a.y*b.w-b.y*a.w};
 };
 auto pp=[&](int a,int b,int x){
   auto [u,v]=dxy(x,a);auto [s,t]=dxy(x,b);
   return pair<U,U>{u*s-v*t,u*t+v*s};
 };
 auto eqn=[&](int a,int b,int i,int j){auto [u,v]=pp(a,b,i);auto [s,t]=pp(a,b,j);return u*t-v*s;};
 vector<K> oldt;
 for(int i=0;i<4;i++){
   K t=i==0?(K(0)-b0)/b1:(B[i].y-B[0].y)/(B[i].x-B[0].x);
   assert(F.w.eval(t)!=0&&F.x.eval(t)==B[i].x*F.w.eval(t)&&F.y.eval(t)==B[i].y*F.w.eval(t));
   oldt.push_back(t);assert(uu*t+vv!=0);oldt.push_back((K(0)-vv*t-ww)/(uu*t+vv));
 }
 assert(set<K>(oldt.begin(),oldt.end()).size()==8);
 map<array<int,4>,int> surv;
 for(int k=0;k<N;k++){
   if(M[k]==3)continue;
   ps.resize(6);ps.push_back(fixed(pos[k]));
   vector<vector<U>> rows;
   int inf=1;
   for(int p=0;p<=1;p++)for(int miss=2;miss<=5;miss++){
    vector<int>A={p};for(int j=2;j<=5;j++)if(j!=miss)A.push_back(j);
    vector<U>row;bool zero=false,atInf=false;
    for(int l=0;l<4;l++){
     int e[4]={6,A[(l+1)%4],A[(l+2)%4],A[(l+3)%4]};
     int degree=4*((e[1]>=4)+(e[2]>=4)+(e[3]>=4));
     for(int j=0;j<4;j++)for(int i=0;i<j;i++){
      int z[2],n=0;for(int t=0;t<4;t++)if(t!=i&&t!=j)z[n++]=e[t];
      auto R=eqn(e[i],e[j],z[0],z[1]);
      if(R.deg()<degree)atInf=true;
      if(R.deg()>0){
       for(int ii=0;ii<4;ii++)for(int jj=0;jj<=1;jj++){
        int count=0;for(int x=0;x<4;x++)if(e[x]==ii||e[x]==4+jj)count++;
        if(count==2 && !((e[i]==ii&&e[j]==4+jj)||(e[j]==ii&&e[i]==4+jj))){
          if(R.eval(oldt[2*ii+jj])!=0)cerr<<"skip "<<ii<<","<<jj<<" e "<<e[i]<<" "<<e[j]<<" "<<z[0]<<" "<<z[1]<<endl;
          R=drop(R,oldt[2*ii+jj]);
        }
       }
      }
      if(R.deg()<0)zero=true;
      if(R.deg()>0)row.push_back(R);
     }
    }
    if(!atInf)inf=0;
    if(!zero)rows.push_back(row);
   }
   int oldct=0,other=0;
   assert(!rows.empty()&&!inf);
   auto first=rows[0];
   for(auto &f:first){
    U rem=f.monic();
    for(int j=1;j<(int)rows.size()&&rem.deg()>0;j++){
     U r(K(1));
     for(auto &z:rows[j]){
       r=mod(r*mod(z,rem),rem);if(!r.size())break;
     }
     rem=gcdU(rem,r);
    }
    if(rem.deg()==0)continue;
    for(auto t:oldt)if(rem.eval(t)==0){oldct++;do{rem=drop(rem,t);}while(rem.eval(t)==0);}
    other+=rem.deg();
   }
   assert(oldct==0&&other==0);surv[{M[k],inf,oldct,other}]++;
 }
 for(auto &[a,n]:surv)cout<<"H "<<a[0]<<" inf="<<a[1]<<" old="<<a[2]<<" other="<<a[3]<<" n="<<n<<endl;
}
