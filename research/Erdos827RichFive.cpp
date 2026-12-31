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
V b[7];
using Qu=array<int,4>;
int bit(int i){return 1<<i;}
int supp(Qu q){int t=0;for(int i:q)t|=bit(i);return t;}
K f(Qu q){return mark(b[q[0]],b[q[1]],b[q[2]],b[q[3]]);}
K sq(V a){return a.x*a.x+a.y*a.y;}
vector<Qu> tags(int i,int j,int k,int t){
 return {{i,j,k,t},{j,k,i,t},{k,i,j,t},{i,t,j,k},{j,t,k,i},{k,t,i,j}};
}
struct C{
 Qu q;K u;U v,w;int circle;
 C(Qu q):q(q){
  circle=q[1]==5;
  auto at=[&](int s,int t){b[5]={K(s+1729*t),K(t)};return f(q);};
  K a=at(0,0),l=(at(1,0)-at(-1,0))/2,c=at(1,0)-a-l,e=(at(0,1)-at(0,-1))/2;
  u=at(0,1)-a-e;assert(u!=0);
  K h=at(1,1)-a-l-c-e-u;
  w.resize(3);w[0]=a;w[1]=l;w[2]=c;w.norm();v.resize(2);v[0]=e;v[1]=h;v.norm();
 }
};
vector<C> curves;
string nm(Qu q){string s;for(int a:q)s+=char('0'+a);return s;}
void checkX(vector<int> L);
void testY(string id,vector<int> L);
string code(Qu q){if(q[0]>q[1])swap(q[0],q[1]);if(q[2]>q[3])swap(q[2],q[3]);return nm(q);}
string pairCode(Qu a,Qu b){
 string s="z";
 for(int m=0;m<8;m++){
  auto trans=[&](Qu q){for(int &i:q)if(i<4)i=i^((m>>(i/2))&1)^(m&4?2:0);return code(q);};
  auto x=trans(a),y=trans(b);s=min(s,min(x,y)+max(x,y));
 }
 return s;
}
set<string> all,used;
int tried=0,clearX=0;
map<int,int>counter;
int main(){
 for(int i=2;i*i<=P;i++)assert(P%i);
 for(int i=0;i<6;i++)Q*=P;
 for(d=2;d<P;d++)if(powK(K(d),(P-1)/2)!=1&&powK(K(d),(P-1)/3)!=1)break;
 assert(d==2&&P%6==1);
 int par[]={7,-7,11,-11,17};
 for(int i=0;i<5;i++) b[i]={par[i],inv(par[i])};
 for(int i=0;i<5;i++)for(int j=0;j<i;j++)for(int k=0;k<j;k++)for(auto q:tags(k,j,i,5)){
  if(q[1]==5){
   if(q[0]<4 && !(supp(q)&bit(q[0]^1)))continue;
  }else if(q[0]<4&&q[1]==(q[0]^1))continue;
  curves.emplace_back(q);
 }
 map<V,set<int>> rootsX;
 for(int i=0;i<curves.size();i++)for(int j=0;j<i;j++){
  auto &a=curves[i],&g=curves[j];if(supp(a.q)==supp(g.q))continue;
  tried++;string name=pairCode(a.q,g.q);all.insert(name);if(used.count(name))continue;
  U D=a.v*g.u-g.v*a.u,L=a.w*g.u-g.w*a.u;
  U R=L*L*a.u-a.v*L*D+a.w*D*D;
  assert(R.deg()>0);
  U y;y.resize(2);y[1]=1;U power=y;
  for(N n=Q/2;n;n>>=1){y=mod(y*y,R.monic());if(n&1)power=mod(power*y,R.monic());}
  U t;t.resize(2);t[1]=1;
  if(gcdU(power-t,R).deg()==0){cout<<"nonsplit "<<nm(a.q)<<' '<<nm(g.q)<<endl;continue;}
  used.insert(name);int len=0;auto r=roots(R);for(int h=0;h<r.size();h++){
   K s=r[h];assert(D.eval(s)!=0);
   K l=(K(0)-L.eval(s))/D.eval(s);V x{s+K(1729)*l,l};b[5]=x;assert(f(a.q)==0&&f(g.q)==0);
   if(x.x*x.y==1)continue;
   len++;assert(h==0||s!=r[h-1]);
   rootsX[x].insert(i);rootsX[x].insert(j);
  }
  cout<<"job "<<nm(a.q)<<" "<<nm(g.q)<<" "<<len<<endl;
 }
 assert(all==used&&all.size()==111&&tried==793);cout<<"raw "<<tried<<" orbits "<<used.size()<<endl;
 map<int,int> hist;
 for(auto &[x,labels]:rootsX){
  b[5]=x;
  hist[labels.size()]++;
  if(labels.size()>2){cout<<"multi ";for(int l:labels)cout<<nm(curves[l].q)<<' ';cout<<endl;}
  checkX(vector<int>(labels.begin(),labels.end()));
 }
 assert(clearX==228);for(auto [a,c]:counter)cout<<"budget "<<a<<" "<<c<<endl;
 for(auto [a,c]:hist)cout<<"n "<<a<<" "<<c<<endl;
}
void checkX(vector<int> L){
 if(L.size()>2){assert(sq(b[5]-b[0])==0);for(auto j:L)for(auto k:L)if(j<k)cout<<"invalid "<<nm(curves[j].q)<<nm(curves[k].q)<<" iso 0"<<endl;return;}
 string id=nm(curves[L[0]].q)+nm(curves[L[1]].q);
 for(int i=0;i<5;i++){
  if(sq(b[i]-b[5])==0){cout<<"invalid "<<id<<" iso "<<i<<endl;return;}
  for(int j=0;j<i;j++){
    assert(det(b[i]-b[5],b[j]-b[5])!=0);
    for(int k=0;k<j;k++){
     if(det((b[i]-b[k])*(b[j]-b[5]),(b[j]-b[k])*(b[i]-b[5]))==0){cout<<"invalid "<<id<<" cyc "<<i<<j<<k<<endl;return;}
    }
  }
 }
 int t=0;
 for(int i=0;i<5;i++)for(int j=0;j<i;j++)for(int k=0;k<j;k++)for(auto q:tags(k,j,i,5))if(f(q)==0)t++;
 assert(t==2);
 cout<<"ok "<<id<<endl;testY(id,L);
}

