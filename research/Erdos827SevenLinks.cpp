// c++ -O3 -std=c++17 Erdos827SevenLinks.cpp -o /tmp/e827links
// /tmp/e827links < Erdos827SevenWeights.txt
// Pure integer verification, no graph library. See "七点联立" in the notes.
#include <algorithm>
#include <array>
#include <cassert>
#include <iostream>
#include <limits>
#include <vector>
using namespace std;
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
struct Row {
    I D,b,twist=0,lo=numeric_limits<I>::max(),diag[156]={},pairCost[156][156]={};
    int a,cap;
    void read(){
        int count;
        cin>>count>>a>>D>>b;
        assert(count==154||count==156);
        cap=count==154?13:15;
        assert((a==2||a==4)&&D==10000000000LL&&b>=0);
        for(int i=0;i<156;i++){
            int g=rep[i],e=__builtin_popcount(g),z=0;
            for(int x=0;x<6;x++)z+=deg(g,x)==0;
            diag[i]=D*(14*a*e+63*z)-b*(224*e+1008*z-384*(z>=2?z:0));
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
        cin>>n;
        while(n--){
            I w,l[6],s[156]={};
            cin>>w;assert(w>=0);
            for(I&v:l)cin>>v;
            int k;cin>>k;
            while(k--){
                int g;cin>>g;assert(0<=g&&g<32768&&rep[id[g]]==g);
                cin>>s[id[g]];
            }
            for(int i=0;i<156;i++){
                for(int j=0;j<156;j++)pairCost[i][j]-=w*112*s[i]*s[j];
                for(int x=0;x<6;x++){
                    I d=l[deg(rep[i],x)];
                    diag[i]-=w*(8*s[i]*s[i]-8*(2*d+1)*s[i]+d*(d+1));
                }
            }
        }
        cin>>n;assert(n==1);
        int v[4];cin>>twist;assert(twist>=0);
        for(int&x:v)cin>>x;
        assert(cin&&v[0]==1&&v[1]==3&&v[2]==-1&&v[3]==0);
        twist*=8;
        I maxd=0,maxp=0;
        for(auto d:diag)maxd=max(maxd,abs(d));
        for(auto &p:pairCost)for(auto x:p)maxp=max(maxp,abs(x));
        assert(Wide(7)*maxd+Wide(21)*maxp+Wide(630)*twist<numeric_limits<I>::max());
    }
    void update(int *p,int c){
        I s=-twist*c;
        for(int j=0;j<7;j++){
            s+=diag[p[j]];
            for(int k=0;k<j;k++)s+=pairCost[p[j]][p[k]];
        }
        lo=min(lo,s);
    }
};
Row rows[3];
// For each choice of the 20 triples avoiding label 6, precompute
// the six link graphs on the other five vertices, in inherited order.
unsigned short links[1<<20][6];
void enumerate(){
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
            for(;k<6;k++)if((p[k]=id[link(k)])>h)break;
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
            for(auto &r:rows)if(e<=r.cap)r.update(p,cost);
            cases[e>13]++;
        }
    }
    cout<<"Retained labelled cases (ties included) "<<cases[0]<<" + "<<cases[1]<<"\n";
}
int main(){
    classify();
    for(auto &r:rows)r.read();
    enumerate();
    for(auto &r:rows){
        int c=r.a==2?190:187;
        int goal=r.a==2?362:(r.cap==13?703:698);
        Wide surplus=Wide(1716)*r.lo+Wide(7*504)*(16*r.b*c-r.D*goal);
        cout<<"cap "<<r.cap<<" a "<<r.a<<" b "<<r.b<<" minimum "<<r.lo
            <<" positive surplus "<<(I)surplus<<endl;
        assert(surplus>0);
    }
}
