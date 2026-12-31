// Eight-point transitive consistency search. Compile with assertions enabled.
// Usage: /tmp/eight_glue [maximum number of marks, default 4] [node limit].
// Without a limit the search is exhaustive for a support until the first hit.
#define ERDOS827_USE_SEVEN
#include "Erdos827SevenGlue.cpp"
using Support=vector<int>;
int col[256],rev8[56],range8[256][256];
struct St{
    int v[256]={};U C[56];
    St(){for(int i=0;i<56;i++)C[i]=1ULL<<i;}
    bool add(int z){
        int x=col[z>>8],y=col[z&255];U a=C[x], b=C[y];
        if(a==b)return true;
        for(U i=a;i;i&=i-1)for(U j=b;j;j&=j-1){
            int u=rev8[__builtin_ctzll(i)], w=rev8[__builtin_ctzll(j)];
            int t=range8[u][w];
            if(t<0)return false;
            if(!t)continue;
            int k=min(u,w)*256+max(u,w);
            if(v[t]&&v[t]!=k)return false;
            v[t]=k;
        }
        for(U i=a|b;i;i&=i-1)C[__builtin_ctzll(i)]=a|b;
        return true;
    }
};
struct Tab{
  int n=0;
  vector<int> var;
  vector<vector<int>> list;
  vector<map<int,vector<int>>> index;
  void finish(){
    n=list.size();assert(n);
    index.resize(var.size());
    for(int j=0;j<n;j++)for(int i=0;i<var.size();i++)index[i][list[j][i]].push_back(j);
  }
  vector<int> domain(const St&s,int stop){
    vector<int> hit;
    int id=-1,sz=1000000;
    int g[24],k=0;
    for(int i=0;i<var.size();i++)if(s.v[var[i]]){
        int val=s.v[var[i]];
        auto it=index[i].find(val);
        if(it==index[i].end())return hit;
        if(it->second.size()<sz){id=i;sz=it->second.size();}
        g[k++]=i;
    }
    if(!k){
       if(n<stop){
          hit.resize(n);iota(hit.begin(),hit.end(),0);
       }else hit.push_back(-1);
       return hit;
    }
    for(int j:index[id].at(s.v[var[id]])){
       bool ok=true;
       for(int i=0;i<k;i++)if(list[j][g[i]]!=s.v[var[g[i]]]){ok=false;break;}
       if(ok){
           hit.push_back(j);if(hit.size()>=stop)break;
       }
    }
    return hit;
  }
};
vector<Tab> tabs;
int idx[256];
void low(int mask,int mark,Tab&T){
    int r[128]={};int n=pop(mask);
    int t[7],q=0;
    if(mark){
        for(int k:{mark,mask^mark})for(;k;k&=k-1)t[q++]=k&-k;
    }else for(int k=mask;k;k&=k-1)t[q++]=k&-k;
    for(int i=1;i<128;i++)if(i<(1<<n))r[i]=r[i&(i-1)]|t[__builtin_ctz(i)];
    int r0[128];copy(r,r+128,r0);
    vector<int> submask;
    set<int> seen;
    for(int i=1;i<(1<<n);i++)if(pop(i)==5&&seen.insert(idx[r[i]]).second){
       T.var.push_back(idx[r[i]]);submask.push_back(i);
    }
    auto re=[&](int x,int y){return min(r[x],r[y])*256+max(r[x],r[y]);};
    if(n==6){
        for(auto&z:bad[!!mark]){
           if(mark){
              int e=z[4];if((a(e)|b(e))!=15)continue;
           }
           vector<int> u;
           for(int i:submask){
              int e=z[pos(63^i)];u.push_back(re(a(e),b(e)));
           }
           T.list.push_back(u);
        }
        if(T.list.size()!=(mark?3432:390)){cerr<<"invalid 6-table "<<mask<<" "<<mark<<" "<<T.list.size()<<endl;exit(2);}
    }else{
       for(auto&k:K7[!!mark]){
         for(int m=0;m<(mark?24:1);m++){
           vector<int> u;
           for(int i:submask){
              int x=0;for(int j=0;j<7;j++)if(r[1<<j]&r0[i])x|=1<<j;
              int e=k.w[127^x];u.push_back(re(e1(e),e2(e)));
           }
           T.list.push_back(u);
           if(mark)next_permutation(t,t+4);
           for(int i=1;i<128;i++)r[i]=r[i&(i-1)]|t[__builtin_ctz(i)];
         }
       }
       sort(T.list.begin(),T.list.end());
       T.list.erase(unique(T.list.begin(),T.list.end()),T.list.end());
       // FanoPacking can pin the old seven labels to one of the 30 systems.
       if(T.list.size()!=(mark?1728:K7[0].size())){cerr<<"invalid 7-table "<<mask<<" "<<mark<<" "<<T.list.size()<<endl;exit(2);}
    }
    T.finish();
}
long long nodes=0,tries=0,cap=9223372036854775807LL;
vector<int> fallback;
map<int,vector<int>> choices;
bool (*on_solution)(const St&)=nullptr;
bool complete(const St&s){
    if(++nodes>cap)return true;
    for(int u:fallback)if(!s.v[u]){
        for(int z:choices[u]){
            St t=s;
            if(t.add(z)&&complete(t))return true;
        }
        return false;
    }
    for(int i=1;i<256;i++)if(pop(i)==5)assert(s.v[idx[i]]);
    if(on_solution)return on_solution(s);
    cerr<<"classes";
    for(int i=0;i<56;i++)if(i==__builtin_ctzll(s.C[i])&&__builtin_popcountll(s.C[i])>1){
        cerr<<" [";
        for(U u=s.C[i];u;u&=u-1)cerr<<" "<<rev8[__builtin_ctzll(u)];
        cerr<<"]";
    }
    cerr<<" ";
    return true;
}
bool solve(U rem,const St&s){
    if(++nodes>cap)return true;
    if(!rem)return complete(s);
    vector<int> best;int b=-1,kmin=100000;
    for(U i=rem;i;i&=i-1){
       int j=__builtin_ctzll(i);
       auto A=tabs[j].domain(s,kmin);
       if(A.empty())return false;
       if(A[0]==-1) continue;
       if(A.size()<kmin){b=j;kmin=A.size();best=std::move(A);if(kmin==1)break;}
    }
    Tab &T=tabs[b];
    for(int i:best){
       St u=s;bool ok=true;
       tries++;
       for(int e:T.list[i])if(!u.add(e)){ok=false;break;}
       if(ok&&solve(rem^(1ULL<<b),u))return true;
    }
    return false;
}
bool check(const Support&q){
    for(int i=1;i<256;i++){
        idx[i]=i;
        if(pop(i)==5)for(int z:q)if((i&z)==z)idx[i]=z;
    }
    for(int a=0;a<56;a++)for(int b=0;b<56;b++){
        int i=rev8[a],j=rev8[b],u=i|j;
        int t=pop(u);
        range8[i][j]=t>=6?0:(t==5?(idx[u]==u?u:-1):(find(q.begin(),q.end(),u)!=q.end()?u:-1));
    }
    tabs.clear();nodes=tries=0;
    for(int n:{7,6})for(int mask=0;mask<256;mask++)if(pop(mask)==n){
        int count=0,mark=0;
        for(int z:q)if((mask&z)==z){count++;mark=z;}
        if(count>=2)continue;
        if(n==6){
            bool seen=false;
            for(int m=1;m<256;m*=2)if(!(m&mask)){
                int k=0;for(int z:q)if(((mask|m)&z)==z)k++;
                if(k<2)seen=true;
            }
            if(seen)continue;
        }
        tabs.emplace_back();low(mask,mark,tabs.back());
    }
    set<int> cells;for(int i=1;i<256;i++)if(pop(i)==5)cells.insert(idx[i]);
    for(auto&T:tabs)for(int z:T.var)cells.erase(z);
    fallback.assign(cells.begin(),cells.end());
    return solve((1ULL<<tabs.size())-1,St());
}
vector<array<int,256>> P8;
Support canonical(const Support& q){
    Support best;
    Support z(q.size());
    for(const auto&P:P8){
        z.clear();
        for(int a:q)z.push_back(P[a]);
        sort(z.begin(),z.end());
        if(best.empty()||z<best)best=z;
    }
    return best;
}
set<Support> extend(const set<Support>& layers){
    set<Support> nxt;
    for(auto&q:layers)for(int k=0;k<256;k++)if(pop(k)==4){
        bool ok=true;
        for(int a:q)if(pop(k&a)>2){ok=false;break;}
        if(!ok)continue;
        Support z=q;z.push_back(k);nxt.insert(canonical(z));
    }
    return nxt;
}
void initialize_eight(){
    prepare();test({});Nmark=1;test({paircode(7,11)});
    assert(K7[0].size()==30 && K7[1].size()==288);
    int t=0;for(int i=0;i<256;i++)if(pop(i)==3){col[i]=t;rev8[t++]=i;}
    for(int a=0;a<56;a++)for(int b=0;b<a;b++){
        int i=rev8[a],j=rev8[b],u=i|j;
        if(pop(u)<=5)choices[u].push_back(min(i,j)*256+max(i,j));
    }
    array<int,8> p={0,1,2,3,4,5,6,7};do{
        array<int,256> P{};
        for(int x=1;x<256;x++)P[x]=P[x&(x-1)]|(1<<p[__builtin_ctz(x)]);
        P8.push_back(P);
    }while(next_permutation(p.begin(),p.end()));
}
#ifndef ERDOS827_USE_EIGHT
int main(int argc,char**argv){
    int maxm=argc>1?stoi(argv[1]):4;
    if(argc>2)cap=stoll(argv[2]);
    assert(0<=maxm&&maxm<=5);
    initialize_eight();
    int counts[]={1,1,3,7,18,36};
    set<Support> S={Support{}};
    for(int m=0;m<=maxm;m++){
        if(m)S=extend(S);
        assert(int(S.size())==counts[m]);
        for(const Support&q:S){
            bool hit=check(q);
            cerr<<"m="<<m<<" ";for(int i:q)cerr<<i<<" ";
            cerr<<" "<<(hit?(nodes>cap?"cap":"hit"):"closed")<<" nodes "<<nodes<<" attempts "<<tries<<endl;
        }
    }
}

#endif

