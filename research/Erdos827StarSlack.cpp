// Integer check of the seven-point inequality in Erdos827-无八点连通四枚时的九十五窗排除.md.
// Read the second weight row in Erdos827OverlapWeights.txt, lines 152--262.
#define main old_verifier_main
#include "Erdos827RootedLinks.cpp"
#undef main
#ifdef NDEBUG
#error The certificate requires assertions to be enabled.
#endif

Row test;
constexpr I M = 1808960964811680LL;
constexpr I denominator = 7LL*120*504*10000000000LL;
int main(){
    classify(); init_root(); test.read();
    assert(test.cap==13&&test.a==4&&test.b==0&&test.twist==0);
    // Point 6 is the centre. The unmarked five-sets have complements
    // 01, 23, 45. A marked four-set has a complementary triple avoiding them.
    vector<int> triples;
    for(int i=0;i<128;i++)
        if(__builtin_popcount(i)==3 && (i&3)!=3&&(i&12)!=12&&(i&48)!=48)
            triples.push_back(i);
    assert(triples.size()==20);
    I minSurplus=1LL<<62; int count=0,positive=0;
    for(int l=0;l<(1<<20);l++){
        int v[7]={},p[7],deg[128]={};
        for(int a=l;a;a&=a-1){
            int m=triples[__builtin_ctz(a)];
            for(int b=m;b;b&=b-1){
                int i=__builtin_ctz(b),h=m^(1<<i);
                int j=__builtin_ctz(h),k=31-__builtin_clz(h);
                v[i]|=bit(j-(j>i),k-(k>i)); ++deg[h];
            }
        }
        int q=0,e=-3;
        for(int i=0;i<7;i++){
            assert(__builtin_popcount(v[i])<=13);
            p[i]=id[v[i]];
            for(int j=0;j<i;j++)if(!deg[(1<<i)|(1<<j)]){
                ++q; if(i<6)++e;
            }
        }
        assert(e>=0&&q>=3);
        int h=__builtin_popcount(l)-__builtin_popcount(v[6]);
        test.lo=1LL<<60; test.update(p,0,v);
        int units=(q/3)*max(0,12-3*h-2*e);
        Wide surplus=Wide(test.lo)-M-Wide(denominator/2000)*9*units;
        assert(surplus>=0);
        if(units){++positive;if(surplus<minSurplus)minSurplus=I(surplus);}
        ++count;
    }
    cout<<count<<" rooted star tables, "<<positive<<" positive units cases, "
        <<minSurplus<<" minimum positive-case surplus"<<endl;
}
