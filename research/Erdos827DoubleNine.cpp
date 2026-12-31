// Fix the marks on the first seven vertices and use the input of
// Erdos827DoubleSeven.cpp. Each of two new vertices would contribute
// exactly three marks on old triples. Check that no disjoint choices can
// coexist. No cut-off is allowed to certify impossibility.
#define ERDOS827_USE_DOUBLESEVEN
#include "Erdos827DoubleSeven.cpp"
using Witness=array<unsigned short,128>;
using Tables=vector<Witness>;
int base;
map<Support,Tables> byL;
Tables* out;
int limit=3000;
bool append8(const St&s){
    Witness r{};
    auto h=[](int t){return ((t&127)<<1)|(t>>7);};
    for(int w=0;w<128;w++)if(pop(w)==4){
        int c=s.v[idx[w|128]];
        assert(c);
        r[w]=h(c>>8)*256+h(c&255);
    }
    out->push_back(r);return out->size()>=limit;
}
void ensure(const Support&q){
    if(byL.count(q))return;
    out=&byL[q];setup(q);on_seven=append8;
    accept(reps[base]);
    assert(out->size()>0);
}
long long tested=0,passed=0,after_projection=0;
int old[128][256];
int localc(int W,int z,int x){
    auto t=[&](int v){return old[W][v]|((v&1)?x:0);};
    return code(t(z>>8),t(z&255));
}
int idcode[4096];
int key1[4096],key2[4096];
U projection[16][45][45][4];
using Pick=array<int,6>;
int allowed9[512]; // Four-point equality supports must be marks, five-point ones avoid marks.
int tri45[45];
int decoded[35][45];
void decoder(){
    for(int i=0;i<35;i++){
        int v=triangles[i];
        auto decode=[&](int x){
           int u=0,j=1;
           if(x&16)u|=128;if(x&32)u|=256;
           for(int z=v;z;z&=z-1,j*=2)if(x&j)u|=z&-z;
           return u;
        };
        for(int j=0;j<45;j++){
            int u=tri45[j];
            int p=decode(a(u)),q=decode(b(u));
            decoded[i][j]=min(p,q)*512+max(p,q);
        }
    }
}
void init9(const Support&A,const Support&B,const Support&M){
    Support marks={A1,A2};
    for(int q:A)marks.push_back(q|128);
    for(int q:B)marks.push_back(q|256);
    for(int q:M)marks.push_back(q|384);
    for(int u=0;u<512;u++){
       bool good=false;
       for(int w:marks)if((w&u)==w)good=true;
       int n=pop(u);
       allowed9[u]=(n==4?good:n==5?!good:true)?1:0;
    }
}
// Each equivalence class is a cycle in next. Merge by exchanging
// successors, after checking every newly implied equality across the two classes.
// The state on a failed merge is discarded, never reused.
struct Nine{
    short next[512];int val[512];
    Nine(){
       for(int i=0;i<512;i++)next[i]=i;
       fill(val,val+512,0);
    }
    bool add(int a,int b){
        for(int i=a;;i=next[i]){
           if(i==b)return true;
           if(next[i]==a)break;
        }
        for(int i=a;;i=next[i]){
            for(int j=b;;j=next[j]){
                int t=i|j;
                if(!allowed9[t])return false;
                if(pop(t)<6){
                    int z=min(i,j)*512+max(i,j);
                    if(val[t]&&val[t]!=z)return false;
                    val[t]=z;
                }
                if(next[j]==b)break;
            }
            if(next[i]==a)break;
        }
        swap(next[a],next[b]);return true;
    }
    bool merge(const Witness&w,int x){
       auto h=[&](int t){return (t>>1)|((t&1)?x:0);};
       for(int z:w)if(z&&!add(h(z>>8),h(z&255)))return false;
       return true;
    }
};
using Quad=array<short,4>;
vector<Quad> dom9[16][45][45];
long long counts[8];
// A tuple of four witnesses must respect both the projected domains
// and the equality closure of both old tables plus all forced witnesses.
// Intersect these domains repeatedly. This is a necessary test only.
bool strengthen(const Witness&x,const Witness&y,const vector<Pick>&test,U*masks){
    Nine s;
    for(int t:reps[base])if(t)assert(s.add(t>>8,t&255));
    if(!s.merge(x,128)||!s.merge(y,256))return false;
    counts[0]++;
    U done=0;
    bool again=true;
    while(again){
        again=false;
        for(auto&p:test){
            int w=p[0];U all[4]={};
            for(auto&j:dom9[p[5]][key1[localc(w,x[w],16)]][key2[localc(w,y[w],32)]]){
                int i=0;for(;i<4;i++)if(!(masks[p[i+1]]>>j[i]&1))break;
                if(i<4)continue;
                Nine t=s;
                for(i=0;i<4;i++){
                    int c=decoded[p[i+1]][j[i]];
                    if(!t.add(c>>9,c&511))break;
                }
                if(i<4)continue;
                for(i=0;i<4;i++)all[i]|=1ULL<<j[i];
            }
            for(int i=0;i<4;i++){
                if(!all[i])return false;
                int id=p[i+1];
                if(masks[id]!=all[i]){masks[id]=all[i];again=true;}
                if(!(all[i]&(all[i]-1))&&!(done>>id&1)){
                    done|=1ULL<<id;again=true;
                    int c=decoded[id][__builtin_ctzll(all[i])];
                    if(!s.add(c>>9,c&511))return false;
                }
            }
        }
    }
    counts[1]++;
    return true;
}

