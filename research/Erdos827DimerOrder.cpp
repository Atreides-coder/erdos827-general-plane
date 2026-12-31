// Exhaustive comparison at a single radius in two repeated replacements.
// C++17.  No coordinates or floating point arithmetic are used.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdio>
using namespace std;

// Opposite directions have indices differing by 8. Empty slots are allowed.
// The two blocks of four symbols have order p,s,q,t and P,S,Q,T.
array<int,8> a{};
int gap(int j,int i) { return (a[j]+16-a[i])%16; }

// Is k strictly on the shorter circular interval between i and j?
bool arc(int i,int j,int k) {
    assert(gap(i,j)!=8);
    if(gap(j,i)>8) swap(i,j);
    return gap(k,i)>0 && gap(k,i)<gap(j,i);
}
// Proper crossing, including point-chord and coincident-endpoint tests.
bool crossing(int i,int j,int k,int l) {
    if(a[i]==a[k] || a[j]==a[k] || a[i]==a[l] || a[j]==a[l]) return false;
    bool v=arc(i,j,k)!=arc(i,j,l);
    assert(v==(arc(k,l,i)!=arc(k,l,j)));
    return v;
}
// Norm of u_i+u_j+u_k strictly below 1.
bool small(int i,int j,int k) {
    int x=gap(i,j), y=gap(j,k), z=gap(k,i);
    return (x>0 && x<8 && y>0 && y<8 && z>0 && z<8)
        || (x>8 && y>8 && z>8);
}
bool admissible() {
    for(int b: {0,4}) {
        if(a[b+2]==a[b+3] || gap(b+2,b+3)==8) return false;
        for(int i: {b,b+1}) for(int j: {b+2,b+3}) {
            if(gap(i,j)==8) return false;
            if(a[i^4]==a[j]) return false;
        }
    }
    if(a[0]==a[4] || a[1]==a[5]) return false;
    if(gap(0,1)==8 && gap(4,5)==8) return false;
    if((a[2]==a[6] && a[3]==a[7]) || (a[2]==a[7] && a[3]==a[6]))
        if(a[0]!=a[5] || a[1]!=a[4]) return false;
    return true;
}
bool balance() {
    int c[8]={};
    for(int i=0;i<8;i++) c[a[i]%8]+=((i<4)==(a[i]<8))?1:-1;
    int f=0;
    for(int k:c) f-=k;
    int last=f, changes=0;
    for(int k:c) {
        f+=2*k;
        if(f*last<0) changes++;
        if(f) last=f;
    }
    return !last || changes>=2;
}

uint64_t total=0, geom=0, accepted=0, tight=0;
int least[3][5]={{99,99,99,99,99},{99,99,99,99,99},{99,99,99,99,99}};
void test() {
    total++;
    if(!admissible()) return;
    geom++;
    if(!balance()) return;
    accepted++;
    // I = triangles with both tips. X = exactly one tip and a mixed pair.
    // B = one whole base and one end of the other base.
    int I=0,X=0,B=0,H=0;
    for(int b: {0,4}) {
        for(int i: {b+2,b+3}) {
            if(gap(b,b+1)!=8)
                I+=small(b+1,b+2,b+3)!=small(b,b+1,i^1);
            B+=arc(b,i,b^4)!=arc(b+1,i^1,(b+1)^4);
        }
    }
    for(int i: {2,3}) for(int j: {6,7}) {
        H+=a[i]==a[j];
        X+=crossing(0,i,4,j);
        X+=crossing(1,i^1,5,j^1);
    }
    assert(0<=H && H<=2);
    least[H][I]=min(least[H][I],X+B);
    assert(I+X+B>=2 && (H==2 || I+X+B>=3));
    if(I+X+B==2) {
        tight++;
        assert(a[0]==a[5] && a[1]==a[4]);
        assert(I==2 || X==2 || B==2);
    }
}
// Each part is one occupied unoriented line. The first contains p.
// All signs except p are free. Ties are parts with at least two members.
void visit(unsigned todo,int k) {
    if(!todo) {
        for(int signs=0; signs<256; signs+=2) {
            for(int i=0;i<8;i++) a[i]=(a[i]%8)+8*((signs>>i)&1);
            test();
        }
        return;
    }
    for(unsigned s=todo; s; s=(s-1)&todo) {
        if(k==0 && !(s&1)) continue;
        for(int i=0;i<8;i++) if(s&(1u<<i)) a[i]=k;
        visit(todo^s,k+1);
    }
}
int main() {
    visit(255,0);
    assert(total==12107008 && geom==4210232 && accepted==440144 && tight==48);
    printf("all %llu, admissible %llu, balanced-test %llu, two lower %llu\n",
      (unsigned long long)total,(unsigned long long)geom,
      (unsigned long long)accepted,(unsigned long long)tight);
    for(int h=0;h<3;h++) {
        printf("H=%d, min X+B by I=0..4  ",h);
        for(int i=0;i<=4;i++) printf("%3d",least[h][i]);
        puts("");
    }
}
