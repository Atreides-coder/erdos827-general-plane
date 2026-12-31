#define ERDOS827_SIX_LIBRARY
#include "Erdos827SixTest.cpp"
// Fixed X: 034=012. Y is an ordinary leaf hitting a different old radius.
using Keys=vector<Key>;
struct Slot{int q,b,sg,mirror;Arc arc_;};
vector<Slot> all;
vector<Key> choices[6],ml;
vector<Pat> candidates;
void test(Keys& E,int m){
 int c[64];iota(c,c+64,0);
 int rank=0;
 for(auto[a,b]:E){int x=c[a],y=c[b];if(x!=y){rank++;for(int k=0;k<64;k++)if(c[k]==y)c[k]=x;}}
 if(rank>4)return;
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
   if(y.mirror||y.b==7)continue;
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
 assert(!dataset.count({}));
 for(auto&[P,L]:dataset){
   set<int> old;for(auto&g:L)old.insert(all[g.arc].b);if(old.size()<2)continue;
 if(!P.empty()&&P.size()<=2){vector<G> out;for(auto&g:L){PairCheck pc(x.arc_,all[g.arc].arc_);Pat pt={g.mark,g.id,0,g.p};set<string> reasons;pc.inspect(pt,{P.size()==1?0:-P[0],P.size()==1},reasons);if(!reasons.empty()){out.push_back(g);}}L=out;}

   for(auto&g:L){
      for(int v:P)cout<<v<<".";
      cout<<"_ "<<all[g.arc].q<<" "<<all[g.arc].b;
      for(auto [a,b]:g.p)cout<<" "<<a<<" "<<b;
      cout<<endl;
   }
 }
}
