// Rank four, a generic quadruple and two extra circle points. C++20.
#include <flint/nmod_poly.h>
#include <flint/nmod_poly_factor.h>
#include <algorithm>
#include <bit>
#include <vector>
#include <map>
#include <set>
#include <array>
#include <random>
#include <iostream>
#include <fstream>
#include <string>
#include <cassert>
#include <numeric>
#include <sstream>
#include <utility>
#include <tuple>
using namespace std;
#ifdef ERDOS827_ALT
constexpr int p=1000039;
#else
constexpr int p=1000003;
#endif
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
F result(P f,int m,P g,int n){
   if(!m)return f.a[0].pow(n);
   if(!n)return g.a[0].pow(m);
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
int pop(int u){return popcount(unsigned(u));}
int take(int &u){assert(u);int a=countr_zero(unsigned(u));u&=u-1;return a;}
struct Point {F z,w;};
F norm(Point a,Point b){return (a.z-b.z)*(a.w-b.w);}
Point W[4];
F rad(int r){
 auto a=W[take(r)],b=W[take(r)],c=W[take(r)];
 F d=(a.z-b.z)*(c.w-b.w)-(a.w-b.w)*(c.z-b.z);
 return -norm(a,b)*norm(b,c)*norm(c,a)/(d*d);
}
struct Arc{int chord;F z,w,r;};
Arc arc(int u,int v,int s){
 int r=u&15, chord=r;
 F h=rad(v);
 Point a=W[take(r)],b=W[take(r)];
 F d=F(1)-F(4)*h/norm(a,b);
 F g=d.pow((p+1)/4);
 if(!(d.v&&(g*g).v==d.v))return {};
 if(s)g=-g;
 return {chord,(a.z+b.z+(a.z-b.z)*g)/2,(a.w+b.w-(a.w-b.w)*g)/2,h};
}
void setup(){
 static_assert(p%4==3);
 for(int j=2;j*j<=p;j++)assert(p%j);
 inv[1]=1;for(int i=2;i<p;i++)inv[i]=p-(1LL*(p/i)*inv[p%i])%p;
#ifdef ERDOS827_ALT
 W[0]={292840,680989}; W[1]={823165,351367};
 W[2]={667460,153247}; W[3]={518123,85905};
#else
 W[0]={373997,588646}; W[1]={150378,479946};
 W[2]={312788,928095}; W[3]={484152,936198};
#endif
 for(int i=0;i<4;i++)for(int j=0;j<i;j++){
   assert(norm(W[i],W[j]).v);
   for(int k=0;k<4;k++)assert(arc((1<<i)|(1<<j),15^(1<<k),0).chord);
 }
 for(auto a:W)cerr<<a.z.v<<","<<a.w.v<<" ";cerr<<"\n";
}
struct Poly{
 F c[9][9];
 int m,n;
 Poly(F a=0):m(0),n(0){c[0][0]=a;}
 Poly operator+(const Poly& b)const{
    Poly u=*this;u.m=max(m,b.m);u.n=max(n,b.n);
    for(int i=0;i<=b.m;i++)for(int j=0;j<=b.n;j++)u.c[i][j]=c[i][j]+b.c[i][j];
    return u;
 }
 Poly operator-(const Poly& b)const{
    Poly u=*this;u.m=max(m,b.m);u.n=max(n,b.n);
    for(int i=0;i<=b.m;i++)for(int j=0;j<=b.n;j++)u.c[i][j]=c[i][j]-b.c[i][j];
    return u;
 }
 Poly operator*(const Poly& b)const{
    Poly u;u.m=m+b.m; u.n=n+b.n;
    assert(u.m<=8&&u.n<=8);
    for(int i=0;i<=m;i++)for(int j=0;j<=n;j++)if(c[i][j].v)
    for(int k=0;k<=b.m;k++)for(int h=0;h<=b.n;h++)u.c[i+k][j+h]=u.c[i+k][j+h]+c[i][j]*b.c[k][h];
    return u;
 }
 void reduce(F x){
    assert(m>0);
    for(int j=0;j<=n;++j){
        F r=c[m][j];c[m][j]=0;
        for(int i=m-1;i>=0;i--){F t=c[i][j]+r*x;c[i][j]=r;r=t;}
        assert(!r.v);
    }
    m--;
 }
 void flip(){
    for(int i=0;i<=8;++i)for(int j=0;j<i;j++)swap(c[i][j],c[j][i]);swap(m,n);
 }
 P value(F x)const{
    P a;
    for(int j=0;j<=n;j++)for(int i=m;i>=0;i--)a.a[j]=a.a[j]*x+c[i][j];
    return a;
 }
 bool zero()const{for(int i=0;i<=m;i++)for(int j=0;j<=n;j++)if(c[i][j].v)return false;return true;}
};
struct Table {
 Poly z[6],w[6],d[6],Z[6][6],V[6][6],N[64],D[64];
 Arc X,Y;
 Table(Arc x,Arc y):X(x),Y(y){
    for(int i=0;i<6;i++){
      if(i<4){z[i]=W[i].z;w[i]=W[i].w;d[i]=F(1);}
      else{
        Arc q=i==4?x:y;
        Poly u;u.m=i==4;u.n=i==5;u.c[u.m][u.n]=1;
        z[i]=Poly(q.z)+u;w[i]=Poly(q.r)+u*Poly(q.w);d[i]=u;
      }
    }
    for(int i=0;i<6;i++)for(int j=0;j<6;j++)if(i!=j){
        Z[i][j]=z[i]-z[j];V[i][j]=w[i]*d[j]-w[j]*d[i];
    }
    for(int r=0;r<64;r++)if(pop(r)==3){
        int a=r,i=take(a),j=take(a),k=take(a);
        auto A=Z[i][j]*V[k][j]*d[i]-Z[k][j]*V[i][j]*d[k];
        N[r]=Z[i][j]*V[i][j]*Z[j][k]*V[j][k]*Z[k][i]*V[k][i];D[r]=A*A;
    }
 }
 Poly eq(int a,int b)const{
    int E=a&b;
    bool mark=pop(E)==2;
    Poly U;
    if(mark){
       int r=E,t=a^b,i=take(r),j=take(r),l=take(t),k=take(t);
       U=Z[i][k]*Z[i][l]*V[j][k]*V[j][l]*d[i]*d[i]-Z[j][k]*Z[j][l]*V[i][k]*V[i][l]*d[j]*d[j];
    }else U=N[a]*D[b]-N[b]*D[a];
    for(int h=4;h<=5;h++){
      Arc q=h==4?X:Y;
      int r=q.chord,g=1<<h;
      while(r){
        int i=take(r),u=1<<i;
        int k=mark?!!(((a|b)&u)&&(E&(u|g))):2*(!!((a&u)&&(a&g))+!!((b&u)&&(b&g)));
        for(int j=0;j<k;j++)U.reduce(W[i].z-q.z);
      }
      U.flip();
    }
    return U;
 }
};
struct H{
 nmod_poly_t u;
 H(){nmod_poly_init(u,p);}
 H(const H&v):H(){nmod_poly_set(u,v.u);}
 H& operator=(const H&v){nmod_poly_set(u,v.u);return *this;}
 ~H(){nmod_poly_clear(u);}
 int deg()const{return nmod_poly_degree(u);}
 void meet(const H& v){nmod_poly_gcd(u,u,v.u);}
 void add(int i,F v){nmod_poly_set_coeff_ui(u,i,v.v);}
 void erase(F a){
    if(deg()<1)return;
    H q;q.add(0,-a);q.add(1,1);
    while(deg()>=1&&!nmod_poly_evaluate_nmod(u,a.v))nmod_poly_div(u,u,q.u);
 }
 void remove(const H& v){
    if(v.deg()<=0)return;
    H q;
    while(deg()>0){nmod_poly_gcd(q.u,u,v.u);if(q.deg()<=0)return;nmod_poly_div(u,u,q.u);}
 }
 void show()const{nmod_poly_print(u);}
};
struct RR{H g;int n;};
RR elim(const Poly&a,const Poly&b){
 int n=a.n*b.m+a.m*b.n;
 assert(n<=128);
 RR r;r.n=n;
 if(a.zero()||b.zero())return r;
 if(!a.n&&!b.n)return r;
 unsigned long x[131],y[131];
 for(int k=0;k<=n+1;k++){
   x[k]=k+25;
   y[k]=result(a.value(x[k]),a.n,b.value(x[k]),b.n).v;
 }
 nmod_poly_interpolate_nmod_vec(r.g.u,x,y,n+1);
 assert(nmod_poly_evaluate_nmod(r.g.u,x[n+1])==y[n+1]);
 return r;
}
using Key=pair<int,int>;
struct Pat{int m,id,index;vector<Key> edges;};
vector<Pat> inputs(bool mirror){
 ifstream f(mirror?"Erdos827SixMirror.txt":"Erdos827SixPairs.txt");vector<Pat> all;
 int m,id;
 while(f>>m>>id){Pat a={m,id,int(all.size()+1)};
   for(int k=0;k<6-m;k++){int i,j;f>>i>>j;assert(f);a.edges.push_back({i,j});}
   all.push_back(a);
 }
 assert(all.size()==(mirror?4739:14440));return all;
}
map<string,int> total;
// Arithmetic in F_p[i] for quadratic residual factors.
struct K {
 F x,y;
 K(F x=0,F y=0):x(x),y(y){}
 K(int n):x(n),y(0){}
 K operator+(K b)const{return {x+b.x,y+b.y};}
 K operator-(K b)const{return {x-b.x,y-b.y};}
 K operator-()const{return {-x,-y};}
 K operator*(K b)const{return {x*b.x-y*b.y,x*b.y+y*b.x};}
 K operator/(K b)const{
    F d=b.x*b.x+b.y*b.y; assert(d.v);
    return {(x*b.x+y*b.y)/d,(y*b.x-x*b.y)/d};
 }
 bool zero()const{return !x.v&&!y.v;}
 bool operator==(K b)const{return (*this-b).zero();}
};
ostream&operator<<(ostream&s,K z){return s<<z.x.v<<"+"<<z.y.v<<"i";}
using V=vector<K>;
void trim(V&v){while(v.size()&&v.back().zero())v.pop_back();}
V gcdv(V a,V b){
 trim(a);trim(b);
 while(!b.empty()){
   while(a.size()>=b.size()){
      K q=a.back()/b.back();
      for(int i=0;i<b.size();i++)a[a.size()-b.size()+i]=a[a.size()-b.size()+i]-b[i]*q;
      trim(a);
   } a.swap(b);
 }
 if(!a.empty()){K k=a.back();for(K&x:a)x=x/k;}
 return a;
}
struct Root{
 K s;bool inf=false;
};
bool roots(H g,vector<Root>& R){
 if(g.deg()==0)return true;
 if(g.deg()<0)return false;
 nmod_poly_factor_t z;nmod_poly_factor_init(z);nmod_poly_factor(z,g.u);
 bool ok=true;
 for(int i=0;i<z->num;i++){
   auto f=z->p+i;int n=nmod_poly_degree(f);
   assert(f->coeffs[n]==1);
   F a=f->coeffs[0],b=f->coeffs[1];
   if(n==1)R.push_back({-a});
   else if(n==2){
      F h=-b/2,r=(h*h-a).pow((p+1)/4);
      assert((r*r+h*h-a).v==0);
      R.push_back({K(h,r)});R.push_back({K(h,-r)});
   }else ok=false;
 }
 nmod_poly_factor_clear(z);return ok;
}
V at(const Poly& h,Root a){
 V out(h.n+1);
 for(int j=0;j<=h.n;j++){
    out[j]=K(h.c[h.m][j]);
    if(!a.inf)for(int i=h.m-1;i>=0;i--)out[j]=out[j]*a.s+K(h.c[i][j]);
 }
 return out;
}
char kind(Root s,const Arc& x){
 if(s.inf)return 'I';
 if(s.s.zero())return 'O';
 for(int r=x.chord;r;){int i=take(r);if(s.s==K(W[i].z-x.z))return '0'+i;}
 return 'G';
}
// SPECIAL
int choose(int n,int k){
 int v=1;for(int i=0;i<k;i++)v=v*(n-i)/(i+1);return v;
}
struct Taylor{
 K c[9][9];
 Taylor(const Poly& f,Root a,Root b){
   K d[9][9]={};
   for(int i=0;i<=f.m;i++)for(int j=0;j<=f.n;j++){
     K u=f.c[a.inf?f.m-i:i][b.inf?f.n-j:j];
     for(int h=i;h>=0;h--){d[h][j]=d[h][j]+K(choose(i,h))*u;u=u*a.s;}
   }
   for(int i=0;i<=f.m;i++)for(int j=0;j<=f.n;j++){
      K u=d[i][j];for(int h=j;h>=0;h--){c[i][h]=c[i][h]+K(choose(j,h))*u;u=u*b.s;}
   }
 }
 V init(int n){
   V v(n+1);
   for(int i=0;i<=8;i++)for(int j=0;j<=8;j++)if(i+j<=n){
      if(i+j<n)assert(c[i][j].zero());
      else v[j]=c[i][j];
   }
   return v;
 }
 V second(int n,K l,int k){
   array<array<K,18>,18> a{};
   for(int i=0;i<=8;i++)for(int j=0;j<=8;j++)if(i+j>=n && i+j<=n+k){
     K u=c[i][j];
     for(int t=j;t>=0;t--){
       a[i+j-n][t]=a[i+j-n][t]+u*K(choose(j,t));u=u*l;
     }
   }
   V v(k+1);
   for(int i=0;i<=k;i++)for(int j=0;j<=k-i;j++)
      if(i+j==k)v[j]=a[i][j];else assert(a[i][j].zero());
   return v;
 }
};
struct Meet{
 V g;bool inf=true;
 void step(V v){inf&=v.back().zero();g=gcdv(g,v);}
 bool live(){return inf||g.size()!=1;}
 bool only(K l)const{
    if(inf||g.size()<=1)return false;
    V q=g;while(q.size()>1){
      for(int i=q.size()-1;i>0;i--)q[i-1]=q[i-1]+q[i]*l;
      if(!q[0].zero())return false;
      q.erase(q.begin());
    }
    return true;
 }
};
struct PairCheck {
 Table t;map<Key,Poly> forms;map<pair<Key,Key>,RR> cache;
 PairCheck(Arc x,Arc y):t(x,y){}
 Poly& get(Key a){
   if(!forms.count(a))forms[a]=t.eq(a.first,a.second);
   return forms.at(a);
 }
 RR& combine(Key a,Key b){
   if(b<a)swap(a,b);
   if(!cache.count({a,b}))cache[{a,b}]=elim(get(a),get(b));
   return cache.at({a,b});
 }
// TAN
 bool tangent(const Pat&sp,Root r,Root u,string kind){
    bool pole=kind=="II"||kind=="OO";
    int n1[6]={0,1,2,3,4,5},n2[6]={0,1,2,3,4,5};
    if(kind=="CC"){n1[5]=n2[5]=4;
       // intersection of the two circles should be transverse
       assert(!(K(t.X.r)*u.s*u.s==K(t.Y.r)*r.s*r.s));
    }else if(kind[0]=='G'){
       if(kind!="GGZz_z"&&kind!="GGWw_w")return true;
       bool z=kind=="GGZz_z";
       for(int i=0;i<4;i++){
         if(z&&r.s==K(W[i].z-t.X.z)&&u.s==K(W[i].z-t.Y.z))n1[4]=n1[5]=i;
         if(!z&&r.s*K(W[i].w-t.X.w)==K(t.X.r)&&u.s*K(W[i].w-t.Y.w)==K(t.Y.r))n2[4]=n2[5]=i;
       }
       if(n1[4]==4&&n2[4]==4)return true;
    }else if(!pole){
       if(kind[0]<'0'||kind[0]>'3'||kind[1]<'0'||kind[1]>'3')return true;
       n1[4]=n2[4]=kind[0]-'0';n1[5]=n2[5]=kind[1]-'0';
    }
    auto Z=[&](int i,int j){return int(n1[i]==n1[j]);};
    auto V=[&](int i,int j){return int(n2[i]==n2[j]);};
    auto h=[&](int i,int j){return Z(i,j)+V(i,j);};
    auto tri=[&](int a){
       int i=take(a),j=take(a),k=take(a),m=0,n=0,mask=0;
       for(int x=0;x<3;x++){
          n+=h(i,j);m=max(m,min(Z(i,j)+V(i,k),V(i,j)+Z(i,k)));
          if(n1[i]==n2[i])mask|=1<<n1[i];
          swap(i,j);swap(j,k);
       }
       return array<int,3>{n,2*m,mask};
    };
    Meet one,two;
    K lam=kind=="II"?K(1):K(t.Y.r/t.X.r);
    for(int e=2;e<sp.edges.size();e++){
       auto [a,b]=sp.edges[e];
       int c=a&b,mark=pop(c)==2,n=0,k=0;
       if(pole){
          if((a&48)==48||(b&48)==48){
             n=mark&&(c&48)==48?2:1;k=n==1;
          }
       }else{
          if(mark){
             int l=c,both=a^b,i=take(l),j=take(l),p1=take(both),p2=take(both);
             n=min(Z(i,p1)+Z(i,p2)+V(j,p1)+V(j,p2),V(i,p1)+V(i,p2)+Z(j,p1)+Z(j,p2));
             if(h(i,j)==2)n=max(n,1);
          }else{
             auto [x,d,m]=tri(a);auto [y,f,q]=tri(b);
             n=min(x+f,y+d);
             if(m==q&&pop(m)==3)n=max(n,1);
          }
          for(int i:{4,5})if(n1[i]==n2[i]&&n1[i]<4){
             int g=1<<i,v=1<<n1[i];
             n-=mark?!!(((a|b)&v)&&(c&(v|g))):2*(!!((a&v)&&(a&g))+!!((b&v)&&(b&g)));
          }
       }
       assert(n>=0);
       Taylor z(get({a,b}),r,u);
       one.step(z.init(n));
       if(pole)two.step(z.second(n,lam,k));
    }
    return one.live()&&(!pole||!one.only(lam)||two.live());
 }

 string verify(const Pat& spec){
    H g;bool inf=true;
    for(int i=2;i<spec.edges.size();i++)for(int j=2;j<i;j++){
       auto&r=combine(spec.edges[i],spec.edges[j]);inf&=r.g.deg()<r.n;
       g.meet(r.g);
       if(!inf&&g.deg()==0)return "OK";
    }
    if(g.deg()<0)return "ALL";
    vector<Root> rootsS;
    if(inf)rootsS.push_back({K(0),true});
    if(!roots(g,rootsS))return "ext";
    set<string> reasons;
    for(auto a:rootsS)inspect(spec,a,reasons);
    string ret;for(auto x:reasons)ret+=x+".";return ret.empty()?"OK":ret;
 }
 void inspect(const Pat& spec,Root a,set<string>&res){
    {
      V v;bool yinf=true;
      for(int k=2;k<spec.edges.size();k++){
        auto u=at(get(spec.edges[k]),a);yinf&=u.back().zero();
        v=gcdv(v,u);
      }
      char sx=kind(a,t.X);
      auto note=[&](Root b){
         char sy=kind(b,t.Y);
         string str={sx,sy};
         if(str=="GG"&&a.s+K(t.X.z)==b.s+K(t.Y.z)&&K(t.X.w)+K(t.X.r)/a.s==K(t.Y.w)+K(t.Y.r)/b.s)str="CC";
         if(str=="GG"){ for(int i=0;i<4;i++){ if(a.s==K(W[i].z-t.X.z))str+="Z"; if(a.s*K(W[i].w-t.X.w)==K(t.X.r))str+="W"; if(b.s==K(W[i].z-t.Y.z))str+="z"; if(b.s*K(W[i].w-t.Y.w)==K(t.Y.r))str+="w";} if(a.s+K(t.X.z)==b.s+K(t.Y.z))str+="_z"; if(K(t.X.w)+K(t.X.r)/a.s==K(t.Y.w)+K(t.Y.r)/b.s)str+="_w";}
         if(tangent(spec,a,b,str))res.insert(str);
      };
      if(yinf)note({K(0),true});
      if(!v.size()){res.insert("free");return;}
      auto scan=[&](K h){
        while(v.size()>1){
           V q=v;
           for(int k=q.size()-1;k>0;k--)q[k-1]=q[k-1]+q[k]*h;
           if(!q[0].zero())break;
           note({h});
           v=V(q.begin()+1,q.end());
        }
      };
      scan(K(0));if(!a.inf)scan(a.s+K(t.X.z-t.Y.z));
      for(int i=0;i<4;i++)scan(K(W[i].z-t.Y.z));
      if(v.size()>1){
         if(v.size()==2){
            note({-v[0]});
         }else res.insert(string(1,sx)+"?");
      }
    }
 }
};
#ifndef ERDOS827_SIX_LIBRARY
int main(int argc,char**argv){bool mirror=argc>1;
 setup();map<array<int,5>,vector<Pat>> groups;
 for(auto &x:inputs(mirror)){
   auto [a,b]=x.edges[0];auto [c,d]=x.edges[1];
   for(int k=0;k<4;k++)if(mirror||a!=c-16||b!=d||k==1||k==2)groups[{a,b,c,d,k}].push_back(x);
 }
 cerr<<groups.size()<<" groups\n";
 for(auto&[key,list]:groups){
    auto [a,b,c,d,k]=key;
    if(mirror){
       int u=d&~c;assert(pop(u)==1);int l=take(u);
       auto passes=[&](int s){auto aY=arc(c,d,s);assert(aY.chord);return norm({aY.z,aY.w},W[l]).v==aY.r.v;};
       assert(passes(0)!=passes(1));if(passes(k>>1))continue;
    }
    PairCheck q(arc(a,b,k&1),arc(c,d,k>>1));
    for(auto &x:list){
       auto status=q.verify(x);
       total[to_string(x.m)+status]++;
       if(status!="OK")cout<<x.index<<" "<<k<<" "<<status<<"\n";
    }
 }
 for(auto [s,n]:total)cerr<<s<<" "<<n<<"\n";
}
#endif
