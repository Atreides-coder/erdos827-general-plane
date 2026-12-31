#define ERDOS827_SIX_LIBRARY
#include "Erdos827SixTest.cpp"
using Grid=vector<vector<F>>;
vector<F> interpolate(vector<F>v){
 int d=v.size()-1;
 vector<unsigned long>a(d+1),b(d+1);
 for(int i=0;i<=d;i++){a[i]=i;b[i]=v[i].v;}
 H h;nmod_poly_interpolate_nmod_vec(h.u,a.data(),b.data(),d+1);
 for(int i=0;i<=d;i++)v[i]=F(nmod_poly_get_coeff_ui(h.u,i));
 return v;
}
Grid bil(Poly A,Poly B){
 int n=A.m*B.n,m=B.m*A.n;
 Grid g(n+1,vector<F>(m+1));
 for(int x=0;x<=n;x++){
    for(int y=0;y<=m;y++)g[x][y]=result(A.value(x),A.n,B.value(y),B.n);
    g[x]=interpolate(g[x]);
 }
 for(int y=0;y<=m;y++){
   vector<F>v(n+1);
   for(int i=0;i<=n;i++)v[i]=g[i][y];
   v=interpolate(v);
   for(int i=0;i<=n;i++)g[i][y]=v[i];
 }
 return g;
}
void put(Grid g){
 cout<<g.size()-1<<" "<<g[0].size()-1;
 for(auto&v:g)for(auto x:v)cout<<" "<<x.v;
 cout<<"\n";
}
void put(Poly u){
 Grid g(u.m+1,vector<F>(u.n+1));
 for(int i=0;i<=u.m;i++)for(int j=0;j<=u.n;j++)g[i][j]=u.c[i][j];
 put(g);
}

// At the few exceptional duplicate-chord roots, impose the shared-edge equation
// after removing the cocircular factor.  Here S,T each mean either the chord
// endpoint 0 or the second intersection with the circle through 012.
void mark_filter(Arc X,Arc Y,int k,F special){
    Arc Z=arc(10,7,k);
    auto q=Table(X,Z).eq(7,52),r=Table(Y,Z).eq(7,52);
    for(F a:{W[0].z-X.z,special})for(F b:{W[0].z-Y.z,special}){
        assert(a.v&&b.v);
        P u=q.value(a),v=r.value(b);
        assert(u.a[q.n].v||v.a[r.n].v); // excludes infinity
        H g,h;
        for(int j=0;j<=q.n;j++)g.add(j,u.a[j]);
        for(int j=0;j<=r.n;j++)h.add(j,v.a[j]);
        g.meet(h);
        Point A={X.z+a,X.w+X.r/a},B={Y.z+b,Y.w+Y.r/b},C=W[2];
        auto az=P(C.z-A.z),bz=P(C.z-B.z);
        auto aw=P(C.w-A.w),bw=P(C.w-B.w);
        auto az1=P(Z.z-A.z,1),bz1=P(Z.z-B.z,1);
        auto aw1=P(Z.r,Z.w-A.w),bw1=P(Z.r,Z.w-B.w);
        P mark=az*bz*aw1*bw1-aw*bw*az1*bz1*P(0,0,1);
        H hm;
        for(int j=0;j<=4;j++)hm.add(j,mark.a[j]);
        g.meet(hm);
        assert(g.deg()==0);
    }
}
int main(int argc,char**argv){
    setup();
    bool dup=argc>1;
    set<Key>keys;
    int a,b;while(cin>>a>>b)keys.insert({a,b});
    Arc W0=arc(3,7,0);
    if(norm(W[2],{W0.z,W0.w}).v!=W0.r.v)W0=arc(3,7,1);
    assert(norm(W[2],{W0.z,W0.w}).v==W0.r.v);
    F s=W0.z-W[0].z;
    assert((-s).v==411593);
    for(int i:{0,1})for(int j:{0,1}){
        if(dup&&i==j)continue;
        auto X=arc(9,7,i),Y=arc(dup?9:10,7,j);
        assert((X.z-W[0].z).v==(i?832858:277300));
        Table xy(X,Y);
        for(auto [a,b]:keys){
            cout<<i<<" "<<j<<" "<<a<<" "<<b<<" ";
            put(xy.eq(a,b));
        }
        for(int k:{0,1}){
            if(dup){
                auto Z=arc(10,7,k);
                Table xz(X,Z),yz(Y,Z);
                cout<<i<<" "<<j<<" -1 "<<k<<" ";
                put(bil(xz.eq(7,52),yz.eq(7,52)));
                mark_filter(X,Y,k,s);
            }
            auto Z=arc(12,7,k);
            Table xz(X,Z),yz(Y,Z);
            cout<<i<<" "<<j<<" -2 "<<k<<" ";
            put(bil(xz.eq(7,50),yz.eq(7,dup?50:49)));
        }
    }
}
