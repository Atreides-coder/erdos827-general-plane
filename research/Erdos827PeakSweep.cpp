// Two exhaustive checks for 13 pseudolines after cutting along a full line.
// C++17. No solver or external data. All tests are unconditional.
#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <unordered_map>
using namespace std;
using Row = array<int,12>;
void check(bool ok) { if (!ok) throw runtime_error("certificate mismatch"); }

// Independent reachability test. Record the cheapest path so far to a word
// of six doubled letters. No commutation or canonical-order pruning.
unordered_map<uint64_t,int> best;
void visit(Row &a,int cost) {
    uint64_t w=0;
    bool done=true;
    for(int i=0;i<12;i++){
        w=w*6+a[i];
        if(i && a[i-1]<a[i]) done=false;
    }
    check(!done); // A terminal word of cost <=6 would disprove this bound.
    auto [it, inserted]=best.emplace(w,cost);
    if(!inserted && it->second<=cost)return;
    it->second=cost;
    for(int i=0;i<11;i++) if(a[i]<a[i+1]){
        if(cost<6){
            swap(a[i],a[i+1]); visit(a,cost+1); swap(a[i],a[i+1]);
        }
        if(i<10 && a[i+1]<a[i+2]){
            swap(a[i],a[i+2]); visit(a,cost); swap(a[i],a[i+2]);
        }
    }
}

// Second check. Keep wire identities and enumerate representatives up to
// commuting disjoint moves. Store a graph of the ordinary crossings.
struct Move { int l,r; unsigned bit, conflict; };
Move moves[21];
Row wire;
int sizeMoves=0, adj[12][12]={};
long long nodes, solutions;
void finish(){
    for(int i=0;i<12;i++)check(wire[i]==2*(5-i/2)+i%2);
    int start=-1,active=0;
    for(int i=0;i<12;i++){
        int d=0;
        for(int x:adj[i])d+=x;
        check(d==0||d==2);
        if(d){start=i;active++;}
    }
    check(active==9);
    bool seen[12]={};
    seen[start]=true;
    for(int step=0;step<12;step++)for(int i=0;i<12;i++)if(seen[i])
        for(int j=0;j<12;j++)if(adj[i][j])seen[j]=true;
    check(count(seen,seen+12,true)==9);
    solutions++;
}
void walk(int doubles,int triples,unsigned skip){
    nodes++;
    if(!doubles&&!triples){finish();return;}
    for(auto m:moves){
        int i=m.l,j=m.r;
        bool two=j==i+1;
        if((skip&m.bit)||!(two?doubles:triples))continue;
        if(wire[i]/2>=wire[i+1]/2||(!two&&wire[i+1]/2>=wire[j]/2))continue;
        int x=wire[i],y=wire[j];
        if(two)adj[x][y]=adj[y][x]=1;
        swap(wire[i],wire[j]);
        walk(doubles-two,triples-(!two),skip&~m.conflict);
        swap(wire[i],wire[j]);
        if(two)adj[x][y]=adj[y][x]=0;
        skip|=m.bit;
    }
}
int main(){
    Row letters;
    for(int i=0;i<12;i++){letters[i]=i/2;wire[i]=i;}
    visit(letters,0);
    cout<<"Independent states, <=6 ordinary crossings: "<<best.size()<<", no terminal word.\n";
    for(int k:{3,2})for(int i=0;i<=12-k;i++){
        moves[sizeMoves]={i,i+k-1,1u<<sizeMoves,0};
        sizeMoves++;
    }
    check(sizeMoves==21);
    for(auto &m:moves)for(auto n:moves)
        if(m.l<=n.r&&n.l<=m.r)m.conflict|=n.bit;
    for(int s:{0,3,6,9}){
        nodes=solutions=0;
        walk(s,(60-s)/3,0);
        cout<<"ordinary="<<s<<" triples incl. cut="<<6+(60-s)/3
            <<" nodes="<<nodes<<" representatives="<<solutions<<"\n";
        check(solutions==(s==9?96:0));
    }
    cout<<"All 96 leaves: missing pairs form a 9-cycle plus four isolated points.\n";
}
