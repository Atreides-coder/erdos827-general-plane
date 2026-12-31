#define ERDOS827_SIX_LIBRARY
#include "Erdos827SixTest.cpp"
// Two ordinary leaves, allowing equal old targets. No comparison rank bound.
// Include repeated labels for the four-leaf test.
using Keys=vector<Key>;
struct Slot{int q,b,sg,mirror;Arc arc_;};
vector<Slot> all;
vector<Key> choices[6],ml;
vector<Pat> candidates;
void test(Keys& E,int m){
 int c[64];iota(c,c+64,0);
 int rank=0;
 for(auto[a,b]:E){int x=c[a],y=c[b];if(x!=y){rank++;for(int k=0;k<64;k++)if(c[k]==y)c[k]=x;}}
 assert(rank<=6);
 int check[64]={};
 for(int i=0;i<64;i++)if(pop(i)==3)for(int j=i+1;j<64;j++)if(c[j]==c[i])
  for(int k=63^(i|j);k;k&=k-1)if(check[countr_zero(unsigned(k))]++)return;
 candidates.push_back({m,rank,int(candidates.size()),E});
}
void rec(int left, Keys& E, int m){
 if(!left){test(E,m);return;}
 int x=countr_zero(unsigned(left));
 for(auto z:choices[x]){E.push_back(z);rec(left^(1<<x),E,m);E.pop_back();}
 for(auto z:ml){
   int mask=63^(z.first|z.second);if(!(mask&(1<<x))||(mask&left)!=mask)continue;
   E.push_back(z);rec(left^mask,E,m+1);E.pop_back();
 }
}
void build(Slot x,Slot y){
 candidates.clear();
 Keys e={{x.q|16,x.b},{y.q|32,y.b}};
 rec(15&(y.q|y.b),e,y.mirror);
}
void initialize(){
 setup();
 for(int r=0;r<16;r++)if(pop(r)==2)for(int b=0;b<16;b++)if(pop(b)==3)for(int k=0;k<2;k++){
   auto a=arc(r,b,k);
   int mer=pop(r|b)==3;
   if(mer){int j=b^r;if(norm(W[take(j)],{a.z,a.w}).v==a.r.v)continue;}
   all.push_back({r,b,k,mer,a});
 }
 assert(all.size()==36);
 for(int i=0;i<64;i++)if(pop(i)==3)for(int j=i+1;j<64;j++)if(pop(j)==3){
   if(pop(i|j)==4)ml.push_back({i,j});
   if(pop(i|j)==5)choices[countr_zero(unsigned(63^(i|j)))].push_back({i,j});
 }
}
using Vect=vector<int>;
struct G{ int arc,id,mark;Keys p;};
map<Vect,vector<G>> dataset;
void put(H&h,G g){
 nmod_poly_factor_t z;nmod_poly_factor_init(z);nmod_poly_factor(z,h.u);
 for(int i=0;i<z->num;i++){
    auto f=z->p+i;Vect poly(f->coeffs,f->coeffs+f->length);
    dataset[poly].push_back(g);
 }
 nmod_poly_factor_clear(z);
}
int main(int argc,char**argv){
 initialize();
 Slot x=all[0];for(auto a:all)if(a.b==7&&a.q==9&&a.sg==(argc>1))x=a;
 int count[4]={},full[4]={};
 for(int j=0;j<36;j++){
   Slot y=all[j];
   if(y.mirror || (y.b==7 && y.q==9 && y.sg==x.sg))continue;
   PairCheck pc(x.arc_,y.arc_);build(x,y);
   for(auto& z:candidates){
     count[z.m]++;
     H g;bool inf=true;
     for(int a=2;a<z.edges.size();a++)for(int b=2;b<a;b++){
       auto&rr=pc.combine(z.edges[a],z.edges[b]);g.meet(rr.g);inf&=(rr.g.deg()<rr.n);
     }
     G info={j,z.id,z.m,z.edges};
     if(g.deg()<0){full[z.m]++;dataset[{}].push_back(info);continue;}
     if(inf)dataset[{1}].push_back(info);put(g,info);
   }
 }
 for(int i=0;i<3;i++)cerr<<"m"<<i<<": "<<count[i]<<" full "<<full[i]<<endl;
 cerr<<"stored "<<dataset.size()<<endl;
 
 // Moving center X=C+C012-W0, Y=W0 or Y belongs to the circle of X.
 Arc a=arc(3,7,0); if(norm(W[2],{a.z,a.w}).v!=a.r.v)a=arc(3,7,1);
 assert(norm(W[2],{a.z,a.w}).v==a.r.v);
 auto predicate=[&](const Vect&P,G&g){
   auto y=all[g.arc].arc_;auto d=all[g.arc].q^1;
   if(P.size()!=2||P[0]!=411593)return false;
   Table c(x.arc_,y);
   F s=a.z-W[0].z;
   assert(s.v==588410);
   V v;bool inf=true;
   for(int k=2;k<g.p.size();k++){
     auto [l,m]=g.p[k];auto r=at(c.eq(l,m),{K(s)});
     inf&=r.back().zero();v=gcdv(v,r);
   }
   if(inf||v.size()<2||v.size()>3)return false;
   H hh;for(int i=0;i<v.size();i++){assert(!v[i].y.v);hh.add(i,v[i].x);}
   vector<Root>rt;if(!roots(hh,rt)||rt.empty())return false;
   auto has=[&](int i,int j){return find(g.p.begin(),g.p.end(),Key{min(i,j),max(i,j)})!=g.p.end();};
   for(auto root:rt){
     auto u=root.s;
     if(u.zero())return false;
     auto grad=[&](int l,int m){
       auto h=c.eq(l,m); K dx,dy,z;
       K us[10];us[0]=K(1);for(int i=1;i<10;i++)us[i]=us[i-1]*u;
       for(int i=0;i<=h.m;i++)for(int j=0;j<=h.n;j++){
         z=z+K(h.c[i][j]*s.pow(i))*us[j];
         if(i)dx=dx+K(h.c[i][j]*F(i)*s.pow(i-1))*us[j];
         if(j)dy=dy+K(h.c[i][j]*F(j)*s.pow(i))*us[j-1];
       }
       assert(z.zero());return pair(dx,dy);
     };
     auto det=[&](int i,int j,int k,int l){
       if(!has(i,j)||!has(k,l))return false;
       auto [a1,a2]=grad(i,j);auto [b1,b2]=grad(k,l);
       return !(a1*b2-a2*b1).zero();
     };
     bool ok=false;
     if(pop(d)==1&&u==K(W[0].z-y.z)){
       for(int i:{1,2}){
         int l=(1<<i)|48, m=(1<<(3-i))|48,k=(1<<i)|17;
         ok|=det(7,l,m,56)||det(k,m,k,56)||det(k,m,m,56);
       }
     }else{
       auto X=x.arc_;
       K dz=K(y.z-X.z),dw=K(y.w-X.w);
       K Z=K(y.z)+u,B=K(y.w)+K(y.r)/u;
       auto norm2=[&](K z,K w){return (Z-z)*(B-w);};
       if(!(norm2(X.z,X.w)==K(X.r)))return false;
       if((K(2)*dw*u+dz*dw+K(y.r-X.r)).zero())return false;
       if(norm2(K(X.z+s),K(X.w+X.r/s)).zero())return false;
       for(int j=0;j<4;j++)if(norm2(W[j].z,W[j].w).zero())return false;
       for(int i:{19,21})ok|=det(i,41,40-i,49)||det(i,41,22,56)||det(40-i,49,22,56);
     }
     if(!ok)return false;
   }
   return true;
 };
 int special=0;
 for(auto&[P,L]:dataset){

   if(!P.empty()&&P.size()<=3){
      vector<G> out;
      for(auto&g:L){
         PairCheck pc(x.arc_,all[g.arc].arc_);
         Pat pt={g.mark,g.id,0,g.p};
         set<string> reasons;
         if(P.size()==3){
            H factor;
            for(int a=0;a<3;a++)factor.add(a,F(P[a]));
            vector<Root> rr;
            bool split=roots(factor,rr);
            assert(split&&rr.size()==2);
            for(auto r:rr)pc.inspect(pt,r,reasons);
         }else pc.inspect(pt,{P.size()==1?0:-P[0],P.size()==1},reasons);
         if(!reasons.empty())out.push_back(g);
      }
      L=out;
   }

   for(auto&g:L){
      if(predicate(P,g)){special++;continue;}
      for(int v:P)cout<<v<<".";
      cout<<"_ "<<all[g.arc].q<<" "<<all[g.arc].b;
      for(auto [a,b]:g.p)cout<<" "<<a<<" "<<b;
      cout<<endl;
   }
 }
 assert(count[0]==70020&&count[1]==46524&&count[2]==1546);
 cerr<<"moving-center exclusions "<<special<<endl;
}
