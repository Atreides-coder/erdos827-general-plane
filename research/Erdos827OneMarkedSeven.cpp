// One-mark seven-point systems. Each mask t is sum of 1<<i for i in t.
// An old seven-set is 0..6. In the eight-point search, the new vertex is 7.
// For a fixed old table test every support by finding its first full eight-table.
// Then combine six disjoint supports. The first-table closure test is only
// constructive: failing this last test does not rule out other eight-tables.
#ifdef NDEBUG
#error "Assertions must be enabled"
#endif
#define ERDOS827_USE_EIGHT
#include "Erdos827EightGlue.cpp"
using Old=array<int,128>; // 5-set masks to comparison codes base 256
vector<Old> olds;
vector<Support> pool[8];
vector<array<int,256>> aut;
Old transform7(const State&s,const array<int,256>&P){
    Old t{};
    for(int x=0;x<128;x++)if(pop(x)==2){
       int v=s.w[x];
       int a=P[e1(v)],b=P[e2(v)];
       t[127^P[x]]=min(a,b)*256+max(a,b);
    }
    return t;
}
// All old triples other than those contained in 0123. A common intersection
// with 0123 would leave a mark-free seven-set after deletion.
void gen(Support&q,int last){
    int k=q.size();
    if(k>=3){
       int meet=15;for(int x:q)meet&=x;
       if(!meet)pool[k].push_back(q);
    }
    for(int x:triangles)if(x>last&&(x&112)){
       bool ok=true;for(int v:q)if(pop(x&v)>1)ok=false;
       if(ok){q.push_back(x);gen(q,x);q.pop_back();}
    }
}
void prepare7(){
    initialize_eight();
    for(auto&P:P8)if(P[128]==128&&P[3]==3&&P[12]==12)aut.push_back(P);
    map<Old,int> A;
    for(auto&s:K7[1]){
        Old a=transform7(s,aut[0]);
        for(auto&p:aut)a=min(a,transform7(s,p));
        A[a]++;
    }
    assert(aut.size()==24&&A.size()==14);
    int l=0;
    for(auto&[x,c]:A){
        olds.push_back(x);cout<<"O "<<l++<<" "<<c;
        for(int z:x)if(z)cout<<" "<<(z>>8)<<" "<<(z&255);
        cout<<"\n";
    }
    Support q;
    gen(q,0);
    for(int k=3;k<8;k++)cerr<<"k "<<k<<" count "<<pool[k].size()<<endl;
}
struct Row5{
   array<int,5> q;
};
// Each table has one fixed old row, and at most five remaining variables.
// Index each variable by the comparison in its list of 6 or 15 choices.
struct Fast{
   int n=0,var[5]={}, projection[5]={};
   vector<Row5> data;
   vector<int> key[5][15];
   bool viable(const St&s,int stop,vector<int>&hit){
       int id=-1,cost=10000,need[5];
       for(int j=0;j<n;j++)if((need[j]=s.v[var[j]])){
           int i=loc[need[j]];
           int k=key[j][i].size();if(!k)return false;
           if(k<cost){cost=k;id=j;}
       }
       if(id==-1){
           if(data.empty())return false;
           if(data.size()>=stop)hit.push_back(-1);
           else{hit.resize(data.size());iota(hit.begin(),hit.end(),0);}
           return true;
       }
       for(int t:key[id][loc[need[id]]]){
           auto &u=data[t].q;int j=0;
           for(;j<n;j++)if(need[j]&&u[j]!=need[j])break;
           if(j==n){
               hit.push_back(t);if(hit.size()>=stop)break;
           }
       }
       return !hit.empty();
   }
   static int loc[65536];
};
int Fast::loc[65536];
using Triple=array<int,3>;
map<Triple,Fast> cache;
map<Triple,vector<Row>> c6;
void pre(){
    for(auto&[u,C]:choices){
        int i=0;for(int e:C)Fast::loc[e]=i++;
    }
    for(auto&fl:bad)for(auto&row:fl){
       int mark=0;for(int z:row)if(pop(a(z)|b(z))==4)mark=a(z)|b(z);
       c6[{mark,row[5],0}].push_back(row);
    }
}
// The restriction of the mark list to W+x is fully determined by the
// one mark (zero means none). Hence this cache key needs no other old data.
Fast* get(int W,int mark,int z){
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
       if(t==15)continue;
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
Fast *ft[21]; int np=0;
bool bestcomplete(const St&s){
    ++nodes;
    int id=0,best=1000;
    for(int u:fallback)if(!s.v[u]){
        int n=0;
        for(int z:choices[u]){St t=s;if(t.add(z)&&++n>=best)break;}
        if(!n)return false;
        if(n<best){best=n;id=u;if(n==1)break;}
    }
    if(!id){
       for(int i=1;i<256;i++)if(pop(i)==5)assert(s.v[idx[i]]);
       return on_solution(s);
    }
    for(int z:choices[id]){
       St t=s;if(t.add(z)&&bestcomplete(t))return true;
    }
    return false;
}
bool search(U rem,const St&s){
    ++nodes;
    if(!rem)return bestcomplete(s);
    int low=10000,idx=-1;
    vector<int> opt;
    for(U v=rem;v;v&=v-1){
        int j=__builtin_ctzll(v);
        vector<int> q;
        if(!ft[j]->viable(s,low,q))return false;
        if(q[0]==-1)continue;
        if(q.size()<low){idx=j;opt=std::move(q);low=opt.size();if(low==1)break;}
    }
    Fast&t=*ft[idx];
    for(int i:opt){
        St a=s;int j=0;tries++;
        for(;j<t.n;j++)if(!a.add(t.data[i].q[j]))break;
        if(j==t.n&&search(rem^(1ULL<<idx),a))return true;
    }
    return false;
}
bool test8(const Old&o,const Support&q){
    int marks[8]={15},k=1;
    for(int x:q)marks[k++]=x|128;
    for(int i=1;i<256;i++){
        idx[i]=i;
        if(pop(i)==5)for(int j=0;j<k;j++)if((i&marks[j])==marks[j])idx[i]=marks[j];
    }
    int proj[256];fill(proj,proj+256,-1);
    np=0;nodes=tries=0;
    for(int w=0;w<128;w++)if(o[w]){
        int n=0,m=0;
        for(int j=0;j<k;j++)if(!((marks[j]&127)&~w)){n++;m=marks[j];}
        if(n>=2)continue;
        Fast*p=get(w,m,o[w]);
        for(int j=0;j<p->n;j++)if(!(proj[p->var[j]]&=p->projection[j]))return false;
        ft[np++]=p;
    }
    bool yes[256]={};
    for(int j=0;j<k;j++)yes[marks[j]]=true;
    for(int a=0;a<56;a++)for(int b=0;b<56;b++){
        int i=rev8[a],j=rev8[b],u=i|j;
        int t=pop(u);
        range8[i][j]=t>=6?0:(t==5?(idx[u]==u?u:-1):(yes[u]?u:-1));
    }
    St s;
    for(auto w:o)if(w&&!s.add(w))return false;
    fallback.clear();
    for(int i=128;i<256;i++)if(pop(i)==5)if(proj[idx[i]]==-1){
        fallback.push_back(idx[i]);proj[idx[i]]=0;
    }
    stable_sort(fallback.begin(),fallback.end(),[](int a,int b){return pop(a)<pop(b);});
    return search((1ULL<<np)-1,s);
}
using Eq=vector<pair<int,int>>;
map<U,Eq> sol;
Eq cur;
bool found(const St&s){
    cur.clear();
    for(int i=0;i<56;i++)if(__builtin_ctzll(s.C[i])!=i)
       cur.emplace_back(rev8[i],rev8[__builtin_ctzll(s.C[i])]);
    return true;
}
struct Full{
    int nx[8192];int done[8192]={};
    Full(){iota(nx,nx+8192,0);}
    bool solve13(const vector<U>&q,bool report=false){
       for(int j=0;j<q.size();j++)for(auto[u,v]:sol[q[j]]){
          auto shift=[&](int a){return (a&127)|((a&128)<<j);};
          int a=shift(u),b=shift(v);bool in=false;
          int z=a;do{if(z==b){in=true;break;}z=nx[z];}while(z!=a);
          if(in)continue;
          int x=a;
          do{
             int y=b;
             do{
                int support=x|y;
                if(pop(support)==4){
                    for(int t=(8191^support);t;t&=t-1)if(done[support|(t&-t)]++)return false;
                }
                if(pop(support)==5&&done[support]++)return false;
                y=nx[y];
             }while(y!=b);
             x=nx[x];
          }while(x!=a);
          swap(nx[a],nx[b]);
       }
       if(report){
         int n=0;for(auto m:done)n+=m;
         cerr<<" closed windows "<<n<<"\n";
         for(int j=0;j<6;j++){
            cout<<"X "<<7+j;
            for(U x=q[j];x;x&=x-1)cout<<" "<<triangles[__builtin_ctzll(x)];
            cout<<"\n";
         }
         for(int z=0;z<8192;z++)if(nx[z]!=z){
            bool odd=false;int v=nx[z];while(v!=z){if(v<z){odd=true;break;}v=nx[v];}
            if(!odd){cout<<"C "<<z;v=nx[z];while(v!=z){cout<<" "<<v;v=nx[v];}cout<<"\n";}
         }
         cout<<"N "<<n<<"\n";
       }
       return true;
    }
};
long long packs=0,five=0,hits=0,exact=0;
vector<U> first;
void countpack(const vector<U>&v,vector<U>&q){
    if(q.size()==6){
       bool f=true;for(auto a:q)if(__builtin_popcountll(a)!=5)f=false;
       packs++;five+=f;
       Full c;
       if(c.solve13(q)){
          hits++;exact+=f;
          if(first.empty()&&f)first=q;
       }
       return;
    }
    int left=6-q.size();
    for(int i=0;i+left<=v.size();i++){
        if(__builtin_popcountll(v[i])*left>31)break;
        vector<U>w;
        for(int j=i+1;j<v.size();j++)if(!(v[j]&v[i]))w.push_back(v[j]);
        q.push_back(v[i]);countpack(w,q);q.pop_back();
    }
}
#ifndef ERDOS827_USE_ONE
int main(){
    prepare7();pre();on_solution=found;
    for(int l=0;l<olds.size();l++){
        vector<U> v;
        sol.clear();
        cerr<<"row "<<l<<" ";cout<<"R "<<l<<"\n";
        for(int k=3;k<8;k++){
            int h=0;
            for(auto&q:pool[k])if(test8(olds[l],q)){
                U z=0;for(int j:q)z|=1ULL<<index7[j];
                sol[z]=cur;v.push_back(z);h++;cout<<"L";
                for(int j:q)cout<<" "<<j;cout<<endl;
            }
            cerr<<" "<<h;
        }
        packs=hits=five=exact=0;first.clear();vector<U> chosen;countpack(v,chosen);
        cerr<<" all "<<packs<<" fives "<<five<<" closures "<<hits<<" cfive "<<exact<<endl;
        assert(!first.empty()); Full c;assert(c.solve13(first,true));
    }
}
#endif
