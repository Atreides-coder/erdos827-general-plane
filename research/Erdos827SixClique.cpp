// Include the checked marked-four specialization, down to its candidate list.
#include "attachment-prefix.h"
 return pos;
}
struct PolyPt{U x,y;};
PolyPt operator*(PolyPt a,PolyPt b){return {a.x*b.x-a.y*b.y,a.x*b.y+a.y*b.x};}
PolyPt operator+(PolyPt a,PolyPt b){return {a.x+b.x,a.y+b.y};}
PolyPt operator-(PolyPt a,PolyPt b){return {a.x-b.x,a.y-b.y};}
PolyPt mul(V v,U c){return {c*v.x,c*v.y};}
U cross(PolyPt a, PolyPt b){return a.x*b.y-a.y*b.x;}
U divexact(U a,U b){
 K k=inv(b.back());U g; if(a.deg()>=b.deg())g.resize(a.deg()-b.deg()+1);
 while(a.deg()>=b.deg()){
  K z=a.back()*k; int n=a.deg()-b.deg();g[n]=z;
  for(int i=0;i<=b.deg();++i)a[i+n]=a[i+n]-z*b[i];a.norm();
 }assert(a.empty());return g;
}
K dot(V a,V b){return a.x*b.x+a.y*b.y;}
V scale(V v,K c){return {v.x*c,v.y*c};}
struct Screen{
 V p[8]; // 0,1,2 original triangle. 6,7 exterior. p[i]+sg[i]*motion
 int sg[8]={};U q;PolyPt motion;bool tran;
 int nfixed;vector<pair<K,array<int,8>>> special;
 void init(bool tr){
  tran=tr;nfixed=tr?3:4;
  V a=p[0],b=p[1],c=p[2];U one(K(1)),t;t.resize(2);t[1]=1;
  PolyPt dir{one,t};V base;
  if(tr){
   // s through a+b, a+c,b+c.
   base=a+b;V u=c-b,v=c-a;K l=det(u,v);assert(l!=0);
   V w{(dot(u,u)*v.y-dot(v,v)*u.y)/l,(dot(v,v)*u.x-dot(u,u)*v.x)/l};
   q=one+t*t;U z=U(w.x)+t*w.y;
   motion=mul(base,q)+PolyPt{z,z*t};
   for(int i=0;i<3;i++){p[i+3]=V{}-p[i];sg[i+3]=1;}
  }else{
   // m through a,b,c,a+b-c with fixed center.
   base=a; p[3]=a+b-c;V v=(c-a)*(c-b);
   q=cross(dir*dir,mul(v,one));U z=cross(mul(b-a,one)*dir,mul(v,one));
   motion=mul(a,q)+PolyPt{z,z*t};p[4]={};p[5]=a+b;sg[4]=1;sg[5]=-1;
  }
  assert(q.deg()==2);
  // Special parameters at which moving anchors become fixed anchors.
  for(int k=0;k<(tr?3:4);k++){
   V x=tr?(a+b+c-p[k]):p[k]; V r=x-base;
   if(r==V{}){ // tangent
    if(tr){ V u=c-b,v=c-a;r={dot(v,v)*u.x-dot(u,u)*v.x,dot(v,v)*u.y-dot(u,u)*v.y}; }
    else {V v=(c-a)*(c-b);V g=b-a;r={det(V{0,1}*g,v),K(0)-det(g,v)};}
   }
   assert(r.x!=0); K h=r.y/r.x;assert(q.eval(h)!=0);
   assert(motion.x.eval(h)==x.x*q.eval(h)&&motion.y.eval(h)==x.y*q.eval(h));
   array<int,8> sub;for(int i=0;i<8;i++)sub[i]=i;
   for(int i=nfixed;i<6;i++)for(int j=0;j<nfixed;j++)if(p[i]+scale(x,sg[i])==p[j]) sub[i]=j;
   if(tr){for(int i=0;i<3;i++)assert(sub[i+3]==(i==k?i+3:3-i-k));}
   else assert(sub[4]==k&&sub[5]==(k^1));
   special.push_back({h,sub});
  }
 }
 PolyPt diff(int i,int j){if(sg[i]==sg[j])return mul(p[i]-p[j],U(K(1)));
   return mul(p[i]-p[j],q)+PolyPt{motion.x*K(sg[i]-sg[j]),motion.y*K(sg[i]-sg[j])};}
 U test(int i,int j,int a,int b,bool &inf){
   U f=cross(diff(a,i)*diff(a,j),diff(b,i)*diff(b,j));
   int n=(sg[a]!=sg[i])+(sg[a]!=sg[j])+(sg[b]!=sg[i])+(sg[b]!=sg[j]);
   int nm=!!sg[a]+!!sg[b]+!!sg[i]+!!sg[j];
   int cancel=tran?(nm==2?n/2:!!(sg[i]||sg[j])):(nm==2&&n==4);
   for(int k=0;k<cancel;k++)f=divexact(f,q);
   int deg=2*(n-cancel);assert(f.deg()<=deg);inf|=f.deg()<deg;
   if(f.empty())return f;
   for(auto &[h,s]:special){
    int u=s[a],v=s[b],m=s[i],l=s[j];
    if(u==v||m==u||m==v||l==u||l==v)f=drop(f,h);
    else if(m!=l&&(u<3||u>=6)&&(v<3||v>=6)&&(m<3||m>=6)&&(l<3||l>=6)&&mark(p[m],p[l],p[u],p[v])==0)f=drop(f,h);
   }
   return f;
 }
 struct Edge{int a,b;vector<U> f;};vector<Edge> edges;
 int bit[6][6];vector<int> triangles;
 bool possible(int mask){
   int holes=0;for(int z:triangles)if(!(z&mask)&&++holes>2)return false;
   return true;
 }
 int matching=0,mirror=0;
 bool search(U f,int mask,int j){
    if(possible(mask)&&j==15){
      if(tran){
       assert(mask==25095&&f.deg()==1);
       // Recheck the full reduced support at this root, including skipped edges.
       K t=K(0)-f[0]/f[1];assert(q.eval(t)!=0);
       V x{motion.x.eval(t)/q.eval(t),motion.y.eval(t)/q.eval(t)};
       V w[8];for(int i=0;i<8;i++)w[i]=p[i]+scale(x,sg[i]);
       int m=0;
       for(int i=0;i<6;i++)for(int j=0;j<i;j++)if(marks(w[i],w[j],w[6],w[7]))m|=bit[i][j];
       assert(m==mask);
       for(auto &it:special)assert(it.first!=t);
       V a=w[0]-w[7],b=w[1]-w[7],c=w[3]-w[7];
       assert(det(a,b)*dot(c,c)+det(b,c)*dot(a,a)+det(c,a)*dot(b,b)!=0);
       a=w[4]-w[7];assert(det(a,b)*dot(c,c)+det(b,c)*dot(a,a)+det(c,a)*dot(b,b)!=0);
       assert(marks(w[1],w[0],w[6],w[7])==8);
       assert(marks(w[4],w[3],w[6],w[7])==2);
       assert(mark(w[0],w[3],w[1],w[7])==0);
       assert(mark(w[0],w[3],w[1],w[2])==0);
       V h=(w[1]-w[0])*(w[1]-w[3]);
       assert(det(h,(w[0]-w[3])*(w[0]-w[3]))!=0);
       for(int i=0;i<8;i++)for(int j=0;j<i;j++)for(int k=0;k<j;k++)
         assert(det(w[i]-w[k],w[j]-w[k])!=0);
       bool inf=false;
       U r=test(4,6,3,7,inf);assert(r.deg()>0&&r.eval(t)==0&&drop(r,t).eval(t)!=0);
       U v=test(0,3,1,7,inf);assert(v.deg()>0&&v.eval(t)==0&&drop(v,t).eval(t)!=0);
       ++mirror;return false;
      }else{
       assert(f.deg()==1);
       int v4=f.eval(special[3].first)==0?4:5,v5=9-v4;
       assert(f.eval(special[v4==4?3:2].first)==0);
       for(int i=0;i<2;i++){
         int v=marks(p[2],p[i],p[6],p[7]);assert(v==2||v==4);
         assert(marks(p[3],p[i],p[6],p[7])==v);
         assert(!(mask&bit[v5][i]));
       }
       int m=mask&~(bit[3][0]|bit[3][1]|bit[v4][0]|bit[v4][1]);
       assert(marks(p[3],p[2],p[6],p[7])==32);
       assert(!possible(m&~bit[v5][3])&&!possible(m&~bit[v5][v4]));
       assert(!possible(m&~bit[2][3]&~bit[2][v4]));
       ++matching;return false;
      }
    }
    if(j==15||!possible(mask|(32768-(1<<j))))return false;
    if(!(mask>>j&1))for(auto &g:edges[j].f){
       U r=gcdU(f,g);if(r.deg()<=0)continue;
       if(search(r,mask|1<<j,j+1))return true;
       if(r.deg()==f.deg())return false;
       f=divexact(f,r);
    }
    return search(f,mask,j+1);
 }
 int check(){
   int always=0,infty=0;
   for(int i=0;i<6;i++)for(int j=0;j<i;j++){
     int z=bit[i][j]=bit[j][i]=1<<edges.size();Edge e{i,j,{}};
     if(i<nfixed){
      int m=marks(p[i],p[j],p[6],p[7]);
      if(i==3&&j<2&&(m==2||m==4)&&marks(p[2],p[j],p[6],p[7])==m)m=0;
      if(m)always|=z;
     }
     else{
      bool inf=false;int s[]={i,j,6,7};
      for(int l=0;l<4;l++)for(int m=0;m<l;m++){
       int h=0,k=3;while(h==l||h==m)h++;while(k==l||k==m)k--;
       U f=test(s[l],s[m],s[h],s[k],inf);
       if(f.empty())always|=z;
       else if(f.deg()>0)e.f.push_back(f.monic());
      }
      if(inf)infty|=z;
     }
     edges.push_back(e);
   }
   for(int i=0;i<6;i++)for(int j=0;j<i;j++)for(int k=0;k<j;k++)triangles.push_back(bit[i][j]|bit[i][k]|bit[j][k]);
   if(possible(always))return 1;
   if(possible(always|infty))return 2;
   for(int i=0;i<15;i++)if(!(always>>i&1))for(U f:edges[i].f){
     if(search(f,always|1<<i,i+1))return 3;
   }
   return 0;
 }
};
int main(){
 auto pos=build();map<pair<int,int>,int> cnt;
 for(int k=0;k<(int)pos.size();k++){
  V L[]={B[0],B[1],B[2],B[3],pos[k]};vector<V> tri,ext;
  for(int i=0;i<5;i++){
   vector<V> v;for(int j=0;j<5;j++)if(i!=j)v.push_back(L[j]);
   int mm=marks(v[0],v[1],v[2],v[3]);assert(__builtin_popcount(mm)<=1);(mm?tri:ext).push_back(L[i]);
  }assert(tri.size()==3&&ext.size()==2);
  for(int u=0;u<4;u++){
   Screen s;for(int i=0;i<3;i++)s.p[i]=tri[(i+u)%3];
   s.p[6]=ext[0];s.p[7]=ext[1];s.init(u==3);
   int t=s.check();if(s.matching)cnt[{u,6}]++;if(s.mirror)cnt[{u,4}]++;cnt[{u,t}]++;if(t)cout<<"open "<<k<<" "<<u<<" "<<t<<"\n";
  }
 }
 for(int u=0;u<4;u++)assert((cnt[{u,0}]==284));
 for(auto [key,n]:cnt)cout<<key.first<<" status "<<key.second<<" "<<n<<endl;
}
