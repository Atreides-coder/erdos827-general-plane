// Seven-point local consistency test for Erdos #827.
// This enumerates label assignments only. It does not imply realizability.
// Compile with c++ -std=c++17 -O2 Erdos827SevenGlue.cpp -o /tmp/seven_glue.
// Optional arguments: additional orbit IDs from Erdos827SixPairs.txt.
#include <fstream>
#include <sstream>
#include <algorithm>
#include <array>
#include <cassert>
#include <iostream>
#include <map>
#include <numeric>
#include <set>
#include <string>
#include <vector>

using namespace std;
using Row = array<int,6>;  // row i is the sole collision on the set omitting i
using Op = array<int,128>; // map a subset mask under a permutation
int pop(int x) {return __builtin_popcount(x);}
int code(int a,int b) {return min(a,b)*64+max(a,b);}
int a(int z) {return z/64;}
int b(int z) {return z%64;}
int act(int z,const Op& P) {return code(P[a(z)],P[b(z)]);}
int pos(int mask) {assert(pop(mask)==1); return __builtin_ctz(mask);}

const int mark=code(7,11);  // 012=013
const int start=code(7,25); // 012=034
vector<int> tri, opts[6];
vector<Op> perms;
int m;
Row r;
set<int> extra;

Row transform(const Op& P) {
    Row out;
    for(int i=0;i<6;i++) out[pos(P[1<<i])]=act(r[i],P);
    return out;
}

