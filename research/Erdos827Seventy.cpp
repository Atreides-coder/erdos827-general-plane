// Run from repository root: python3 tools/replay.py --hits (C++17 for this check).
// Exhausts 2^20 local supports on six labelled points. No external libraries.
#include <algorithm>
#include <cstdio>
#include <cstdlib>
using namespace std;
int cnt(int s){return __builtin_popcount(unsigned(s));}
int low(int s){return s&-s;}
int ix(int s){return __builtin_ctz(unsigned(s));}
void check(bool b){if(!b)abort();}
int main(){
 int A[15],R[20],V[15]={},H[15]={},ad[20][3],p=0,q=0;
 int perfect=0,T=0;
 for(int s=0;s<64;++s){
    if(cnt(s)==2){if(s==3||s==12||s==48)perfect|=1<<p;A[p++]=s;}
    if(cnt(s)==3){if((s&3)&&(s&12)&&(s&48))T|=1<<q;R[q++]=s;}
 }
 check(p==15&&q==20&&cnt(T)==8);
 for(int i=0;i<20;++i){
    int k=0;
    for(int j=0;j<15;++j){
       if(!(A[j]&R[i]))H[j]|=1<<i; // triples inside L_j = C minus edge j
       if((A[j]&R[i])==A[j])V[j]|=1<<i,ad[i][k++]=j;
    }
    check(k==3);
 }
 for(int e=0;e<=7;++e){
    int n=7-e;
    for(int l=0;l<=e;++l){
       int y=(e-1)*(e-1)+l*(n+max(0,n-3));
       check(y>=e-1+4*l);
       check(4*y>=9*e-14+12*l);
    }
 }
 int all[16],cover[16],sup[1<<15]={},best=999;
 fill_n(all,16,999);fill_n(cover,16,999);
 for(int s=0;s<1<<20;++s){
    int missed=0,vertices=0,n[15],freq[5]={},t=cnt(s);
    for(int j=0;j<15;++j){
       if(!(s&H[j]))missed|=1<<j,vertices|=A[j];
       ++freq[n[j]=cnt(s&V[j])];
    }
    int a=t,b=t,left=t;
    for(int u=s;u;u-=low(u)){
       int m=1;
       for(int j:ad[ix(u)])m=max(m,n[j]);
       a+=4-m;
    }
    for(int k=4;k>=2;--k){
       int use=min(left,freq[k]); b+=use*(4-k);left-=use;
    }
    b+=left*3;
    int score=max(a,b),j0=cnt(missed),jc=j0+(7-cnt(vertices))/2;
    for(int j=j0;j<=15;++j)all[j]=min(all[j],score);
    for(int j=jc;j<=15;++j)cover[j]=min(cover[j],score);
    if(score<=14&&jc<=5){
       check(j0==5&&jc==5);
       sup[missed]|=s;
    }
    if(missed&~perfect)continue;
    // Strengthened bound when the three complementary pairs form a perfect matching.
    int active=0;
    for(int j=0;j<15;++j)
       if(!(perfect>>j&1)&&cnt(H[j]&s)==1)active|=H[j]&s;
    int cost=t;
    for(int u=s&T;u;u-=low(u)){
       int m=1;
       for(int j:ad[ix(u)])m=max(m,n[j]);
       cost+=4-m;
    }
    for(int h=perfect;h;h-=low(h)){
       int faces=H[ix(h)],inside=faces&s,opt=999;
       for(int u=faces;u;u-=low(u))for(int v=u-low(u);v;v-=low(v)){
          int pair=low(u)|low(v),total=0;
          for(int l=inside;l;l-=low(l)){
             int r=low(l);
             int local=(pair&r)?((active&r)?7:4):3;
             for(int j:ad[ix(l)]){
                int extra=0;
                if(pair&r){
                   if(cnt(V[j]&pair)==2)continue;
                   int target=V[j]&inside&~r;
                   if(!target)continue;
                   check(cnt(target)==1&&!(target&pair));
                   extra=(target&active)?3:1;
                }
                local=min(local,4-n[j]+extra);
             }
             total+=local;
          }
          opt=min(opt,total);
       }
       cost+=opt;
    }
    best=min(best,4*max(cost,score)+5*cnt(s&T));
 }
 int z=0;for(int s:sup)z=max(z,cnt(s));
 printf("Max union for J=5 and score <=14: %d. Perfect weighted minimum x4: %d.\n",z,best);
 check(z<=10&&cover[5]>=13&&best>=84);
 puts("J  score-all  score-cover  bound-all  bound-cover");
 for(int j=0;j<=15;j++){
    int z4=max(12-2*j,2*j+4); // a pure five-set has no marked four-set
    int plain=(380+7*all[j]+7)/8+z4;
    int cov=-1;
    if(j>=3){
       int val=380+7*cover[j];
       if(j==5)val=max(val,min(380+7*13+2,380+6*13+15));
       if(j==3)val=(360*4+7*best+3)/4;
       cov=(val+7)/8+2*j;
    }
    printf("%2d %5d %10d %10d %10d\n",j,all[j],cover[j],plain,cov);
    check(plain>=70&&(j<3||cov>=70));
 }
}
