// Two independent affine sections of full pentads over F_10009[z]/(z^12+11).
#include <algorithm>
#include <array>
#include <cassert>
#include <iostream>
#include <vector>
#include <cstdint>
using namespace std;
#ifdef NDEBUG
#error Keep assertions enabled
#endif
constexpr int p=10009;
struct F {
    int c[12]={};
    bool operator==(const F& b)const {return equal(c,c+12,b.c);}
    F operator-(const F& b)const{
        F r;
        for(int i=0;i<12;i++) r.c[i]=(c[i]-b.c[i]+p)%p;
        return r;
    }
    F operator*(const F& b)const {
        int64_t a[24]={}; F r;
        for(int i=0;i<12;i++) for(int j=0;j<12;j++) a[i+j]+=c[i]*b.c[j];
        for(int i=0;i<12;i++) r.c[i]=(a[i]-11*a[12+i]+132LL*p*p)%p;
        return r;
    }
    F power(int n)const {
        F r{{1}},a=*this;
        while(n){if(n&1) r=r*a; n>>=1;a=a*a;}
        return r;
    }
    F inv()const{
        assert(!(*this==F{}));
        F r=power(p-2),a=power(p-1);
        for(int i=1;i<12;i++){a=a.power(p);r=r*a;}
        assert((*this)*r==F{{1}});
        return r;
    }
};
struct Pt {
    F x,y;
    bool operator==(const Pt& b)const{return x==b.x && y==b.y;}
    Pt operator-(const Pt& b)const{return {x-b.x,y-b.y};}
    Pt operator*(const Pt& b)const{return {x*b.x,y*b.y};}
    F len()const{return x*y;}
};
using Five=array<Pt,5>;
vector<Five> sides[2];
bool good(const Five& a){
    // numerator and denominator of -R^2. A nonzero denominator suffices.
    F l[5][5],num[10],den[10];int m=0;
    for(int j=1;j<5;j++)for(int i=0;i<j;i++)l[i][j]=(a[i]-a[j]).len();
    for(int k=2;k<5;k++)for(int j=1;j<k;j++)for(int i=0;i<j;i++){
        Pt b=a[j]-a[i],c=a[k]-a[i]; F det=b.x*c.y-b.y*c.x;
        if(det==F{})return false;
        num[m]=l[i][j]*l[i][k]*l[j][k];den[m]=det*det;
        for(int r=0;r<m;r++) if(num[r]*den[m]==num[m]*den[r])return false;
        m++;
    }
    return true;
}
int main(){
    int n,s;
    while(cin>>n>>s){
        Five a;
        for(Pt &b:a)for(F *x:{&b.x,&b.y})for(int &v:x->c){
            cin>>v;assert(cin && v>=0 && v<p);
        }
        for(int i=0;i<5;i++)for(int j=0;j<5;j++)if(s?i!=j:i<j){
            Pt u=a[j]-a[i];Pt scale{u.x.inv(),u.y.inv()};
            Five b{Pt{},Pt{F{{1}},F{{1}}}};
            int t=2;
            for(int k=0;k<5;k++) if(i!=k&&j!=k)b[t++]=(a[k]-a[i])*scale;
            sides[s].push_back(b);
        }
    }
    assert(sides[0].size()==1840 && sides[1].size()==3680);
    long long overlap=0,miss=0,counts[25]={};
    // Sort by first side orbit; the right files contain all conjugates.
    vector<Five> past;
    long long checked=0;
    for(auto a:sides[0]){
        if(find(past.begin(),past.end(),a)!=past.end()) continue;
        auto t=a;
        for(int i=0;i<12;i++){
            past.push_back(t);
            for(auto &b:t) b={b.x.power(p),b.y.power(p)};
        }
        assert(t==a);
        for(auto b:sides[1]){
            checked++;
            for(int i=2;i<5;i++) for(int j=2;j<5;j++) if(a[i]==b[j])overlap++;
            int trials=0;bool ok=false;
            for(int i=2;i<5 && !ok;i++)for(int j=2;j<5 && !ok;j++)for(int h=0;h<2&&!ok;h++){
                trials++;
                ok=good({a[h],a[i],a[i==4?2:i+1],b[j],b[j==4?2:j+1]});
            }
            if(!ok)for(int i=2;i<5&&!ok;i++)for(int h=0;h<2&&!ok;h++){
                trials++;
                auto &c=h?a:b,&d=h?b:a;
                ok=good({c[2],c[3],c[4],d[i],d[i==4?2:i+1]});
            }
            if(!ok)miss++;
            counts[trials]++;
        }
    }
    cout<<"Checked "<<checked<<" common points "<<overlap<<" misses "<<miss<<endl;
    for(int i=1;i<=24;i++)if(counts[i])cout<<i<<" "<<counts[i]<<endl;
    assert(miss==0 && overlap==0);
}