// Index each low-mark six-point table by its mixed mark (0 if none)
// and the two comparisons on W+x and W+y. For each of the other four rows,
// remove a vertex of W and compress the remaining old labels to 0,1,2.
// This makes different W comparable on a common mixed five-set.
void prior(){
    for(int W=0;W<128;W++)for(int a=0;a<256;a++){
        int i=1;
        for(int j=W;j;j&=j-1,i*=2)if((a>>1)&(j&-j))old[W][a]|=i;
    }
    int i=0,j=0,k=0;
    for(int x:tri)for(int y:tri)if(x<y){
        int u=x|y;
        if(!(u&32))key1[code(x,y)]=i++;
        if(!(u&16))key2[code(x,y)]=j++;
        if(!(u&8))idcode[code(x,y)]=k,tri45[k++]=code(x,y);
    }
    assert(i==45&&j==45&&k==45); decoder();
    for(auto&Z:bad)for(auto&z:Z){
       int type=0;
       for(int f:z)if(pop(a(f)|b(f))==4&&((a(f)|b(f))&48)==48)type=(a(f)|b(f))&15;
       auto&cell=projection[type][key1[z[5]]][key2[z[4]]];
       Quad q;
       for(int d=0;d<4;d++){
          auto h=[&](int t){int b=(1<<d)-1;return(t&48)|(t&b)|((t&~b&15)>>1);};
          int u=code(h(a(z[d])),h(b(z[d])));
          q[d]=idcode[u];
          cell[d]|=1ULL<<q[d];
          if(d==3)dom9[type][key1[z[5]]][key2[z[4]]].push_back(q);
       }
    }
}
// Every mixed mark is x,y plus an old pair. The pairs form a matching,
// and no such pair is contained in a triple of A or B.
vector<Support> matchings(const Support&A,const Support&B){
    vector<Support> all={{}};
    for(int e=0;e<128;e++)if(pop(e)==2){
        bool ok=true;
        for(int v:A)if(!(e&~v))ok=false;
        for(int v:B)if(!(e&~v))ok=false;
        if(ok){
            int n=all.size();
            for(int j=0;j<n;j++){
                bool ok=true;for(int t:all[j])if(t&e)ok=false;
                if(ok){Support c=all[j];c.push_back(e);all.push_back(c);}
            }
        }
    }
    return all;
}
bool feasible(const Support&A,const Support&B,const Support&M){
  for(int w=0;w<128;w++)if(pop(w)==5||pop(w)==6){
      int z=(!(A1&~w))+(!(A2&~w));
      for(auto*C:{&A,&B,&M})for(int t:*C)z+=!(t&~w);
      if(z<(pop(w)==5?2:5))return false;
  }
  return true;
}

