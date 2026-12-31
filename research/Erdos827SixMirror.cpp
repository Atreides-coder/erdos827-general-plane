// Compile: c++ -std=c++17 -O2 Erdos827SixMirror.cpp -o /tmp/six_mirror
// Run: /tmp/six_mirror < Erdos827SixPairs.txt > Erdos827SixMirror.txt
// The first normal/normal labelling of an id already represents its entire
// S6 orbit. Relabel it to obtain every normal/mirror exterior pair.
// No equality between complementary triangles is added to the list.
#include <algorithm>
#include <array>
#include <cassert>
#include <iostream>
#include <map>
#include <numeric>
#include <set>
#include <sstream>
#include <string>
#include <vector>

using namespace std;
using Relation = pair<int,int>;
using Rows = array<Relation,6>; // row i gives the witness avoiding point i
using Pattern = array<Relation,5>;
using Perm = array<int,64>;
int pop(int z){return __builtin_popcount(z);}

Rows recover(const Pattern& pat){
    Rows row{};
    int par[64];
    iota(par,par+64,0);
    int marked=0;
    for(auto [a,b]:pat){
        assert(a>=0 && a<64 && b>=0 && b<64 && pop(a)==3 && pop(b)==3);
        // This is the actual comparison graph, with the mark used once.
        int x=par[a], y=par[b];
        assert(x!=y); // no cycle
        for(int &z:par) if(z==y)z=x;
        int miss=63^(a|b);
        assert(pop(miss)==1 || pop(miss)==2);
        if(pop(miss)==2)++marked;
        for(int i=0;i<6;i++) if(miss>>i&1){
            assert(row[i].first==0);
            row[i]=minmax(a,b);
        }
    }
    assert(marked==1);
    for(auto [a,b]:row)assert(a&&b);
    // Verify that the closure forces no additional comparison supported
    // on a five-set. Disjoint triangles need no such comparison.
    for(int a=1;a<64;a++)for(int b=a+1;b<64;b++)
        if(pop(a)==3&&pop(b)==3&&par[a]==par[b])
            for(int i=0;i<6;i++) if(!((a|b)>>i&1))
                assert(row[i]==Relation(a,b));
    return row;
}

int main(){
    vector<Perm> perms;
    array<int,6> p{0,1,2,3,4,5};
    do{
        Perm f{};
        for(int i=0;i<6;i++)for(int j=1;j<64;j++)if(j>>i&1)f[j]|=1<<p[i];
        perms.push_back(f);
    }while(next_permutation(p.begin(),p.end()));
    map<int,Rows> orbits;
    string line;
    while(getline(cin,line)){
        istringstream in(line);
        int m,id;
        if(!(in>>m>>id))continue;
        if(m!=1)continue;
        Pattern pat;
        for(auto &[a,b]:pat)if(!(in>>a>>b))return 2;
        int junk;if(in>>junk)return 3;
        if(!orbits.count(id))orbits.emplace(id,recover(pat));
    }
    assert(orbits.size()==1526 && orbits.begin()->first==970 && orbits.rbegin()->first==2495);
    int count[5]={}, exterior_count=0, output_count=0;
    for(const auto &[id,r]:orbits){
        // Keyed by the original exterior pair. S4 on the remaining points
        // supplies 24 possible orderings, of which the least is retained.
        map<int,Pattern> best;
        map<int,int> hits;
        for(const auto &f:perms){
            Rows s{};
            int exterior=0;
            for(int i=0;i<6;i++){
                int j=__builtin_ctz(f[1<<i]);
                if(j>=4)exterior|=1<<i;
                auto [a,b]=r[i];
                s[j]=minmax(f[a],f[b]);
            }
            auto [a,b]=s[5]; // X=4, ordinary comparison
            auto [c,d]=s[4]; // Y=5, marked comparison
            if(pop(a|b)!=5 || !((a^b)&16))continue;
            if(pop(c|d)!=4 || !((c^d)&32))continue;
            if(!(a&16))swap(a,b);
            if(!(c&32))swap(c,d);
            assert(!(b&48)&&!(d&48)&&pop(a&b)==1&&pop(c&d)==2);
            Pattern pat{{{a,b},{c,d}}};
            int n=2;
            for(int i=0;i<4;i++)if(s[i]!=s[4]){
                assert(pop(s[i].first|s[i].second)==5 && n<5);
                pat[n++]=s[i];
            }
            assert(n==5);
            hits[exterior]++;
            if(!best.count(exterior)||pat<best.at(exterior))best[exterior]=pat;
        }
        assert(best.size()<=4);
        count[best.size()]++;
        set<Pattern> reps;
        for(auto &[e,t]:best){
            assert(hits[e]==24);
            exterior_count++;
            reps.insert(t);
        }
        for(const auto &pat:reps){
            recover(pat);
            cout<<"1 "<<id;
            for(auto [a,b]:pat)cout<<' '<<a<<' '<<b;
            cout<<'\n';
            output_count++;
        }
    }
    for(int i=0;i<=4;i++)cerr<<i<<" eligible pairs: "<<count[i]<<" orbits\n";
    cerr<<"total exterior pairs="<<exterior_count<<" distinct rows="<<output_count<<'\n';
}