U var(){U T;T.resize(2);T[1]=1;return T;}
U expand(K a,K h,K g){U z;z.resize(3);z[0]=a;z[1]=h;z[2]=g;z.norm();return z;}
struct Poly{U x,y;};
Poly prod(const Poly&a,const Poly&b){return {a.x*b.x-a.y*b.y,a.x*b.y+a.y*b.x};}
void testY(string id,vector<int> L){
 clearX++;
 int allcnt=0,seeds=0;vector<pair<int,int>> costs;vector<int> bad;
 auto known=[&](Qu q){
   if(!(supp(q)&bit(5))){
    bool v=q[0]<4 && (q[0]^1)==q[1];
    assert(v==(f(q)==0));return v;
   }
   return code(q)==code(curves[L[0]].q)||code(q)==code(curves[L[1]].q);
 };
 for(int i=0;i<5;i++)for(int j=0;j<i;j++)for(auto seed:tags(j,i,5,6)){
  int p=seed[3]==6?seed[2]:seed[3];V P0=b[p];
  auto fn=[&](V t){b[6]=P0+t;return f(seed);};
  auto co=[&](V t){K a=fn(t),c=fn({K(0)-t.x,K(0)-t.y});return pair<K,K>{(a+c)/2,(a-c)/2};};
  auto [aa,m]=co({1,0});auto [cc,n]=co({0,1});K bb=fn({1,1})-aa-cc-m-n;
  if(aa*n*n-bb*n*m+cc*m*m==0||n==0){bad.push_back(bit(i)|bit(j));cout<<"deg "<<id<<" "<<nm(seed)<<endl;continue;}
  bool ban=false;for(int k=0;k<6;k++)if(!(supp(seed)&bit(k))){
    auto q=seed;for(int &l:q)if(l==6)l=k;
    if(known(q)&&seed[1]==6)ban=true;
  }
  if(ban)continue;
  U A=expand(aa,bb,cc),Z=expand(m,n,0),T=var();
  Poly rel[6];vector<pair<int,K>>dropList;
  for(int t=0;t<6;t++){
    auto v=P0-b[t];rel[t]={A*v.x-Z,A*v.y-T*Z};
    if(t==p)dropList.push_back({p,(K(0)-m)/n});
    else if([&](){if(supp(seed)&bit(t))return true;auto q=seed;for(int &k:q)if(k==6)k=t;return known(q);}()){
     if(t==seed[0]&&seed[1]==6)continue;
     assert(v.x!=0);
     dropList.push_back({t,v.y/v.x});
    }
  }
  for(auto [k,t]:dropList){assert(A.eval(t)!=0);for(auto [l,w]:dropList)assert(k==l||w!=t);}
  auto get=[&](int a,int h)->Poly{
    if(a==6)return rel[h];
    if(h==6)return {U()-rel[a].x,U()-rel[a].y};
    auto t=b[a]-b[h];return {U(t.x),U(t.y)};
  };
  auto eqn=[&](Qu q){
    auto [a,h,c,e]=q;
    auto [r,s]=prod(get(c,a),get(c,h));auto [t,u]=prod(get(e,a),get(e,h));
    U R=r*u-s*t;
    if(!R.size())return R;
    if(seed[1]==6&&q[1]==6){
     assert(R.deg()>=2);
     for(int i=R.deg();i>=2;i--)R[i-2]=R[i-2]-R[i];
     assert(R[0]==0&&R[1]==0);R.erase(R.begin(),R.begin()+2);
    }
    for(auto [k,x]:dropList){
      auto z=q;for(int &l:z)if(l==6)l=k;
      if((supp(q)&bit(k))?(h!=6||a!=k):known(z)){
        R=drop(R,x);
      }
    }
    return R;
  };
  vector<U>rem; bool first=true,inf=true;
  for(int a=0;a<5;a++)for(int h=0;h<a;h++)for(int c=0;c<h;c++){
   if(!first&&rem.empty()&&!inf)break;
   if(marks(b[a],b[h],b[c],b[5]))continue;
   int mask=bit(a)+bit(h)+bit(c);
   if((mask&bit(i))&&(mask&bit(j)))continue;
   bool zero=false,atInf=false;vector<U>row;
   for(int e:{a,h,c,5}){
    if(zero)break;
    int w[3],l=0;for(int t:{a,h,c,5})if(t!=e)w[l++]=t;
    for(auto q:tags(w[0],w[1],w[2],6)){
     if(e==5){
      if(q[1]==6&&q[0]<4&&!(mask&bit(q[0]^1)))continue;
      if(q[1]!=6&&q[0]<4&&q[1]==(q[0]^1))continue;
     }
     auto E=eqn(q);if(E.empty()){zero=true;break;}
     b[6]={P0.x*cc,P0.y*cc-n};
     auto diff=[&](int v,int w)->V{if(v==6)return b[6]-V{b[w].x*cc,b[w].y*cc};if(w==6)return V{b[v].x*cc,b[v].y*cc}-b[6];return b[v]-b[w];};
     auto m=[&](int w){return diff(w,q[0])*diff(w,q[1]);};
     if(inf&&det(m(q[2]),m(q[3]))==0)atInf=true;
     if(E.deg()>0)row.push_back(E);
    }
   }
   if(zero)continue;
   inf=inf&&atInf;
   if(first){rem=row;first=false;continue;}
   vector<U>next;
   for(auto z:rem){
    z=z.monic();U g(K(1));for(auto &v:row){g=mod(g*v,z);if(!g.size())break;}
    g=gcdU(z,g);
    if(g.deg()>0)next.push_back(g);
   }
   rem=std::move(next);
  }
  assert(!inf&&!first);
  int r=0,old=0;for(auto &u:rem){r+=u.deg();for(auto [k,t]:dropList)if(u.eval(t)==0)old++;}
  if(r){costs.push_back({bit(i)|bit(j),r});allcnt+=r;seeds++;cout<<"remain "<<id<<" "<<nm(seed)<<" "<<r<<" "<<old<<endl;}
 }
 counter[allcnt]++;
 if(bad.size())assert(bad.size()==1&&allcnt==0);
 if(allcnt>=12){
   assert(allcnt==13);
   // Exactly two mixed edges must miss both triples marked by X, and be disjoint.
   int cap=0;
   for(auto [e,r]:costs){
    auto eligible=[&](int a){for(auto k:L)if((supp(curves[k].q)&a)==a)return false;return true;};
    if(!eligible(e))continue;
    for(auto [g,v]:costs)if(!(g&e)&&eligible(g))cap+=min(r,v);
   }
   assert(cap/2<=2);
 }
 if(allcnt)cout<<"total "<<id<<" "<<seeds<<" "<<allcnt<<endl;
}