string word(int s){string t;for(int i=0;i<7;i++)if(s>>i&1)t+=char(48+i);return t;}
using Line=array<int,7>; using U=uint64_t;
using Marks=vector<int>;
using Domain=vector<Line>;
vector<int> triangles;
int index7[128]={};
int paircode(int e,int f){return min(e,f)*128+max(e,f);}
int e1(int z){return z/128;}
int e2(int z){return z%128;}
map<int,Domain> dom[7];
set<Row> bad[2];
void record(){
    int c[64];iota(c,c+64,0);
    for(int z:r){
        int x=c[a(z)],y=c[b(z)];if(x!=y)for(int t:tri)if(c[t]==y)c[t]=x;
    }
    int nr=0;
    for(int t:tri){
        if(c[t]==t)nr++;
        for(int u:tri) if(t<u&&c[t]==c[u]){
            int outside=63^(t|u);
            while(outside){int i=__builtin_ctz(outside);if(r[i]!=code(t,u))return;outside&=outside-1;}
        }
    }
    if(20-nr>=5)return;
    for(auto&P:perms)bad[m].insert(transform(P));
}
void enumerate(int i){
    if(i<0)return record();
    for(int z:opts[i]){r[i]=z;enumerate(i-1);}
}
// An optional additional orbit contributes all its relabelings.
void extras(){
    if(extra.empty())return;
    ifstream f("Erdos827SixPairs.txt");
    assert(f);
    string line;
    while(getline(f,line)){
        istringstream in(line);
        int m,id,x,y;
        in>>m>>id;
        if(!extra.erase(id))continue;
        r.fill(0);
        while(in>>x>>y){
            int miss=63^(x|y);
            for(int z=miss;z;z&=z-1){
                int i=__builtin_ctz(z);assert(!r[i]);r[i]=code(x,y);
            }
        }
        for(int x:r)assert(x);
        for(auto&P:perms)bad[m].insert(transform(P));
    }
    assert(extra.empty());
}
void prepare(){
    for(int i=1;i<128;i++)if(pop(i)==3){index7[i]=triangles.size();triangles.push_back(i);if(i<64)tri.push_back(i);}
    for(int x:tri)for(int y:tri)if(x<y&&pop(x|y)==5)opts[pos(63^(x|y))].push_back(code(x,y));
    Row p={0,1,2,3,4,5};
    do{
      Op P{};for(int i=0;i<64;i++)for(int j=0;j<6;j++)if(i>>j&1)P[i]|=1<<p[j];perms.push_back(P);
    }while(next_permutation(p.begin(),p.end()));
    extras();
    for(m=0;m<=1;m++){
        r[5]=m?mark:start;if(m)r[4]=mark;
        enumerate(m?3:4);cerr<<"bad "<<m<<" "<<bad[m].size()<<endl;
        for(int i=0;i<7;i++){
           auto re=[i](int j){int l=(1<<i)-1;return (j&l)|((j&~l)<<1);};
           for(auto&A:bad[m]){
              Line L{};int key=0;
              for(int j=0;j<6;j++){
                  int x=re(a(A[j])),y=re(b(A[j]));
                  L[j+(j>=i)]=paircode(x,y);
                  if(pop(x|y)==4)key=L[j+(j>=i)];
              }
              assert(bool(m)==bool(key));dom[i][key].push_back(L);
           }
        }
    }
}
struct State{
    int w[128]={};
    U cc[35];
    State(){for(int i=0;i<35;i++)cc[i]=1ULL<<i;}
    bool add(int code){
        int x=index7[e1(code)],y=index7[e2(code)];
        U a=cc[x],b=cc[y]; if(a==b)return true;
        for(U f=a;f;f&=f-1)for(U g=b;g;g&=g-1){
            int u=triangles[__builtin_ctzll(f)],v=triangles[__builtin_ctzll(g)];
            int d=127^(u|v),h=paircode(u,v);
            if(pop(d)==3) {
              for(int h1=d;h1;h1&=h1-1)if(w[d^(h1&-h1)]!=h)return false;
            }
            if(pop(d)==2){if(w[d]&&w[d]!=h)return false;w[d]=h;}
        }
        for(U f=a|b;f;f&=f-1)cc[__builtin_ctzll(f)]=a|b;
        return true;
    }
};
Domain *D[7];
long long calls=0,attempt=0;
vector<State> K7[2]; int Nmark=0;
map<string,long long> shapes;
bool first_only=false;
bool dfs(int active,const State& S){
    calls++;
    if(!active){
        for(int e=0;e<128;e++)if(pop(e)==2)assert(S.w[e]);
        string sig;for(int i=0;i<35;i++) if(__builtin_ctzll(S.cc[i])==i && __builtin_popcountll(S.cc[i])>1)sig+=char(48+__builtin_popcountll(S.cc[i]));sort(sig.rbegin(),sig.rend());shapes[sig]++;
        if(!first_only) K7[Nmark].push_back(S);
        if(first_only){
            for(int i=0;i<35;i++) if(__builtin_ctzll(S.cc[i])==i && __builtin_popcountll(S.cc[i])>1){
                cerr<<" [";
                for(U l=S.cc[i];l;l&=l-1)cerr<<" "<<word(triangles[__builtin_ctzll(l)]);
                cerr<<" ]";
            }
            cerr<<endl;return true;
        }
        return false;
    }
    int u=-1,cost=100000;
    for(int f=active;f;f&=f-1){
       int i=__builtin_ctz(f),v=0;
       for(int j=0;j<7;j++)if(j!=i&&!S.w[(1<<i)|(1<<j)])v++;
       int gain=v*1000+int(D[i]->size())/2;
       if(gain<cost){u=i;cost=gain;}
    }
    int check[6],put[6],l=0,p=0;
    for(int j=0;j<7;j++)if(j!=u){
        int m=(1<<u)|(1<<j);
        if(!S.w[m])put[p++]=j;
        else if(pop(e1(S.w[m])|e2(S.w[m]))==5)check[l++]=j;
    }
    for(auto& L:*D[u]){
        bool match=true;
        for(int i=0;i<l;i++){int j=check[i];if(L[j]!=S.w[(1<<u)|(1<<j)]){match=false;break;}}
        if(!match)continue;
        attempt++;
        State T=S;
        for(int i=0;i<p;i++)if(!T.add(L[put[i]])){match=false;break;}
        if(match&&dfs(active^(1<<u),T))return true;
    }
    return false;
}
bool test(const Marks&marks){
    int deg[7]={},mark[7]={};int active=0;
    State S;
    for(int z:marks){
       int d=127^(e1(z)|e2(z));
       for(int h=d;h;h&=h-1){int j=__builtin_ctz(h);deg[j]++;mark[j]=z;S.w[d^(1<<j)]=z;}
    }
    for(int z:marks)if(!S.add(z))return false;
    for(int i=0;i<7;i++)if(deg[i]<2){D[i]=&dom[i].at(mark[i]);active|=1<<i;}
    return dfs(active,S);
}
vector<Op> perms7;
Marks canon(Marks M){
    Marks best;
    for(auto&P:perms7){
       Marks s;
       for(auto z:M)s.push_back(paircode(P[e1(z)],P[e2(z)]));
       sort(s.begin(),s.end());
       if(best.empty()||s<best)best=s;
    }
    return best;
}
set<Marks> taken;
bool ext(Marks q,int l){
    if(int(q.size())==l){
       Marks p=canon(q);
       if(taken.insert(p).second){
          bool t=test(p);
          cerr<<"m7 "<<l<<" "<<taken.size()<<" "<<(first_only?(t?"found":"none"):"exhaustive")<<" calls="<<calls<<" attempts="<<attempt<<endl;
          if(t)return true;
       }
       return false;
    }
    for(int mask:triangles){
       if(q.empty()&&mask!=7)continue;
       if(!q.empty()&&mask<=(127^(e1(q.back())|e2(q.back()))))continue;
       bool ok=true;
       for(int z:q)if(pop(mask&(127^(e1(z)|e2(z))))>=2)ok=false;
       if(!ok)continue;
       for(int x:triangles)if(!(x&mask))for(int y:triangles)if(y>x&&!(y&mask)){
            Marks a=q;a.push_back(paircode(x,y));if(ext(a,l))return true;
            if(q.empty())break;
       }
    }
    return false;
}
#ifndef ERDOS827_USE_SEVEN
int main(int argc,char**argv){
    for(int i=1;i<argc;i++)extra.insert(stoi(argv[i]));
    prepare();
    Line x={0,1,2,3,4,5,6};
    do{
        Op P{};for(int i=0;i<128;i++)for(int j=0;j<7;j++)if(i>>j&1)P[i]|=1<<x[j];perms7.push_back(P);
    }while(next_permutation(x.begin(),x.end()));
    for(int j=0;j<=3;j++){
        taken.clear();Nmark=j;
        first_only=(j>=2);
        ext({},j);
        cerr<<(first_only?" Sample ":" Exhaustive ");
        for(auto&p:shapes)cerr<<p.first<<"="<<p.second<<" ";
        cerr<<endl;shapes.clear();
    }
}


#endif

