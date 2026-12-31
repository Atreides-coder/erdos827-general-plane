#include <iostream>
#include <algorithm>
#include <vector>
#include <cassert>
using namespace std;
int pc[8192];int R;
int masks[16], ct[16], ar[16], lim=9;
long long top[16], roots=0;
void more(int n,const vector<int>&opts){
 top[n]++;
 if(n==lim){for(int i=0;i<n;i++)cout<<ar[i]<<" ";cout<<"\n"; return;}
 for(int i=0; i<int(opts.size());i++){
    int x=opts[i],ok=1;
    for(int w=x;w;w&=w-1)if(ct[__builtin_ctz(w)]==R){ok=0;break;}
    if(!ok)continue;
    ar[n]=x;
    for(int w=x;w;w&=w-1)ct[__builtin_ctz(w)]++;
    vector<int> nv;
    if(n+1<lim)for(int j=i+1;j<int(opts.size());j++)if(pc[opts[j]&x]<=2)nv.push_back(opts[j]);
    if(n+1+int(nv.size())>=lim)more(n+1,nv);
    for(int w=x;w;w&=w-1)ct[__builtin_ctz(w)]--;
 }
}
// residual 4 sets on 11, each pair intersects at most once; take one representative of each graph
void root(int m){
 int len=R*(R-1)/2;
 int bits[6][6]={},a=0,degree[6]={};
 for(int i=0;i<R;i++)for(int j=0;j<i;j++){
    if(m>>a&1){bits[i][j]=bits[j][i]=1;degree[i]++;degree[j]++;}a++;
 }
 if(4*R-__builtin_popcount(m)>11||*max_element(degree,degree+R)>4)return;
 int p[]={0,1,2,3,4,5};
 do{
 int b=0,u=0;for(int i=0;i<R;i++)for(int j=0;j<i;j++)b|=bits[p[i]][p[j]]<<u++;
 if(b<m)return;
 }while(next_permutation(p,p+R));
 roots++;
 int now=0;fill(ar,ar+R,2048);
 for(int i=0;i<R;i++)for(int j=0;j<i;j++)if(bits[i][j])ar[i]|=1<<now,ar[j]|=1<<now++;
 for(int i=0;i<R;i++)while(pc[ar[i]]<5)ar[i]|=1<<now++;
 fill(ct,ct+12,0);
 for(int i=0;i<R;i++)for(int w=ar[i];w;w&=w-1)ct[__builtin_ctz(w)]++;
 vector<int>nv;
 for(int i=0;i<2048;i++)if(pc[i]==5){
    int bad=0;for(int j=0;j<R;j++)bad|=pc[ar[j]&i]>2;
    if(!bad)nv.push_back(i);
 }
 cerr<<"root "<<R<<" "<<m<<" r="<<nv.size()<<endl;
 more(R,nv);
}

void triple(){
  // 0123, 0456, 0789, +1 4 7 A, +2 5 8 A, +3 6 9 A
  int C[]={15,113,897,1170,1316,1608};
  for(int i=0;i<R;i++)ar[i]=C[i]|2048;
  fill(ct,ct+12,0);
  for(int i=0;i<R;i++)for(int w=ar[i];w;w&=w-1)ct[__builtin_ctz(w)]++;
  vector<int>nv;
  for(int i=0;i<2048;i++)if(pc[i]==5){
    int bad=0;for(int j=0;j<R;j++)bad|=pc[ar[j]&i]>2;
    if(!bad)nv.push_back(i);
  }
  cerr<<"triple "<<R<<" "<<nv.size()<<endl;
  more(R,nv);
}
int main(){ ios::sync_with_stdio(false);cin.tie(nullptr);
 for(int i=1;i<8192;i++)pc[i]=pc[i/2]+(i%2);
 for(R=4;R<=6;R++)for(int m=0;m<1<<(R*(R-1)/2);m++)root(m);
 for(R=4;R<=6;R++)triple();for(int i=4;i<=lim;i++)cerr<<"n "<<i<<" "<<top[i]<<endl;
}
