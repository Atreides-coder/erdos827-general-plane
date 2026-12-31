// Exhaust all extensions of a fixed zero-mark six-table by a new vertex 6.
// The two prescribed new marks have old support masks i,j.
// Pairs of triangles are stored as 256*min(u,v)+max(u,v).
#ifdef NDEBUG
#error "Assertions must be enabled"
#endif
#define ERDOS827_USE_EIGHT
#include "Erdos827EightGlue.cpp"
using Old=array<int,128>; // 5-set masks to comparison codes base 256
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
    bit[5]=64;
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
long long solutions=0;
bool (*on_seven)(const St&)=nullptr;
bool bestcomplete(const St&s){
    int id=0,best=1000;
    for(int u:fallback)if(!s.v[u]){
        int n=0;
        for(int z:choices[u]){St t=s;if(t.add(z)&&++n>=best)break;}
        if(!n)return false;
        if(n<best){best=n;id=u;if(n==1)break;}
    }
    if(!id){
       for(int i=0;i<128;i++)if(pop(i)==5)assert(s.v[idx[i]]);
       solutions++;
       return on_seven&&on_seven(s);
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
bool extend_old_six(const Old&o,const Support&q){
    int marks[8]={},k=0;
    for(int x:q)marks[k++]=x|64;
    for(int i=1;i<256;i++){
        idx[i]=i;
        if(pop(i)==5)for(int j=0;j<k;j++)if((i&marks[j])==marks[j])idx[i]=marks[j];
    }
    int proj[256];fill(proj,proj+256,-1);
    np=0;nodes=tries=0;
    for(int w=0;w<128;w++)if(o[w]){
        int n=0,m=0;
        for(int j=0;j<k;j++)if(!((marks[j]&63)&~w)){n++;m=marks[j];}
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
    for(int i=64;i<128;i++)if(pop(i)==5)if(proj[idx[i]]==-1){
        fallback.push_back(idx[i]);proj[idx[i]]=0;
    }
    stable_sort(fallback.begin(),fallback.end(),[](int a,int b){return pop(a)<pop(b);});
    return search((1ULL<<np)-1,s);
}
Row actrow(const Row&u,const Op&p){
   Row z{};for(int i=0;i<6;i++)z[pos(p[1<<i])]=act(u[i],p);return z;
}
Support tr(Support q,const Op&p){
   for(auto& x:q)x=p[x];sort(q.begin(),q.end());return q;
}
#ifndef ERDOS827_USE_ZEROSIX
int main(){
    initialize_eight();pre();
    int type=-1,d=0;long long sum[2]={};
    for(auto&o:bad[0]){
       vector<Op> stab;bool ok=true;
       for(auto&P:perms){
          auto t=actrow(o,P);
          if(t<o)ok=false;if(t==o)stab.push_back(P);
       }
       if(!ok)continue;
       type++;int n=0,h=0,su[2]={},sa[2]={};cerr<<"row ";for(int e:o)cerr<<a(e)<<"="<<b(e)<<" ";
       cerr<<" stab "<<stab.size()<<endl;
       Old W{};
       for(int i=0;i<6;i++)W[63^(1<<i)]=a(o[i])*256+b(o[i]);
       for(int i:tri)for(int j:tri)if(i<j&&pop(i&j)<=1){
          Support q={i,j};set<Support> g;
          for(auto&P:stab)g.insert(tr(q,P));
          if(q!=*g.begin())continue;
          solutions=0;extend_old_six(W,q);
          n++;d++;if(solutions){h++;su[pop(i&j)]+=g.size();}
          sa[pop(i&j)]+=solutions*g.size();
          cout<<type<<" "<<i<<" "<<j<<" "<<g.size()<<" "<<solutions<<"\n";
          cerr<<i<<" "<<j<<" "<<g.size()<<" "<<solutions<<" N "<<nodes<<endl;
          sum[pop(i&j)]+=solutions*(720/stab.size())*g.size();
       }
       cerr<<"type "<<type<<" orbits="<<n<<" nonempty="<<h<<" supports="<<su[0]<<"+"<<su[1]<<" tables="<<sa[0]<<"+"<<sa[1]<<endl;
    }
    if(d!=66||type!=3||sum[0]!=28925640||sum[1]!=6215040)return 2;
    cerr<<"raw "<<sum[0]<<" "<<sum[1]<<" total "<<sum[0]/10<<" "<<sum[1]/90<<endl;
}

#endif
