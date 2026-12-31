// Canonical six-point witnesses and their possible choices of a four-point
// double-circle base. C++17. The program writes one labelled type per line.
// Compile: c++ -std=c++17 -O2 Erdos827SixPairs.cpp -o /tmp/six_pairs
// Run: /tmp/six_pairs > Erdos827SixPairs.txt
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
using Op = array<int,64>; // map a subset mask under a permutation
int pop(int x) {return __builtin_popcount(x);}
int code(int a,int b) {return min(a,b)*64+max(a,b);}
int a(int z) {return z/64;}
int b(int z) {return z%64;}
int act(int z,const Op& P) {return code(P[a(z)],P[b(z)]);}
int pos(int mask) {assert(pop(mask)==1); return __builtin_ctz(mask);}

const int mark=code(7,11);  // 012=013
const int start=code(7,25); // 012=034
vector<int> tri, opts[6];
vector<Op> perms, normalized;
int m, orbit_id=0;
Row r;
int labelled, accepted, orbits, rows;
map<string,pair<int,int>> histogram;

Row transform(const Op& P) {
    Row out;
    for(int i=0;i<6;i++) out[pos(P[1<<i])]=act(r[i],P);
    return out;
}

void print_circle(int z,int mask) {
    int x=a(z),y=b(z);
    if(!(x&mask)) swap(x,y);
    assert((x&mask)&&!(y&mask)&&(x&y&15));
    cout<<" "<<x<<" "<<y;
}

void record() {
    // Equivalence closure. Complementary triangles do not occupy a five-set.
    int c[64];
    iota(c,c+64,0);
    for(int z:r) {
        int x=c[a(z)],y=c[b(z)];
        if(x!=y) for(int t:tri) if(c[t]==y)c[t]=x;
    }
    int size[64]={}, complement=0;
    for(int t:tri) {
        size[c[t]]++;
        for(int u:tri) if(t<u && c[t]==c[u]) {
            int outside=63^(t|u);
            if(!outside) complement++;
            while(outside) {
                int i=__builtin_ctz(outside);
                if(r[i]!=code(t,u)) return;
                outside&=outside-1;
            }
        }
    }
    accepted++;
    int stab=0;
    for(const Op& P:normalized) {
        if(!m) {
            int j=0;
            while(P[1<<j]!=32)j++;
            if(act(r[j],P)!=start) continue;
        }
        Row y=transform(P);
        if(y<r) return;
        if(y==r)stab++;
    }
    assert(stab && !(720%stab));
    labelled+=720/stab;
    orbits++;
    int rank=0;
    string profile;
    for(int t:tri) if(size[t]>1) {
        rank+=size[t]-1;
        profile+=char('0'+size[t]);
    }
    sort(profile.rbegin(),profile.rend());
    profile+="+"+to_string(complement);
    // Number of redundant comparisons after recording a mark only once.
    const int redundancy=6-m-rank;
    assert(redundancy>=0);
    if(redundancy>1-m) return;

    // Each chosen pair of exterior points leaves a four-point base.
    // S4 x S2 is precisely the stabilizer of the final pair {4,5}.
    map<int,Row> best;
    for(const Op& P:perms) {
        int exterior=0;
        for(int i=0;i<6;i++) if(P[1<<i]&48) exterior|=1<<i;
        assert(pop(exterior)==2);
        Row y=transform(P);
        if(pop(a(y[4])|b(y[4]))!=5 || pop(a(y[5])|b(y[5]))!=5)continue;
        if(!(a(y[4])&b(y[4])&15) || !(a(y[5])&b(y[5])&15))continue;
        if(!best.count(exterior) || y<best[exterior]) best[exterior]=y;
    }
    set<Row> distinct;
    for(auto& entry:best) distinct.insert(entry.second);
    assert(!distinct.empty());
    ++orbit_id;
    histogram[profile].first++;
    histogram[profile].second+=int(distinct.size());
    for(const Row& y:distinct) {
        rows++;
        cout<<m<<" "<<orbit_id;
        print_circle(y[5],16);
        print_circle(y[4],32);
        set<int> seen={y[4],y[5]};
        for(int i=0;i<4;i++) if(seen.insert(y[i]).second)
            cout<<" "<<a(y[i])<<" "<<b(y[i]);
        assert(int(seen.size())==6-m);
        cout<<"\n";
    }
}

void enumerate(int i) {
    if(i<0) return record();
    for(int z:opts[i]) {r[i]=z;enumerate(i-1);}
}

int main() {
    for(int i=1;i<64;i++)if(pop(i)==3)tri.push_back(i);
    for(int x:tri)for(int y:tri)if(x<y && pop(x|y)==5)
        opts[pos(63^(x|y))].push_back(code(x,y));
    Row p={0,1,2,3,4,5};
    do {
        Op P{};
        for(int i=0;i<64;i++)for(int j=0;j<6;j++)if(i>>j&1)P[i]|=1<<p[j];
        perms.push_back(P);
    }while(next_permutation(p.begin(),p.end()));
    for(m=0;m<=1;m++) {
        labelled=accepted=orbits=rows=0;
        normalized.clear();histogram.clear();
        for(auto& P:perms)if(!m || act(mark,P)==mark)normalized.push_back(P);
        r[5]=m?mark:start;
        if(m) r[4]=mark;
        int before=orbit_id;
        enumerate(m?3:4);
        assert(accepted*(m?90:15)==labelled);
        assert(labelled==(m?1124280:661485));
        assert(orbits==(m?1602:973));
        assert(orbit_id-before==(m?1526:969));
        cerr<<"m="<<m<<" labelled="<<labelled<<" orbits="<<orbits
            <<" kept="<<orbit_id-before<<" rows="<<rows<<"\n";
        for(auto& [k,h]:histogram)
            cerr<<k<<" orbits="<<h.first<<" rows="<<h.second<<"\n";
    }
}
