// Enumerate supports of three P components (each ABC ABD ACE), pairwise distinct triangles.
// RELABEL by reordering rows, exchanging B and C together with D and E in each row,
// and first-occurrence naming of points. No rank or curve conditions.
#include <algorithm>
#include <array>
#include <cassert>
#include <iostream>
#include <set>
#include <string>
#include <vector>
using namespace std;
using ll=long long;
using M=array<int,4>;
using T=array<int,3>;
int t(int i,int j,int k){return (1<<i)|(1<<j)|(1<<k);}
int c(int i,int j,int k){return 64*i+8*min(j,k)+max(j,k);}
int tri(int p){return t(p/64,(p/8)%8,p%8);}
M mark(int a,int b,int i,int j){return {min(a,b),max(a,b),min(i,j),max(i,j)};}
bool rev[8]; T cnr[512];
ll counts[9][6],ordered[9][6],p2;
string examples[9][6];
int cyclelen[9][16];
string w; bool occ[256];
int K;
int canon(int m){
 int p[3]={0,1,2}; int keep=0;
 do{for(int flip=0;flip<(1<<m);++flip){
   int map[8];fill(map,map+8,-1);int next=0;
   for(int i=0;i<m*5;++i){
     int k=i/5,u=i%5;
     if((flip>>k&1)&&u)u+=u%2?1:-1;
     int old=w[p[k]*5+u];
     int v=map[old]<0?(map[old]=next++):map[old];
     if(v<w[i])return 0;
     if(v>w[i])goto later;
   }
   keep++;
   later:;
 }}while(next_permutation(p,p+m));return keep;
}
vector<M> seeds;
int directly_forbidden(){
 // test user's four marked comparisons with no additional closure
 for(int r=0;r<15;r+=5){
    int a=w[r],b=w[r+1],c=w[r+2],d=w[r+3],e=w[r+4];
    for(int f=0;f<K;f++) if(f!=a&&f!=b&&f!=c&&f!=d&&f!=e){
      if(find(seeds.begin(),seeds.end(),mark(b,f,a,d))!=seeds.end()&&
         find(seeds.begin(),seeds.end(),mark(c,f,a,e))!=seeds.end())return 1;
    }
 }
 return 0;
}
struct Union {
 int head[512],next[512];
 vector<int> touched;
 vector<M> forced;
 bool blocked=false;
 void init(){for(int i=0;i<512;i++)head[i]=next[i]=i;}
 void reset(){for(int i:touched)head[i]=next[i]=i;touched.clear();forced.clear();blocked=false;}
 void bind(int p,int q) {
   int x=head[p],y=head[q];if(x==y)return;
   int i=x;
   do {
     int j=y;
     do {
       auto [a,b,d]=cnr[i];auto [e,f,g]=cnr[j];
       if(a==e){if(b==f||b==g||d==f||d==g)blocked=true;}
       else if(b==f&&d==g)forced.push_back(mark(a,e,b,d));
       else if((b==e||d==e)&&(f==a||g==a)){
          int u=b^d^e,v=f^g^a;
          if(u!=v)forced.push_back(mark(a,e,u,v));
       }
       j=next[j];
     }while(j!=y);
     i=next[i];
   }while(i!=x);
   if(next[x]==x)touched.push_back(x);
   if(next[y]==y)touched.push_back(y);
   int j=y;do{head[j]=x;j=next[j];}while(j!=y);
   swap(next[x],next[y]);
 }
 void add(M m){
   auto [a,b,d,e]=m;
   bind(c(a,b,d),c(b,a,e));
   bind(c(a,b,e),c(b,a,d));
   bind(c(a,d,e),c(b,d,e));
 }
} G;
int status(){
 seeds.clear();
 for(int r=0;r<15;r+=5){
   int a=w[r],b=w[r+1],c=w[r+2],d=w[r+3],e=w[r+4];
   seeds.push_back(mark(a,b,c,d));seeds.push_back(mark(a,c,b,e));
 }
 G.reset();
 for(M x:seeds)G.add(x);
 int hit=directly_forbidden();
 if(hit){assert(G.blocked);return 1;}
 if(G.blocked)return 2;
 bool extends=false;
 for(int i=0;i<(int)G.forced.size();++i){
    auto m=G.forced[i];auto [a,b,d,e]=m;
    if(find(seeds.begin(),seeds.end(),m)!=seeds.end())continue;
    if(occ[t(a,b,d)]||occ[t(a,b,e)])extends=true;
    G.add(m);
    if(G.blocked)return 3;
 }
 return extends?4:0;
}
void rec(int k){
 if(w.size()==15){
    int a=canon(3);if(!a)return;
    K=k;int st=status();counts[k][st]++;ordered[k][st]+=48/a;
    if(examples[k][st].empty()){string e;for(int r:w)e+='0'+r;examples[k][st]=e;}
    return;
 }
 if(w.size()==10){if(!canon(2))return;p2++;}
 int i=w.size(),r=i-i%5;
 for(int x=0;x<=min(k,7);x++){
   if(find(w.begin()+r,w.end(),x)!=w.end())continue;
   w+=char(x);
   int u=i%5;
   if(u>=2){
     int m=t(w[r],w[r+1+(u==4)],x);
     if(!occ[m]){occ[m]=true;rec(max(k,x+1));occ[m]=false;}
   }else rec(max(k,x+1));
   w.pop_back();
 }
}
int main(){
 for(int p=0;p<512;p++)cnr[p]={p/64,(p/8)%8,p%8};
 G.init();rec(0);
 cout<<"p2 "<<p2<<"\n";
 for(int k=5;k<=8;k++){
    ll sum=0,ord=0;
    for(int s=0;s<5;s++){
       cout<<k<<" "<<s<<" "<<counts[k][s]<<" "<<ordered[k][s]<<" "<<examples[k][s]<<"\n";
       sum+=counts[k][s];ord+=ordered[k][s];
    }
    cout<<"totals n="<<k<<" "<<sum<<" ordered+oriented "<<ord<<"\n";
 }
}
