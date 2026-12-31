// Six distinct 5-sets on 13 labels with pairwise intersection <= 2.
// Compile with assertions enabled. No geometric assumptions enter this check.
#ifdef NDEBUG
#error Enable assertions for verification
#endif
#include <algorithm>
#include <array>
#include <cassert>
#include <iostream>
using namespace std;
using Family=array<int,6>;
int sizeOf(int mask){return __builtin_popcount((unsigned)mask);}
long long tested=0,grids=0,compact=0;
int minimumCount=21;
bool isGrid(const Family &a){
    // Fix the row through a[0] and identify its two partners.
    int row[3]={a[0]},col[3]={},r=1,c=0;
    for(int j=1;j<6;j++){
        int n=sizeOf(a[0]&a[j]);
        if(n==2 && r<3)row[r++]=a[j];
        else if(n==1 && c<3)col[c++]=a[j];
        else return false;
    }
    int u=row[0]&row[1]&row[2],v=col[0]&col[1]&col[2];
    if(sizeOf(u)!=2||sizeOf(v)!=2||(u&v))return false;
    int seen=u|v;
    for(int x:row)for(int y:col){
        if(sizeOf(x&y)!=1||(x&y&seen))return false;
        seen|=x&y;
    }
    return seen==8191;
}
// For every edge of the intersection graph build the actual 18 pentads.
// The mask at W records exactly which edges use it. Clear only touched entries.
long long disjoint=0, twice=0;
void windows(const Family &a, bool grid){
    static int used[8192];
    int seen[15*18], n=0, t=0, conflict[15]={};
    for(int i=0;i<6;i++)for(int j=0;j<i;j++){
        int L=a[i]&a[j];
        if(sizeOf(L)!=2)continue;
        int D=a[i]^L,E=a[j]^L;
        int count=0;
        for(int l=L;l;l&=l-1)for(int d=D;d;d&=d-1)for(int e=E;e;e&=e-1){
            int W=(l&-l)|(D^(d&-d))|(E^(e&-e));
            assert(sizeOf(W)==5 && !(used[W]&(1<<t)));
            if(!used[W])seen[n++]=W;
            for(int b=used[W];b;b&=b-1){
                conflict[t]|=b&-b;
                conflict[__builtin_ctz((unsigned)b)]|=1<<t;
            }
            used[W]|=1<<t;
            ++count;
        }
        assert(count==18);
        ++t;
    }
    if(grid)assert(t==6 && n==108);
    bool ok=false;
    for(int i=0;i<t&&!ok;i++)for(int j=0;j<i&&!ok;j++){
        if(conflict[i]&(1<<j))continue;
        int lower=(1<<j)-1;
        ok=(lower&~(conflict[i]|conflict[j]))!=0;
    }
    if(ok)++disjoint;
    else{
        // If three disjoint lists are unavailable, look for six lists
        // using every pentad at most twice.
        for(int q=(1<<t)-1;q>0;q--){
            if(sizeOf(q)!=6)continue;
            int k=0;
            for(;k<n;k++)if(sizeOf(used[seen[k]]&q)>2)break;
            if(k==n){ok=true;break;}
        }
        assert(ok);
        ++twice;
    }
    for(int i=0;i<n;i++)used[seen[i]]=0;
}
void inspect(const Family &a){
    ++tested;
    int pairs=0,shortTriples=0;
    for(int i=0;i<6;i++)for(int j=0;j<i;j++){
        pairs+=sizeOf(a[i]&a[j])==2;
        for(int k=0;k<j;k++)if(sizeOf(a[i]|a[j]|a[k])<=10){
            int common=sizeOf(a[i]&a[j]&a[k]);
            int s=sizeOf(a[i]&a[j])+sizeOf(a[i]&a[k])+sizeOf(a[j]&a[k]);
            assert((s==5 && common==0)||(s==6 && common<=1));
            ++shortTriples;
        }
    }
    assert(pairs>=6);
    windows(a,isGrid(a));
    if(isGrid(a)){
        assert(shortTriples==0);
        ++grids;
    }else{
        assert(shortTriples>=2);
        minimumCount=min(minimumCount,shortTriples);
        ++compact;
    }
}
void extend(Family &a,int n,int last){
    if(n==6){inspect(a);return;}
    // Equal adjacent columns of the prefix can be permuted.
    int sym=0;
    for(int j=1;j<13;j++){
        bool same=true;
        for(int i=0;i<n;i++)if(((a[i]>>j)^(a[i]>>(j-1)))&1)same=false;
        if(same)sym|=1<<j;
    }
    // All five-bit masks in increasing order, via the next equal-weight word.
    for(int x=31;x<8192;){
        if(x>last && !(x&sym&~(x<<1))){
            int i=0;
            for(;i<n;i++)if(sizeOf(a[i]&x)>2)break;
            if(i==n){a[n]=x;extend(a,n+1,x);}
        }
        int l=x&-x,y=x+l;
        x=(((x^y)/l)>>2)|y;
    }
}
int main(){
    Family a{};
    extend(a,0,0);
    cout<<"Checked "<<tested<<", grids "<<grids<<", other "<<compact
        <<", minimum short triples outside grids "<<minimumCount<<endl;
    cout<<"Disjoint lists "<<disjoint<<", six with multiplicity <=2 "<<twice<<endl;
    assert(disjoint+twice==tested);
    assert(tested==2233921 && grids>0 && minimumCount==2);
}
