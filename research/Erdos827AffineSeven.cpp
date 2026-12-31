// Exclude the 13-point binary affine support by its seven- and eight-sets.
// First six labels form an unmarked cap, label 6 is the fixed outside point.
// The two old marks are 0126 and 3456. No search limits.
#define ERDOS827_USE_ZEROSIX
#include "Erdos827ZeroSix.cpp"
using Perm=array<int,256>;
constexpr int A1=71,A2=120;
vector<Perm> sym;
vector<Old> reps;
vector<Support> pool;
Old renamed(const Old&r,const Perm&P){
    Old a{};
    for(int i=0;i<128;i++)if(r[i]){
        int u=P[r[i]>>8],v=P[r[i]&255];
        a[P[i]]=min(u,v)*256+max(u,v);
    }
    return a;
}
bool collect(const St&s){
    Old r{};
    for(int i=0;i<128;i++)if(pop(i)==5)r[i]=s.v[idx[i]];
    for(auto&P:sym)if(renamed(r,P)<r)return false;
    reps.push_back(r); return false;
}
// K=0..5 is unmarked. Its row is one of the 390 six-point tables.
// For each such row generate all seven-tables with the two specified marks.
void load7(){
    initialize_eight();pre();
    for(auto&P:P8)if(P[128]==128&&((P[A1]==A1&&P[A2]==A2)||(P[A1]==A2&&P[A2]==A1)))sym.push_back(P);
    on_seven=collect;
    for(auto&o:bad[0]){
        Old W{};
        for(int i=0;i<6;i++)W[63^(1<<i)]=a(o[i])*256+b(o[i]);
        extend_old_six(W,{7,56});
    }
    sort(reps.begin(),reps.end());
    assert(adjacent_find(reps.begin(),reps.end())==reps.end());
    cerr<<sym.size()<<" "<<solutions<<" "<<reps.size()<<endl;
    assert(sym.size()==72&&solutions==2892564&&reps.size()==40295);
    on_seven=nullptr;
    cache.clear();
}
// A six-set consisting of five old points and the new point 7.
// The old comparison code fixes its old row and every old mark in it.
Fast* get8(int W,int mark,int z){
    Triple key={W,mark,z};
    if(cache.count(key))return &cache.at(key);
    Fast&p=cache[key];
    int bit[6]={},j=0;
    for(int t=W;t;t&=t-1)bit[j++]=t&-t;
    bit[5]=128;
    int s[64]={};for(int i=1;i<64;i++)s[i]=s[i&(i-1)]|bit[__builtin_ctz(i)];
    auto enc=[&](int u){int v=0;for(int j=0;j<6;j++)if(bit[j]&u)v|=1<<j;return v;};
    auto dec=[&](int t){return s[a(t)]*256+s[b(t)];};
    int row[5]={};
    for(int i=0;i<5;i++){
       int t=idx[s[63^(1<<i)]];
       if(t<128)continue;
       int k=0;for(;k<p.n;k++)if(t==p.var[k])break;
       if(k==p.n){p.var[k]=t;row[k]=i;p.n++;}
    }
    auto &f=c6.at({enc(mark),code(enc(z>>8),enc(z&255)),0});
    for(auto&R:f){
        Row5 Y{};
        for(int k=0;k<p.n;k++){
            int t=dec(R[row[k]]),l=Fast::loc[t];
            p.projection[k]|=1<<l;
            p.key[k][l].push_back(p.data.size());
            Y.q[k]=t;
        }
        p.data.push_back(Y);
    }
    return &p;
}
struct Atlas{int w=0;Fast*p[15]={};};
Atlas memo[21];int n;
void setup(const Support&q){
    Support marks={A1,A2};for(int t:q)marks.push_back(t|128);
    for(int i=1;i<256;i++){
        idx[i]=i;
        if(pop(i)==5)for(int t:marks)if((i&t)==t)idx[i]=t;
    }
    n=0;
    for(int w=0;w<128;w++)if(pop(w)==5){
        int z=0,m=0;
        for(int v:marks)if(!((v&127)&~w)){z++;m=v;}
        if(z>=2)continue;
        Atlas&p=memo[n++];
        p.w=w;
        for(int t:choices[idx[w]])p.p[Fast::loc[t]]=get8(w,m,t);
    }
    sort(memo,memo+n,[](const Atlas&a,const Atlas&b){return a.p[0]->data.size()<b.p[0]->data.size();});
    bool yes[256]={};
    for(int t:marks)yes[t]=true;
    for(int a=0;a<56;a++)for(int b=0;b<56;b++){
        int i=rev8[a],j=rev8[b],u=i|j;
        int t=pop(u);
        range8[i][j]=t>=6?0:(t==5?(idx[u]==u?u:-1):(yes[u]?u:-1));
    }
    fallback.clear();
    bool have[256]={};
    for(int i=0;i<n;i++){
       Fast*p=memo[i].p[0];
       for(int j=0;j<p->n;j++)have[p->var[j]]=true;
    }
    for(int i=128;i<256;i++)if(pop(i)==5&&!have[idx[i]]){fallback.push_back(idx[i]);have[idx[i]]=true;}
    stable_sort(fallback.begin(),fallback.end(),[](int a,int b){return pop(a)<pop(b);});
}
bool accept(const Old&o){
    np=0;
    int proj[256];fill(proj,proj+256,-1);
    for(int i=0;i<n;i++){
        int w=memo[i].w;
        Fast*p=memo[i].p[Fast::loc[o[w]]];
        for(int j=0;j<p->n;j++)if(!(proj[p->var[j]]&=p->projection[j]))return false;
        ft[np++]=p;
    }
    St s;
    for(auto w:o)if(w&&!s.add(w))return false;
    return search((1ULL<<np)-1,s);
}
bool found8(const St&s){
    for(int i=0;i<256;i++)if(pop(i)==5)assert(s.v[idx[i]]);
    return true;
}

void binary_check(){
    // A six-cap inside the 13 vectors numbered 0..12.
    int V[]={1,2,4,6,8,9,0,3,5,7,10,11,12};
    int val[8192]={};
    for(int h=1;h<8192;h++)val[h]=val[h&(h-1)]^V[__builtin_ctz(h)];
    set<int> sums,bis;
    assert(!val[63]);
    for(int i=1;i<64;i++)if(pop(i)==2)assert(sums.insert(val[i]).second);
    assert(sums.size()==15);
    for(int i=64;i<8192;i*=2){
       Support p;
       for(int j:tri)if(!val[i|j])p.push_back(j);
       assert(p.size()==2&&(p[0]^p[1])==63);
       assert(bis.insert(p[0]).second);
    }
}
int main(){
    load7();binary_check();
    vector<int> counts(reps.size());
    on_seven=found8;
    int choices_tested=0;
    for(int c:tri)if(c<32&&c!=7){
        int e=7^c;
        if(pop(e)==4)e^=63;
        assert(pop(e)==2);
        setup({c,63^c,64|e});
        int k=0;for(int i=0;i<reps.size();i++)if(accept(reps[i])){counts[i]++;k++;}
        cout<<c<<" "<<(63^c)<<" "<<e<<" "<<k<<"\n";
        choices_tested++;
    }
    assert(choices_tested==9);
    vector<int> hist(10);
    for(int k:counts)hist.at(k)++;
    for(int k=0;k<=9;k++)cout<<"degree "<<k<<" "<<hist[k]<<"\n";
    assert(hist==vector<int>({20537,15888,3494,363,12,1,0,0,0,0}));
}
