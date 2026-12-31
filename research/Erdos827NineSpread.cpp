// Exhaust the marked case of the nine-point equality bound for components of at least five triangles.
// C++17. The 4 vertices of a fixed marked face have labels 9,10,11,12.
// A triangle is a 13-bit mask. Positions 0..8 are the remaining points.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <vector>
#ifdef NDEBUG
#error "Keep all assertions enabled"
#endif
using namespace std;
int pc[8192];
vector<int> tri{7<<9,11<<9}, exterior;
struct Row {
    long long count=0;
    int best=-10000, largest=0;
    vector<int> witness;
};
array<Row,4> rows;
void score(int j,int mixed) {
    int n=int(tri.size());
    // All mixed pairs are tentatively used. Dropping one saves 2
    // and can cost at most 2 * 1 when eligibility is recomputed.
    if(n<5)return;
    int elig=0;
    for(int a=0;a<13;a++) {
        int t=0;
        for(int w:tri)t+=(w>>a)&1;
        if(t>4)return;
    }
    for(int v:tri) {
        int support=v;
        bool passive=true;
        for(int w:tri) if(v!=w && (v&w)) {
            if(pc[v&w]==2){passive=false;break;}
            support |= w;
        }
        elig+=passive && pc[support]<=11;
    }
    int value=6*j+2*mixed+elig-5*n;
    assert(value<=0);
    assert(j>=1 && j<=3);
    auto &r=rows[j];
    r.count++;r.largest=max(r.largest,n);
    if(value>r.best){r.best=value;r.witness=tri;}
    if(value==0){
        assert(n==6 && j==1 && mixed==10 && elig==4);
        assert((tri==vector<int>{7<<9,11<<9,515,524,1072,1216}));
    }
}
// Triangles on the remaining nine points. Each new triple must have
// union >=6 with any two earlier triples, >=8 with any three, >=10 with any four.
void visit(int start,int j,int mixed) {
    score(j,mixed);
    for(int i=start;i<int(exterior.size());i++) {
        int x=exterior[i], dj=0, dm=0;
        bool ok=true;
        for(int a=0;a<int(tri.size()) && ok;a++) {
            int xy=x|tri[a]; dj+=(pc[xy]==4); dm+=(pc[xy]==5);
            for(int b=0;b<a && ok;b++) {
                int xyz=xy|tri[b];
                if(pc[xyz]<6){ok=false;break;}
                for(int c=0;c<b;c++) {
                    int pq=xyz|tri[c];
                    if(pc[pq]<8){ok=false;break;}
                    for(int d=0;d<c;d++)if(pc[pq|tri[d]]<10){ok=false;break;}
                }
            }
        }
        if(ok) {
            tri.push_back(x);
            visit(i+1,j+dj,mixed+dm);
            tri.pop_back();
        }
    }
}
// The other triangles meeting the fixed 4-set have disjoint outside
// pairs. Order their vertices on the 4-set, and rename outside pairs.
void seed(int t,int lo,int mixed) {
    visit(0,1,mixed);
    if(t==4)return;
    for(int a=lo;a<13;a++) {
        int x=(1<<a)|(3<<(2*t)),dm=0;
        for(int w:tri) dm+=pc[w&x]==1;
        tri.push_back(x);
        seed(t+1,a,mixed+dm);
        tri.pop_back();
    }
}
int main(){
    for(int x=1;x<8192;x++)pc[x]=pc[x>>1]+(x&1);
    for(int x=0;x<512;x++)if(pc[x]==3)exterior.push_back(x);
    seed(0,9,0);
    long long total=0;
    for(int j=1;j<=3;j++){
        auto &r=rows[j];total+=r.count;
        cout<<"j="<<j<<" counted="<<r.count<<" largest="<<r.largest<<" max="<<r.best<<" at";
        for(int t:r.witness) {
            cout<<" ";
            for(int a=0;a<13;a++)if(t>>a&1)cout<<"0123456789ABC"[a];
        }
        cout<<"\n";
    }
    cout<<"total="<<total<<"\n";
}
