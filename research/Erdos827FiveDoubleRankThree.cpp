#define RANK_THREE_NO_MAIN
#include "Erdos827SixPaschRankThree.cpp"
vector<Row> build(const vector<P> &z,int pairs){
 vector<Row>r;
 for(int omitted=0;omitted<5;omitted++)for(int sub=0;sub<32;sub++)if(!(sub&~pairs)&&!(sub>>omitted&1)){
   vector<P> h;for(int j=0;j<5;j++)h.push_back((sub>>j&1?-1:1)*z[j]);
   Row g=row(h,31-(1<<omitted));
   g.mask+=sub<<5;
   r.push_back(g);
 }
 return r;
}
bool oldFive(const vector<P>&h,const vector<Row>&r){
 for(int k=0;k<5;k++)for(int s:{1,-1}){
 P e=s*h[k];vector<P> first;bool passed=false;
 for(auto &w:r)if(!(w.mask>>k&1)||((w.mask>>(5+k)&1)?-1:1)!=s){
 vector<P> q;
 for(auto &f:w.F)if(!f.value(e.x,e.y))q.push_back({f.deriv(e.x,e.y,false),f.deriv(e.x,e.y,true)});
 if(!q.size()){passed=true;break;}
 if(q.size()!=(w.mask>>k&1?3:2))continue;
 if(!all_of(q.begin(),q.end(),[](P z){return norm(z);}))continue;
 if(first.empty())first=q;
 else{
 vector<P> keep;
 for(auto i:first)for(auto j:q)if(!det(i,j))keep.push_back(i);
 if(keep.empty()){passed=true;break;}first=keep;
 }
 }
 
 if(!passed&&first.size()){
 for(auto &w:r)if((w.mask>>k&1)&&((w.mask>>(5+k)&1)?-1:1)==s){
  vector<P> keep;
  for(P D:first){
    P v={md(-D.y),D.x};
    int count=0;
    for(auto &F:w.F){
      U t;
      for(int i=0;i<=6;i++)for(int j=0;i+j<=6;j++)if(F.c[i][j]){
        U u(F.c[i][j]);for(int l=0;l<i;l++)u=u*(e.x+v.x*T);for(int l=0;l<j;l++)u=u*(e.y+v.y*T);t=t+u;
      }
      if(!t.size()){count=100;break;}
      int h=0;while(!t[h])h++;count+=h;
    }
    assert(count>=33);
    if(count!=33)keep.push_back(D);
  }
  if(keep.empty()){passed=true;break;}first=keep;
 }
 }
 if(!passed){cerr<<" old="<<k<<","<<s;return false;}
 }return true;
}
void check5(const array<int,5>& sample,int mode){
 int count=0;
 for(int pairs=1;pairs<32;pairs++)if(__builtin_popcount(pairs)==2){
 // Type I is invariant under the two generators swapping 1<->2,3<->4
 // simultaneously and swapping 2<->3. They act transitively on 1,2,3,4.
 if(mode==1&&(pairs&1)&&pairs!=5)continue;
 for(int q=0;q<32;q++)if(!(q&pairs)&&!(q&(1<<(31-__builtin_clz(31-pairs))))){
 vector<P> h;
 for(int k=0;k<5;k++){int t=sample[k];h.push_back(H(q>>k&1?-t:t));}
 for(int i=0;i<5;i++)for(int j=0;j<i;j++)assert(h[i].x!=h[j].x&&h[i].x+h[j].x!=p);
 auto R=[&](int i,int j,int k){return score(h[i],h[j],h[k]);};
 assert(R(0,1,2)==R(0,3,4));
 assert(R(0,1,3)==(mode==1?R(0,2,4):R(1,2,4)));
 auto x=build(h,pairs);assert(x.size()==16);int rc=verify(h,x,oldFive);
 if(rc<=0)cerr<<"Failed mode="<<mode<<" pairs="<<pairs<<" signs="<<q<<" rc="<<rc<<endl;
 assert(rc==1);count++;
 }
 }
 assert(count==(mode==1?28:40));
 cout<<"Five-label mode "<<mode<<": "<<count<<" signed pair placements passed"<<endl;
}
int main(){
 check5({4,3,9,77,603},1);
 check5({8,3,9,146,848},2);
}
