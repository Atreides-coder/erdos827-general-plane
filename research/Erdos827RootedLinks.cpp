// c++ -O3 -std=c++17 -fsanitize=undefined Erdos827RootedLinks.cpp -o /tmp/links827
// /tmp/links827 < Erdos827RootedWeights.txt
// Keep assertions enabled. Both rooted scores and simultaneous permutations
// of the shared five labels are included. All costs are scaled by 120.
#ifdef NDEBUG
#error Enable assertions for verification
#endif
#include <algorithm>
#include <array>
#include <cassert>
#include <iostream>
#include <limits>
#include <string>
#include <vector>
using namespace std;
// --pair-packing uses only the previously proved exclusion of overlaps >=3.
// Each full five-set is counted twice in the seven six-set links.
bool unrestricted=false, countFano=false, pairPacking=false, pairMiss=false, reverseLink=false;
using I=long long;
using Wide=__int128;
int bit(int a,int b) {
    assert(a!=b);
    if(a<b) swap(a,b);
    return 1<<(a*(a-1)/2+b);
}
bool adjacent(int g,int a,int b){return g&bit(a,b);}
int deg(int g,int i){
    int d=0;
    for(int j=0;j<6;j++)if(i!=j)d+=adjacent(g,i,j);
    return d;
}
int id[1<<15];
vector<int> rep;
int perfect=-1;
void classify(){
    fill_n(id,1<<15,-1);
    for(int g=0;g<32768;g++)if(id[g]<0){
        int i=rep.size();
        rep.push_back(g);
        bool ok=true;
        for(int j=0;j<6;++j)ok &= deg(g,j)==1;
        if(ok){assert(perfect==-1);perfect=i;}
        array<int,6> p{0,1,2,3,4,5};
        do{
            int y=0;
            for(int a=0;a<6;a++)for(int b=0;b<a;b++)
                if(adjacent(g,a,b))y|=bit(p[a],p[b]);
            assert(id[y]==-1 || id[y]==i);
            id[y]=i;
        }while(next_permutation(p.begin(),p.end()));
    }
    assert(rep.size()==156 && perfect>=0);
}
// Root numbers are assigned by scanning (mask, distinguished vertex)
// in lexicographic order. Two pairs share an id exactly up to relabeling.
int root[32768][6],token[32768][6],rt[6][1024];
void init_root(){
    int nr=0;
    for(int g=0;g<32768;g++)for(int x=0;x<6;x++){
        if(!root[g][x]){
            ++nr;
            array<int,6> p{0,1,2,3,4,5};
            do{
                int y=0;
                for(int a=0;a<6;a++)for(int b=0;b<a;b++)
                    if(adjacent(g,a,b))y|=bit(p[a],p[b]);
                root[y][p[x]]=nr;
            }while(next_permutation(p.begin(),p.end()));
        }
        // Put neighbors first, keeping the relative ambient order.
        int z=0,order[5],u=0;
        for(int v=1;v>=0;--v)for(int j=0;j<6;++j)
            if(j!=x && adjacent(g,x,j)==v)order[z++]=j;
        for(int i=0;i<5;i++)for(int j=0;j<i;j++)
            if(adjacent(g,order[i],order[j]))u|=bit(i,j);
        token[g][x]=1024*deg(g,x)+u;
    }
    assert(nr==544);
    for(int k=0;k<=5;k++)for(int a=0;a<1024;a++)
        rt[k][a]=root[a|(((1<<k)-1)<<10)][5];
    for(int g=0;g<32768;g++)for(int j=0;j<6;j++)
        assert(rt[token[g][j]>>10][token[g][j]%1024]==root[g][j]);
}
struct Row {
    I D,b,twist=0,lo=numeric_limits<I>::max(),diag[156]={},pairCost[6144][1024]={};
    int a,cap;
    void read(bool countFull=false){
        int count;
        cin>>count>>a>>D>>b;
        assert(count==154||count==156);
        cap=count==154?13:15;
        assert((a==2||a==4)&&D==10000000000LL&&b>=0);
        for(int i=0;i<156;i++){
            int g=rep[i],e=__builtin_popcount(g),z=0;
            for(int x=0;x<6;x++)z+=deg(g,x)==0;
            int full=0;
            if(countFull)for(int x=0;x<6;x++)full+=deg(g,x)==5;
            if(countFano) diag[i]=b*(28*e+63*z);
            else if(pairPacking) diag[i]=D*14*a*e + (D/5)*(pairMiss?252:315)*z + b*63*full;
            else diag[i]=D*(14*a*e+63*z+63*full)-b*(224*e+1008*z-384*(z>=2?z:0));
        }
        int n;cin>>n;
        while(n--){
            I w,s[16],l;int h;
            cin>>w>>h>>l;
            assert(w>=0 && (h==0||h==1));
            for(I&v:s)cin>>v;
            for(int i=0;i<156;i++){
                int g=rep[i];I v=0;
                array<int,6> p{0,1,2,3,4,5};
                do{
                    if(p[4]>p[5]||adjacent(g,p[4],p[5])!=h)continue;
                    int u=0,r=0;
                    for(int j=0;j<4;j++){
                        u|=adjacent(g,p[4],p[j])<<j;
                        r|=adjacent(g,p[5],p[j])<<j;
                    }
                    auto x=s[u],y=s[r];
                    v+=144*x*y+9*(x*x+y*y)-9*(2*l+1)*(x+y)+2*l*(l+1);
                }while(next_permutation(p.begin(),p.end()));
                diag[i]-=w*v;
            }
        }
        int nf;cin>>n>>nf;
        while(n--){
            I w,l[6],s[545]={};
            cin>>w;assert(w>=0);
            for(I&v:l)cin>>v;
            int c;cin>>c;
            while(c--){
                int t;cin>>t;assert(t>0&&t<=544);
                cin>>s[t];
            }
            for(int k=0;k<=5;k++)for(int i=0;i<1024;i++)for(int j=0;j<1024;j++){
                I x=s[rt[k][i]],y=s[rt[k][j]],d=l[k];
                pairCost[k*1024+i][j]-=120*w*(112*x*y+8*(x*x+y*y)-8*(2*d+1)*(x+y)+2*d*(d+1));
            }
        }
        while(nf--){
            I w,d,s[1024]={},linear[1024]={};int k,c;
            cin>>w>>k>>d>>c;assert(w>=0&&k>=0&&k<=5);
            while(c--){int t;cin>>t;assert(0<=t&&t<1024);cin>>s[t];}
            array<int,5> p{0,1,2,3,4};
            int mult=1;
            for(int i=0;i<k;i++)mult=mult*(5-i)/(i+1);
            int total=0;
            do{
                bool ok=true;
                for(int j=0;j<k;j++)ok&=p[j]<k;
                if(!ok)continue;
                total+=mult;
                vector<pair<int,I>> nz;
                for(int a=0;a<1024;a++)if(s[a]!=0){
                    int b=0;
                    for(int i=0;i<5;i++)for(int j=0;j<i;j++)if(adjacent(a,i,j))b|=bit(p[i],p[j]);
                    nz.push_back({b,s[a]});
                    linear[b]+=mult*(8*s[a]*s[a]-8*(2*d+1)*s[a]);
                }
                for(auto [i,x]:nz) for(auto [j,y]:nz)
                    pairCost[k*1024+i][j]-=112*mult*w*x*y;
            }while(next_permutation(p.begin(),p.end()));
            assert(total==120);
            for(int i=0;i<1024;i++)for(int j=0;j<1024;j++)
                pairCost[k*1024+i][j]-=w*(linear[i]+linear[j]+240*d*(d+1));
        }
        cin>>twist;assert(cin&&twist>=0);
        twist*=120;
        I maxd=0,maxp=0;
        for(auto& d:diag){d*=120;maxd=max(maxd,abs(d));}
        for(auto &p:pairCost)for(auto x:p)maxp=max(maxp,abs(x));
        assert(Wide(7)*maxd+Wide(21)*maxp+Wide(630)*twist+Wide(7*504*120)*(D/20)<numeric_limits<I>::max());
    }
    int witness[7]={};
    void update(int *p,int c,int *v){
        I s=-twist*c;
        if(countFano && all_of(p,p+7,[](int x){return x==perfect;}))
            s+=7*504*120*(D/20);
        for(int j=0;j<7;j++){
            s+=diag[p[j]];
            for(int k=0;k<j;k++){
                int x=token[v[j]][k], y=token[v[k]][j-1];
                assert((x>>10)==(y>>10));
                s+=pairCost[x][y%1024];
            }
        }
        if(s<lo){lo=s;copy_n(v,7,witness);}
    }
};
Row rows[3];
// For each choice of the 20 triples avoiding label 6, precompute
// the six link graphs on the other five vertices, in inherited order.
unsigned short links[1<<20][6];
void enumerate(bool useOverlap){
    I excluded=0;
    bool forbidden[156]={};int fives[156]={};
    if(useOverlap)for(int i=0;i<156;i++){
        int full=0;
        for(int j=0;j<6;j++)full+=deg(rep[i],j)==5;
        forbidden[i]=(full>=3);fives[i]=full;
    }
    int n=0;
    for(int a=0;a<6;a++)for(int b=0;b<a;b++)for(int c=0;c<b;c++){
        int s=1<<n++;
        for(int j=0;j<s;j++){
            copy_n(links[j],6,links[s+j]);
            links[s+j][a]|=bit(b,c);
            links[s+j][b]|=bit(a-1,c);
            links[s+j][c]|=bit(a-1,b-1);
        }
    }
    assert(n==20);
    I cases[2]={};
    // Make vertex 6 the vertex of maximal link class id (any ties).
    // We use the classification order itself; the edge cap is checked separately.
    for(int h=0;h<156;h++){
        int mask=rep[h],ext[6]={};
        for(int i=0;i<6;i++)for(int j=0;j<6;j++)
            if(i!=j&&adjacent(mask,i,j))ext[i]|=bit(5,j-(j>i));
        for(int j=0;j<(1<<20);j++){
            int p[7],k=0;p[6]=h;
            auto link=[&](int a){return a==6?mask:ext[a]|links[j][a];};
            for(;k<6;k++){
                p[k]=id[link(k)];
                if(reverseLink ? p[k]<h : p[k]>h)break;
            }
            if(k!=6)continue;
            int matches=0,eq=0,e=0;
            for(int i=0;i<7;i++){
                matches+=p[i]==perfect;
                e=max(e,__builtin_popcount(link(i)));
            }
            for(int a=0;a<7;a++)if(p[a]==perfect)
            for(int b=0;b<a;b++)if(p[b]==perfect){
                int shared=0;
                for(int u=0;u<7;u++)if(u!=a&&u!=b)
                for(int v=0;v<u;v++)if(v!=a&&v!=b)
                    shared+=adjacent(link(a),u-(u>a),v-(v>a))&&
                            adjacent(link(b),u-(u>b),v-(v>b));
                eq+=shared==2;
            }
            int cost=6*matches+7*(3*eq-matches*(matches-1)/2);
            if(unrestricted || e<=13){
                int v[7];for(int i=0;i<7;i++)v[i]=link(i);
                if(unrestricted) rows[0].update(p,cost,v);
                else if(pairPacking){
                    int twice=0;
                    for(int q:p)twice+=fives[q];
                    assert(twice%2==0);
                    if(twice>2)++excluded;
                    else rows[0].update(p,cost,v);
                }else if(any_of(p,p+7,[&](int x){return forbidden[x];}))++excluded;
                else for(int j=0;j<(useOverlap?3:2);++j)rows[j].update(p,cost,v);
            }
            cases[e>13]++;
        }
    }
    if(reverseLink)assert(cases[0]==30513893 && cases[0]+cases[1]==30628081);
    else assert(cases[0]==28539547 && cases[1]==2093145);
    if(pairPacking)cout<<"Excluded by packing "<<excluded<<endl;
    else if(useOverlap)cout<<"Excluded by six-point overlap "<<excluded<<endl;
    cout<<"Retained labelled cases "<<cases[0]-excluded+(unrestricted?cases[1]:0)<<endl;
}
int main(int argc, char **argv){
    bool useOverlap=argc==2 && string(argv[1])=="--six-overlap";
    if(argc==3 && string(argv[2])=="--min-link"){
        reverseLink=true; --argc;
    }
    pairMiss=argc==2 && string(argv[1])=="--pair-misses";
    countFano=argc==2 && string(argv[1])=="--fano";
    pairPacking=countFano || pairMiss || (argc==2 && string(argv[1])=="--pair-packing");
    unrestricted=argc==2 && string(argv[1])=="--unrestricted";
    if(unrestricted){
        classify(); init_root();
        Row &r=rows[0]; r.read();
        assert(r.cap==15 && r.a==4);
        enumerate(false);
        Wide margin=Wide(1716)*r.lo+Wide(7*504*120)*(Wide(16)*187*r.b-Wide(724)*r.D);
        assert(margin>0 && margin<=numeric_limits<I>::max());
        cout<<"All links: b "<<r.b<<" minimum "<<r.lo<<" margin "<<I(margin)<<" witness";
        for(int v:r.witness)cout<<" "<<v;
        cout<<endl;
        return 0;
    }
    assert(!reverseLink || pairPacking);
    if(pairPacking){
        classify(); init_root();
        Row &r=rows[0]; r.read(true);
        assert(r.a==2 && r.cap==13);
        enumerate(true);
        if(countFano){
            Wide delta=Wide(1716)*r.lo-Wide(7*504*120)*(Wide(380)*r.b+Wide(65)*(r.D/20));
            assert(delta>0 && delta<=numeric_limits<I>::max());
            cout<<"Fano b "<<r.b<<" minimum "<<r.lo<<" margin "<<I(delta)<<" witness";
            for(auto v:r.witness)cout<<" "<<v;
            cout<<endl;
            return 0;
        }
        // Test the stricter bound at six full pentads. b>D then also rules out five.
        assert(r.b>r.D);
        Wide delta=Wide(1716)*r.lo-Wide(7*504*120)*((pairMiss?Wide(1888)*(r.D/5):Wide(379)*r.D)+Wide(6)*r.b);
        assert(delta>0 && delta<=numeric_limits<I>::max());
        cout<<"b "<<r.b<<" minimum "<<r.lo<<" margin "<<I(delta)<<" witness";
        for(auto v:r.witness)cout<<" "<<v;
        cout<<endl;
        return 0;
    }
    assert(argc==1 || useOverlap);
    classify();init_root();
    rows[0].read();rows[1].read();
    if(useOverlap){
        rows[2].read(true);
        assert(rows[2].a==2 && rows[2].cap==13);
    }
    assert(rows[0].a==2 && rows[1].a==4);
    assert(rows[0].cap==13 && rows[1].cap==13);
    enumerate(useOverlap);
    for(int j=0;j<(useOverlap?3:2);++j){
        auto &r=rows[j];
        // Test an affine bound at the indicated C, denominators cleared.
        const int target = j==2 ? 384 : useOverlap ? (r.a==2 ? 374 : 733) : (r.a==2 ? 367 : 729);
        int at=j==2 ? 190 : useOverlap ? 193 : 187;
        if(useOverlap && r.a==4)assert(r.b==0);
        Wide surplus = Wide(1716)*r.lo + Wide(7*504*120)*(Wide(16)*r.b*at-Wide(r.D)*target);
        assert(surplus > 0);
        if(useOverlap && j==0){
            // At C_eff >= 194 + 3/7 the bound must strictly exceed 375.
            assert(7*Wide(1716)*r.lo + Wide(7*504*120)*
                   (Wide(16)*r.b*(7*194+3)-Wide(r.D)*7*375)>0);
        }
        if(j==2)cout<<"Including full five-sets ";
        cout<<"a "<<r.a<<" b "<<r.b<<" minimum "<<r.lo<<" witness";
        for(auto v:r.witness)cout<<" "<<v;
        cout<<endl;
    }
    return 0; // Also used under a renamed entry point by the star verifier.
}