namespace one_sided {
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


struct Rule{int v[6];CTab*t;};
vector<Rule> rule9;
int nx9(int t){return __builtin_ctz(t);}
void ready(){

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

bool allowed(const Support& A, const Support& B,const Support& M){
    const bool flip=byL[A].size()>byL[B].size();
    auto &X=flip?B:A;
    auto &Y=flip?A:B;
    if(byL[X].size()>=limit)return true;
    List marks={A1,A2};
    for(int t:X)marks.push_back(t|128);
    for(int t:Y)marks.push_back(t|256);
    for(int t:M)marks.push_back(t|384);
    init9(marks);
    assert(rule9.size()<=56);
    St9 s;for(int z:reps[base])if(z)assert(s.join(z>>8,z&255));
    for(auto&x:byL[X]){
        St9 u=s;
        auto h=[](int t){return (t>>1)|((t&1)?128:0);};
        bool ok=true;
        for(int z:x)if(z&&!u.join(h(z>>8),h(z&255))){ok=false;break;}
        if(!ok)continue;
        calls9=0;
        if(dfs9(u,lowbits(rule9.size())))return true;
    }
    return false;
}
}
long long untested=0;
bool both(const Support&A,const Support&B){
  for(auto&M:matchings(A,B)){
    if(!feasible(A,B,M))continue;
    ensure(A);ensure(B);
    if(byL[A].size()>=3000||byL[B].size()>=3000){
       untested++;
       if(one_sided::allowed(A,B,M))return true;
       continue;
    }
    vector<Pick> test;
    init9(A,B,M);
    for(int w=0;w<128;w++)if(pop(w)==4){
        int k=(w==A1)+(w==A2),e=0;
        for(int v:A)if(!(v&~w))k++;
        for(int v:B)if(!(v&~w))k++;
        for(int v:M)if(!(v&~w)){k++;e=old[w][v<<1];}
        if(k>=2)continue; // no rank test needed on such six-sets
        Pick p={w,0,0,0,0,e};int j=1;
        for(int t=w;t;t&=t-1)p[j++]=index7[w^(t&-t)];
        test.push_back(p);
    }
    tested+=byL[A].size()*byL[B].size();
    for(auto&x:byL[A])for(auto&y:byL[B]){
        bool ok=true;
        U masks[35];fill(masks,masks+35,~0ULL);
        for(auto &p:test){
           int w=p[0];
           auto&cell=projection[p[5]][key1[localc(w,x[w],16)]][key2[localc(w,y[w],32)]];
           for(int j=0;j<4;j++)if(!(masks[p[j+1]]&=cell[j])){ok=false;break;}
           if(!ok)break;
        }
        if(ok){after_projection++;if(strengthen(x,y,test,masks)){passed++;return true;}}
    }
  }
  return false;
}

using Group=vector<Support>;
long long countsK[10];

int main(){
    load7();prior();one_sided::ready();one_sided::limit9=5000;
    vector<Group> all(reps.size());
    ifstream in("Erdos827DoubleSeven.txt");assert(in);
    int id,a,b,c,z=0;
    while(in>>id>>a>>b>>c){all.at(id).push_back({a,b,c});z++;}
    assert(z==14277);
    for(base=0;base<reps.size();base++){
        byL.clear();limit=(base==3821||base==3822)?40000:3000;
        auto &list=all[base];
        for(int i=0;i<list.size();i++)for(int j=0;j<i;j++){
           auto&A=list[i];auto&B=list[j];
           bool ok=true;
           for(int t:A)if(count(B.begin(),B.end(),t))ok=false;
           if(!ok)continue;
           countsK[0]++;
           if(!both(A,B))continue;
           countsK[1]++;
           cout<<base;
           for(auto*q:{&A,&B})cout<<" "<<q->at(0)<<"."<<q->at(1)<<"."<<q->at(2)<<"@"<<byL[*q].size();
           cout<<endl;
        }
        if(base%200==0)cerr<<base<<" pairs "<<countsK[0]<<" residual "<<countsK[1]<<endl;
    }
    cerr<<"end "<<countsK[0]<<" "<<countsK[1]<<" tested "<<tested<<" proj "<<after_projection<<" count0 "<<counts[0]<<" hits "<<passed<<" one-sided "<<untested<<endl;
    return countsK[0]!=13809||countsK[1]!=0;
}

