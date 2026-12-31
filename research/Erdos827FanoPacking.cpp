// Conditional exclusion of a mark-free seven-set in 13 labels.
// Compile in C++17 with assertions enabled.
// Local eight-point masks use x=1, old vertices in bits 1..7.
// Six-point masks use W in bits 0..3, x=16, y=32.
// Nine-point masks use the old vertices in bits 0..6, x=128, y=256.
#ifdef NDEBUG
#error "Assertions must be enabled"
#endif
#define ERDOS827_USE_EIGHT
#include "Erdos827EightGlue.cpp"
Support F={7,25,42,52,76,82,97};
int value(int t){return (t<<1)|1;}
using Rel=array<int,128>;
vector<Rel> autom;
int inter(Support q){
    int n=0;for(int z:q)n+=count(F.begin(),F.end(),z);return n;
}
void initf(){
    initialize_eight();
    for(auto&p:P8)if(p[1]==1){
        Rel h;
        for(int m=0;m<128;m++)h[m]=p[m<<1]>>1;
        bool good=true;for(int v:F)if(!count(F.begin(),F.end(),h[v]))good=false;
        if(good)autom.push_back(h);
    }
    assert(autom.size()==168);
    vector<State> z;
    for(const auto&s:K7[0]){
        bool a=true;
        for(int j:F)if(__builtin_popcountll(s.cc[index7[j]])!=7)a=false;
        if(a)z.push_back(s);
    }
    assert(z.size()==1);
    K7[0]=z;
}
Support trans(Support q,const Rel&r){
    for(auto& z:q)z=r[z];
    sort(q.begin(),q.end());return q;
}
Support canonical7(Support q){
    auto g=q;for(auto&r:autom)q=min(q,trans(g,r));return q;
}
set<Support> candidates(int k){
    set<Support>Z;
    for(auto&p:P8)if(p[1]==1){
       Support s;
       if(k==5){
           for(int y:{7,25,42,76,112})s.push_back(p[y<<1]>>1);
       }else{
           for(int y:F)if(k==7||y!=7)s.push_back(p[y<<1]>>1);
       }
       sort(s.begin(),s.end());Z.insert(s);
    }
    return Z;
}
int level;
using Witness=array<int,128>;
vector<Witness> tables8;
map<Support,vector<Witness>> byL;
bool inspect(const St&s){
    Witness w{};
    for(int i=0;i<128;i++)if(pop(i)==4)w[i]=s.v[idx[value(i)]];
    tables8.push_back(w);return level>=6;
}
void record(const Support&q){
   for(auto&g:autom){
     auto key=trans(q,g);
     if(byL.count(key))continue;
     for(auto&w:tables8){
         Witness v{};
         for(int i=0;i<128;i++)if(w[i]){
             auto t=[&](int x){return (g[x>>1]<<1)|(x&1);};
             int a=t(w[i]>>8),b=t(w[i]&255);
             v[g[i]]=min(a,b)*256+max(a,b);
         }
         byL[key].push_back(v);
     }
   }
}
long long tested=0,passed=0,after_projection=0;
int old[128][256];
int localc(int W,int z,int x){
    auto t=[&](int v){return old[W][v]|((v&1)?x:0);};
    return code(t(z>>8),t(z&255));
}
int idcode[4096];
int key1[4096],key2[4096];
U projection[16][39][39][4];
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
    Support marks;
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
vector<Quad> dom9[16][39][39];
long long counts[8];
// A tuple of four witnesses must respect both the projected domains
// and the equality closure of both old tables plus all forced witnesses.
// Intersect these domains repeatedly. This is a necessary test only.
bool strengthen(const Witness&x,const Witness&y,const vector<Pick>&test,U*masks){
    Nine s;
    for(int t:F)assert(s.add(t,F[0]));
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
        if(!(u&32)&&(u&16))key1[code(x,y)]=i++;
        if(!(u&16)&&(u&32))key2[code(x,y)]=j++;
        if(!(u&8))idcode[code(x,y)]=k,tri45[k++]=code(x,y);
    }
    assert(i==39&&j==39&&k==45); decoder();
    for(auto&Z:bad)for(auto&z:Z)if((a(z[5])|b(z[5]))!=15){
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
bool both(const Support&A,const Support&B){
  long long ps=passed;
  for(auto&M:matchings(A,B)){
    vector<Pick> test;
    init9(A,B,M);
    for(int w=0;w<128;w++)if(pop(w)==4){
        int k=0,e=0;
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
        if(ok){after_projection++;if(strengthen(x,y,test,masks))passed++;}
    }
  }
  return ps!=passed;
}
int center(const Support& q){
    int c=-1;
    for(int i=0;i<7;i++){
        int n=0;
        for(int z:q)n+=(z>>i)&1;
        if(n==3){assert(c==-1);c=i;}
        else assert(n==2);
    }
    assert(c>=0);return c;
}
int main(int argc,char**argv){
    const bool distinct=argc==2&&string(argv[1])=="distinct";
    assert(argc==1||distinct);
    initf();on_solution=inspect;
    prior();
    vector<Support> reps;
    // For k>=5 no zero-mark seven-set besides the fixed old set
    // occurs inside our 8 labels. Omitting any old point removes <=3 marks.
    int num[8]={},survive[8]={};
    for(level=5;level<=7;level++){
        const auto pool=candidates(level);
        assert(pool.size()==(level==5?420:level==6?210:30));
        for(auto&q:pool){
            Support t=canonical7(q);
            if(t!=q)continue;
            num[level]++;
            tables8.clear();
            for(auto&z:t)z=value(z);
            check(t);
            cerr<<"k="<<level<<" overlap="<<inter(q)<<" L=";
            for(int v:q)cerr<<v<<" ";
            cerr<<(level==5?"tables ":"hit ")<<tables8.size()<<"\n";
            if(tables8.empty())continue;
            survive[level]++;
            if(level==5){record(q);reps.push_back(q);}
        }
    }
    assert(num[5]==5&&num[6]==6&&num[7]==4);
    assert(survive[5]==4&&!survive[6]&&survive[7]==4);
    assert(byL.size()==392);
    long long tablecount=0;
    for(auto&[L,v]:byL)tablecount+=v.size();
    assert(tablecount*30==420*1728);
    // Fix the first support up to Aut(F), then the second up to the
    // stabilizer of the first. The full lists of eight-tables are retained.
    int all=0,survivors=0;
    for(auto&A:reps){
        vector<Rel> stab;
        for(auto&g:autom)if(trans(A,g)==A)stab.push_back(g);
        int n=0,h=0;
        auto before=tested,before_hit=passed;
        for(auto&[B,v]:byL){
            bool ok=true;
            for(int l:A)if(count(B.begin(),B.end(),l))ok=false;
            if(distinct){
                if(center(A)==center(B))ok=false;
            }else for(auto&g:stab)if(trans(B,g)<B)ok=false;
            if(!ok)continue;
            n++;
            if(both(A,B)){
                assert(center(A)==center(B));
                h++;
            }
        }
        cerr<<"first ";
        for(int t:A)cerr<<t<<" ";
        cerr<<(distinct?"supports ":"orbits ")<<n<<" tested "<<tested-before
            <<" surviving orbits "<<h<<" surviving table pairs "<<passed-before_hit<<"\n";
        all+=n;survivors+=h;
    }
    cerr<<"all "<<all<<" tested "<<tested<<" after projection "<<after_projection
        <<" after closure "<<counts[0]<<" after propagation "<<passed
        <<" surviving orbits "<<survivors<<" distinct centers 0\n";
    if(distinct)assert(all==676&&survivors==0&&tested==6994512&&passed==0);
    else assert(all==455&&survivors==13&&tested==5077728&&passed==12832);
}

