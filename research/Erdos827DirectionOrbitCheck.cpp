#include <algorithm>
#include <array>
#include <cassert>
#include <iostream>
#include <vector>
using namespace std;
struct P {
 array<int,3> T;
 int M;
};
int tri(int a,int b,int c){return (1<<a)+(1<<b)+(1<<c);}
bool disjoint(const P&a,const P&b){for(int i:a.T)for(int j:b.T)if(i==j)return false;return true;}
int main(){
 P x={{7,11,21},31};
 for(int n=5;n<=8;n++){
 vector<P> w;long long count=0;
 for(int a=0;a<n;++a)for(int b=0;b<n;++b)for(int c=0;c<n;++c)for(int d=0;d<n;++d)for(int e=0;e<n;++e){
 int mask=(1<<a)|(1<<b)|(1<<c)|(1<<d)|(1<<e);
 if(__builtin_popcount(mask)!=5)continue;
 P p={{tri(a,b,c),tri(a,b,d),tri(a,c,e)},mask};
 if(disjoint(x,p))w.push_back(p);
 }
 for(auto &p:w)for(auto &q:w)if((p.M|q.M|x.M)==(1<<n)-1 && disjoint(p,q))count++;
 for(int k=2;k<=n-5;k++)count/=k;
 cout<<n<<" "<<count<<"\n";
 }
}
