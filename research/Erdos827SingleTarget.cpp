// C++20, assertions on.  Complete the six windows containing all three outsiders.
#include <array>
#include <cassert>
#include <algorithm>
#include <bit>
#include <iostream>
#include <map>
#include <numeric>
#include <set>
#include <vector>
#ifdef NDEBUG
#error Assertions required
#endif
using namespace std;
constexpr int N=127;
using Key=array<int,6>;
using Table=array<int,21>;
int code(int a,int b) {return min(a,b)*128+max(a,b);}
int leftTri(int c) {return c>>7;}
int rightTri(int c) {return c&127;}
int support(int c) {return leftTri(c)|rightTri(c);}
vector<int> tri,win,extra,six[128],options[128];
struct State{
    int row[128]={};
    int label[128];
    State() {iota(label,label+128,0);}
    bool put(int w,int z){
        if(row[w] && row[w]!=z) return false;
        row[w]=z;return true;
    }
    bool add(int z){
        int x=label[leftTri(z)],y=label[rightTri(z)];
        if(x==y)return true;
        for(int a:tri)if(label[a]==x)
        for(int b:tri)if(label[b]==y){
            int u=a|b,e=code(a,b);
            if(popcount(unsigned(u))==5){
                if(!put(u,e))return false;
            }else if(popcount(unsigned(u))==4){
                for(int r=N^u;r;r&=r-1)if(!put(u|(r&-r),e))return false;
            }
        }
        for(int t:tri)if(label[t]==y)label[t]=x;
        return true;
    }
    bool valid() const {
        for(int i=0;i<7;i++){
            int edges[6],n=0;
            for(int w:six[i])if(row[w])edges[n++]=row[w];
            if(n<=4)continue;
            // Local unions among just the assigned rows of this six-set.
            int from[6],to[6],r=0;
            for(int j=0;j<n;j++){
                int a=leftTri(edges[j]), b=rightTri(edges[j]);
                for(int k=0;k<r;k++){
                    if(a==from[k])a=to[k];
                    if(b==from[k])b=to[k];
                }
                if(a==b)continue;
                from[r]=a;to[r]=b;
                if(++r>4)return false;
            }
        }
        return true;
    }
};
set<Table> complete;
map<int,int> histogram;
map<Key,set<int>> shared;
void extend(const State&s){
    for(int w:extra)if(!s.row[w]){
        for(int e:options[w]){
            State t=s;
            if(t.add(e)&&t.valid())extend(t);
        }
        return;
    }
    set<int>marks;
    Table T{};int k=0;
    for(int w:win){
        int e=s.row[w];assert(e);
        T[k++]=e;
        if(popcount(unsigned(support(e)))==4)marks.insert(support(e));
    }
    assert(k==21 && complete.insert(T).second);
    histogram[marks.size()]++;
    if(marks.size()<2)return;
    Key K{};int t=0;
    for(int w:six[4])K[t++]=s.row[w];
    assert(t==6);
    auto& forced=shared[K];
    // The common six-set omits 4. Keep all possible marks using 4.
    int mask=0;
    for(int u:marks)if(u&16)mask|=1;
    assert(mask);
    if(forced.empty()){
        for(int u:marks)if(u&16)forced.insert(u);
    }else{
        for(auto it=forced.begin();it!=forced.end();){
            if(!marks.count(*it))it=forced.erase(it);else ++it;
        }
        assert(!forced.empty());
    }
}
int main(){
    for(int i=0;i<=N;i++)if(popcount(unsigned(i))==3)tri.push_back(i);
    for(int w=0;w<=N;w++)if(popcount(unsigned(w))==5){
        win.push_back(w);
        for(int i=0;i<7;i++)if(!(w&(1<<i)))six[i].push_back(w);
        if((w&112)==112)extra.push_back(w);
        for(int i:tri)if(!(i&~w))for(int j:tri)if(i<j&&!(j&~w))
            options[w].push_back(code(i,j));
        assert(options[w].size()==45);
    }
    assert(extra.size()==6);
    int ix,n,count=0,valid=0;
    while(cin>>ix>>n){
        assert(ix==count++);
        State s;
        for(int j=0;j<n;j++){
            int v;cin>>v;
            assert(cin && s.add(v));
        }
        for(int w:win)if((w&112)!=112)assert(s.row[w]);
        if(s.valid()){
            valid++;
            extend(s);
        }
    }
    cout<<"starts "<<count<<" rank-pass "<<valid<<" distinct completions "<<complete.size()<<"\n";
    for(auto [m,n]:histogram)cout<<"marks "<<m<<" tables "<<n<<"\n";
    for(auto&[K,S]:shared){
        cout<<"common";
        for(int e:K)cout<<" "<<leftTri(e)<<"="<<rightTri(e);
        cout<<" forced marks";
        assert(!S.empty());
        for(int u:S)cout<<" "<<u;
        cout<<"\n";
    }
    assert(count==684 && valid==666 && complete.size()==447 && shared.size()==2);
}
