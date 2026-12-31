// Single-mark seven-set: rule out all six-extension supports on 13 points.
// All truncations below keep a possible extension. No input files needed.
#define ERDOS827_USE_ONE
#include "Erdos827OneMarkedSeven.cpp"
using Hint=array<int,6>;
using Table=array<int,128>;
using List=vector<int>;
using Blocks=vector<List>;
using Word=unsigned long long;
struct CTab{
  int n=0;
  vector<Hint> rows;
  vector<int> index[6][16];
  int col[6];
  void add(Hint h){for(int j=0;j<n;j++)index[j][h[j]].push_back(rows.size());rows.push_back(h);}
};
CTab all6[64]; // by mark, 0 or four positions
int alias9[512],opt[512][16],num[512],rev[512][512];
List sub6,sub7,sub8,pairs9;
Table field[14];
vector<Blocks> sup(14);
struct Rule{int v[6];CTab*t;};
vector<Rule> rule9;
int nx9(int t){return __builtin_ctz(t);}
void ready(){
 prepare7();pre();
 for(int i=0;i<14;i++)for(int w=0;w<128;w++)if(int z=olds[i][w])
    field[i][w]=(z>>8)*512+(z&255);
 for(int i=0;i<512;i++){
    if(pop(i)==6)sub6.push_back(i);
    if(pop(i)==7)sub7.push_back(i);
    if(pop(i)==8)sub8.push_back(i);
    if(i<128&&pop(i)==2)pairs9.push_back(i);
    if(pop(i)==3)for(int j=0;j<i;j++)if(pop(j)==3&&pop(i|j)<6){
       int w=i|j;opt[w][++num[w]]=j*512+i;
       rev[i][j]=rev[j][i]=num[w];
    }
 }
 for(auto&z:bad)for(auto&u:z){
   int ma=0;
   for(int e:u)if(pop(a(e)|b(e))==4)ma=a(e)|b(e);
   CTab&t=all6[ma];
   if(t.n==0){
     if(ma)t.col[t.n++]=ma;
     for(int i=0;i<6;i++)if(!ma||(ma&(1<<i)))t.col[t.n++]=63^(1<<i);
   }
   Hint h{};
   for(int j=0;j<t.n;j++){
     int outside=63^t.col[j],e=u[nx9(outside)];
     h[j]=rev[a(e)][b(e)];
     assert((a(e)|b(e))==t.col[j]&&h[j]);
   }t.add(h);
 }
 for(int i=0;i<64;i++)if(!i||pop(i)==4)assert(all6[i].rows.size()==(i?3432:390));
 for(int i=0;i<512;i++)if(pop(i)==4||pop(i)==5)assert(num[i]==(pop(i)==4?6:15));
}
// Equivalence classes of triangles, stored as cyclic lists. On joining
// two classes, every cross-pair supported on four or five vertices must
// occupy the unique comparison variable of that support.
struct St9{
 unsigned short nx[512];unsigned char val[512]={};
 St9(){iota(nx,nx+512,0);}
 bool join(int a,int b){
    int i=a;
    do{if(i==b)return true;i=nx[i];}while(i!=a);
    do{
      int j=b;do{
         int v=i|j;
         if(pop(v)<6){
            if(alias9[v]!=v)return false;
            auto c=rev[i][j];
            if(val[v]&&val[v]!=c)return false;
            val[v]=c;
         }
         j=nx[j];
      }while(j!=b);
      i=nx[i];
    }while(i!=a);
    swap(nx[a],nx[b]);return true;
 }
 bool impose(int v,int i){
    if(val[v])return val[v]==i;
    int z=opt[v][i];return join(z>>9,z&511);
 }
};
int embed(int m,int u){
 int x=0;
 for(;m;m&=m-1,u>>=1)if(u&1)x|=m&-m;
 return x;
}
int compress9(int m,int u){
 int x=0;for(int i=1;m;m&=m-1,i*=2)if((m&-m)&u)x|=i;return x;
}
void init9(const List&marks){
 fill(alias9,alias9+512,0);
 for(int j=0;j<512;j++)if(pop(j)==5)alias9[j]=j;
 for(int m:marks){
    alias9[m]=m;
    for(int j=511^m;j;j&=j-1){
       int q=m|(j&-j);assert(alias9[q]==q);alias9[q]=m;
    }
 }
 rule9.clear();
 // The first eight vertices were checked when producing the x table.
 for(int s:sub6){if(!(s&256))continue;
    int k=0,m=0;
    for(int t:marks)if(!(t&~s)){m=t;k++;}
    if(k>1)continue;
    auto&c=all6[compress9(s,m)];
    Rule r{};r.t=&c;
    for(int i=0;i<c.n;i++)r.v[i]=embed(s,c.col[i]);
    rule9.push_back(r);
 }
}
long long calls9,limit9;
int viable(const St9&s,const Rule&r,int cut, int*set){
    const CTab&t=*r.t;
    int d=-1,cost=5000;int j[6],v[6],n=0;
    for(int i=0;i<t.n;i++)if(int a=s.val[r.v[i]]){
       int k=t.index[i][a].size();if(!k)return 0;
       if(k<cost){cost=k;d=i;}
       j[n]=i;v[n++]=a;
    }
    if(!n)return t.rows.size();
    if(n==1&&cost>=cut)return cut;
    int count=0;
    for(int id:t.index[d][s.val[r.v[d]]]){
       auto&u=t.rows[id];int i=0;
       while(i<n&&u[j[i]]==v[i])i++;
       if(i==n){set[count++]=id;if(count==cut)break;}
    }
    return count;
}
bool dfs9(const St9&s,Word R){
    if(++calls9>limit9)return true;
    int pick=-1,cost=100;int tmp[100],best[100];
    for(Word g=R;g;g&=g-1){
       int i=__builtin_ctzll(g);
       int u=viable(s,rule9[i],cost,tmp);if(!u)return false;
       if(u<cost){pick=i;cost=u;copy(tmp,tmp+cost,best);if(cost==1)break;}
    }
    if(pick==-1)return true; // no constraints left, or only domains of size >=100
    R^=1ULL<<pick;
    auto&r=rule9[pick];
    for(int j=0;j<cost;j++){
       auto&h=r.t->rows[best[j]];
       St9 w=s;int i=0;
       while(i<r.t->n&&w.impose(r.v[i],h[i]))i++;
       if(i==r.t->n&&dfs9(w,R))return true;
    }
    return false;
}
Word lowbits(int n){return n>=64?~0ULL:n>0?((1ULL<<n)-1):0;}
int rowid;
struct Tab8{
  unsigned char v[128]={}; // map W to 1..15
};
int n8=0;
vector<Tab8> tables[400];
const int cap8=650;
bool collect8(const St&s){
  if(tables[n8].size()>=cap8)return true;
  Tab8 t;
  for(int k=0;k<128;k++)if(pop(k)==4){
      int w=idx[k|128];int z=s.v[w];assert(z);
      t.v[k]=rev[z>>8][z&255];
      assert(t.v[k]);
  }
  tables[n8].push_back(t);return false;
}
bool stamp(St9&u,const Tab8&t,int bit){
   for(int i=0;i<128;i++)if(t.v[i]){
       int h=alias9[i|bit];
       if(!u.impose(h,t.v[i]))return false;
   }
   return true;
}
void startrow(){
   on_solution=collect8;
   n8=0;
   for(int k=3;k<=7;k++)for(const auto&q:pool[k]){
       assert(n8<400);
       tables[n8].clear();
       bool overflow=test8(olds[rowid],q);
       if(!overflow&&tables[n8].empty())continue;
       if(overflow)tables[n8].clear(); // treated as possible, never as impossible
       sup[rowid].push_back(q);n8++;
   }
}
int scale(int i){return tables[i].empty()?100000:tables[i].size();}
long long trials9=0,capped9=0;
bool test9(int i,const List&marks){
  calls9=0;
  if(tables[i].empty())return true;
  init9(marks);
  St9 s;for(int z:field[rowid])if(z&&!s.join(z>>9,z&511))return false;
  assert(rule9.size()<=56);
  for(auto&x:tables[i]){
      St9 u=s;if(!stamp(u,x,128))continue;
      calls9=0;
      bool ok=dfs9(u,lowbits(rule9.size()));
      trials9+=calls9;
      if(ok){capped9+=calls9>limit9;return true;}
  }
  return false;
}
using Sig=array<int,16>;
Sig signature(List q){
 Sig best{};best[0]=99;
 sort(q.begin(),q.end());
 do{
    Sig a{};
    for(int t=1;t<512;t*=2){
       int x=0;for(int i=0;i<4;i++)if(q[i]&t)x|=1<<i;
       a[x]++;
    }
    best=min(best,a);
 }while(next_permutation(q.begin(),q.end()));
 return best;
}
set<Sig> legal;
bool sizes(const List&q){
 for(int s:sub7)if((s&384)==384){
   bool hit=false;for(int m:q)if(!(m&~s)){hit=true;break;}
   if(!hit)return false;
 }
 for(int s:sub8)if((s&384)==384){
   List h;
   for(int m:q)if(!(m&~s))h.push_back(m);
   if(h.size()<4)return false;
   if(h.size()==4&&!legal.count(signature(h)))return false;
 }
 return true;
}
struct PairInfo{int k=0;List poss;};
map<pair<int,int>,PairInfo> memo;
struct Stats{
 int tries=0,hit=0,packs=0,passes=0;
} st;
vector<List> pairmarks(const List&a,const List&b){
 List m={15};for(int i:a)m.push_back(i|128);for(int i:b)m.push_back(i|256);
 vector<List> L={m};
 for(auto e:pairs9){
   bool ok=true;for(int p:m)if(p!=15&&!(e&~p)){ok=false;break;}
   if(!ok)continue;
   int n=L.size();for(int i=0;i<n;i++){
      bool good=true;for(int p:L[i])if((p&384)==384&&(p&e))good=false;
      if(good){L.push_back(L[i]);L.back().push_back(e|384);}
   }
 }
 return L;
}
List pairOptions(int i,int j,int restricted){
 auto key=minmax(i,j);
 auto& D=memo[key];
 if(!D.k){
   D.k=1;
   for(auto&m:pairmarks(sup[rowid][i],sup[rowid][j])){
      if(!sizes(m))continue;
      int b=0;for(int v:m)if((v&384)==384)b|=1<<distance(pairs9.begin(),find(pairs9.begin(),pairs9.end(),v&127));
      ++st.tries;
      bool yes=test9(i,m);
      if(yes){D.poss.push_back(b);st.hit++;if(!b)break;} // empty matching dominates for this necessary capacity test
   }
 }
 List out;for(auto t:D.poss)if(!(restricted&t))out.push_back(t);
 return out;
}
using Job=pair<List,int>;
bool visit(const vector<Job>&j,int i,int*used,int*left){
 if(i==j.size())return true;
 int mask=j[i].second;
 for(int a:j[i].first){
    bool ok=true;for(int u=a;u;u&=u-1){int k=nx9(u);if(!left[k]||(used[k]&mask)){ok=false;break;}}
    if(!ok)continue;
    for(int u=a;u;u&=u-1){int k=nx9(u);used[k]|=mask;left[k]--;}
    if(visit(j,i+1,used,left))return true;
    for(int u=a;u;u&=u-1){int k=nx9(u);used[k]^=mask;left[k]++;}
 }
 return false;
}
void checkpack(const List&v,Word r){
    List miss;for(int i=0;i<35;i++)if(!(r>>i&1)&&triangles[i]>15)miss.push_back(triangles[i]);
    ++st.packs; auto order=v;stable_sort(order.begin(),order.end(),[](int i,int j){return scale(i)<scale(j);});
    int used[21]={},left[21],restrict=0;
    for(int i=0;i<21;i++){
       int e=pairs9[i],k=e<16;for(int a:miss)if(!(e&~a))k++;
       left[i]=k;if(!k)restrict|=1<<i;
    }
    vector<Job> jobs;
    for(int i=1;i<6;i++)for(int j=0;j<i;j++){
        auto a=pairOptions(order[j],order[i],restrict);
        if(a.empty())return;
        if(a[0])jobs.push_back({a,(1<<i)|(1<<j)});
    }
    sort(jobs.begin(),jobs.end(),[](auto&a,auto&b){return a.first.size()<b.first.size();});
    if(!visit(jobs,0,used,left))return;
    st.passes++;
    cout<<rowid;for(int n:v)cout<<" "<<n;cout<<"\n";
}
Word zz[400];
void build(const List&opts,List&sel,Word cur){
 int left=6-sel.size();
 if(!left)return checkpack(sel,cur);
 for(int j=0;j+left<=opts.size();j++){
    int x=opts[j];if(__builtin_popcountll(cur)+__builtin_popcountll(zz[x])*left>31)break;
    List nxt;
    for(int k=j+1;k<opts.size();k++)if(!(zz[x]&zz[opts[k]]))nxt.push_back(opts[k]);
    sel.push_back(x);build(nxt,sel,cur|zz[x]);sel.pop_back();
 }
}
int main(){
 ready();
 limit9=2000;
 const int expected[]={1401,819,1904,1763,839,530,2844,2518,2676,7296,1621,1316,1010,3872};
 int total=0;
 for(auto a:Blocks{{15,51,60,197},{15,51,85,172},{15,51,92,180}})legal.insert(signature(a));
 for(rowid=0;rowid<14;rowid++){
   memo.clear();st={};startrow();
   List opts,sel;
   for(auto&q:sup[rowid]){
      int i=opts.size();opts.push_back(i);zz[i]=0;
      for(int t:q)zz[i]|=1ULL<<index7[t];
      assert(!i||q.size()>=sup[rowid][i-1].size());
   }
   build(opts,sel,0);
   cerr<<rowid<<" supports="<<sup[rowid].size()<<" packs="<<st.packs<<" remain="<<st.passes
       <<" pairs="<<memo.size()<<" tests="<<st.tries<<" possible="<<st.hit<<"\n";
   assert(st.packs==expected[rowid]&&st.passes==0);
   total+=st.packs;
 }
 assert(total==30409);
 cerr<<"total "<<total<<" remain 0, visited "<<trials9<<", budget stops retained "<<capped9<<"\n";
}
