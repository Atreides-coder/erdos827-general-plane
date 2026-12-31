// Upper bounds on 4J+q0 for a proposed multiplicity partition.
// The leading class is charged the parallelogram budget, the others are not.
// c++ -std=c++17 -O3 Erdos827RadiusBudget.cpp -o /tmp/radius-budget
#ifdef NDEBUG
#error Enable assertions
#endif
#include <algorithm>
#include <array>
#include <cassert>
#include <iostream>
using namespace std;

constexpr int faces = 286;
constexpr int limit = 21;
constexpr int threshold = 725;
int pairs(int x) { return x*(x-1)/2; }

struct Budget {
    int leading = 0, other = 0;
};

struct Degrees {
    int m, n;
    int d[13]{};
    Budget best;
    void check() {
        int A = 0, ones = 0, minZ = 0;
        int P = 0, minDouble = 0, minLambda = 0;
        for (int i=0; i<n; ++i) {
            int h = i+1;
            P += d[i];
            A += pairs(d[i]);
            ones += d[i]==1;
            minZ = max(minZ, (m-d[i])*(d[i]-6));
            minDouble += max(0,2*d[i]-n+1);
            // Each triangle with k vertices in the prefix has k <= 1+choose(k,2).
            if (P > m+2*pairs(h)) return;
            int cut = h*(h-1);
            for (int j=h; j<n; ++j) cut += min(h,d[j]);
            if (P > cut) return;
            const int R = 3*m-P;
            minLambda = max(minLambda, max(P-R,minDouble)-pairs(h));
        }
        minLambda = max({minLambda,A+minZ-pairs(m),(minDouble+1)/2});
        for (int b=minLambda; 2*b<=3*m; ++b) {
            const int single = 3*m-2*b;
            if (single==1 || single==2) continue;
            int W = max({0,2*b-m,4*b-3*m+ones});
            best.leading = max(best.leading, A+2*b-W);
            best.other = max(best.other, A+2*b-(W+1)/2);
        }
    }
    void run(int i, int remaining, int upper) {
        if (i==n) {
            assert(remaining==0);
            check();
            return;
        }
        for (int v=min(remaining-(n-i-1),upper); v*(n-i)>=remaining; --v) {
            assert(v>0);
            d[i]=v;
            run(i+1,remaining-v,v);
        }
    }
};

int main() {
    array<Budget,limit+1> table{};
    table[3]={8,8};
    table[4]={13,16};
    for (int m=5; m<=limit; ++m) {
        Degrees search{};
        search.m=m;
        for (int n=4; n<=min(13,3*m); ++n) {
            search.n=n;
            search.run(0,3*m,n-1);
        }
        table[m]=search.best;
    }
    cout<<"largest leading other min_x max_score_for_x_le_20\n";
    int global = 4*(faces/2);
    for (int m=3; m<=limit; ++m) {
        array<int,faces+1> extra;
        extra.fill(-1);
        extra[0]=0;
        int least=faces+1,small=-1;
        for (int x=m; x<=faces; ++x) {
            int t=x-m;
            for (int r=3; r<=min(m,t); ++r)
                if (extra[t-r]>=0)
                    extra[t]=max(extra[t],extra[t-r]+table[r].other);
            if (extra[t]<0) continue;
            int score=table[m].leading+extra[t]+4*((faces-x)/2);
            if (score>=threshold) least=min(least,x);
            if (x<=20) small=max(small,score);
            if (x<=23 && m<x) assert(score<threshold);
        }
        cout<<m<<" "<<table[m].leading<<" "<<table[m].other<<" "<<least<<" "<<small<<"\n";
        global=max(global,small);
    }
    cout<<"maximum with x<=20: "<<global<<"\n";
    assert(global==722 && global<threshold);
}
