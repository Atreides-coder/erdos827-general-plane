// 5 variables: slope s and four hyperbola parameters.
#include <flint/fmpz_mpoly.h>
#include <flint/fmpz_mpoly_factor.h>
#include <flint/nmod_poly.h>
#include <flint/nmod.h>
#include <array>
#include <vector>
#include <algorithm>
#include <map>
#include <cassert>
#include <iostream>
#include <string>
#ifdef NDEBUG
#error Assertions are required
#endif
using namespace std;
fmpz_mpoly_ctx_t ctx;
struct P{
 fmpz_mpoly_t p;
 P(long t=0){fmpz_mpoly_init(p,ctx);fmpz_mpoly_set_si(p,t,ctx);}
 ~P(){fmpz_mpoly_clear(p,ctx);}
 P(const P &x):P(){fmpz_mpoly_set(p,x.p,ctx);}
 P(P&&x) noexcept:P(){fmpz_mpoly_swap(p,x.p,ctx);}
 P& operator=(P x){fmpz_mpoly_swap(p,x.p,ctx);return *this;}
 bool zero()const{return fmpz_mpoly_is_zero(p,ctx);}
 long deg(int i=0)const{return fmpz_mpoly_degree_si(p,i,ctx);}
 long len()const{return fmpz_mpoly_length(p,ctx);}
 string fmt()const{const char* names[]={"s","a","b","c","d"};char *u=fmpz_mpoly_get_str_pretty(p,names,ctx);string s=u;flint_free(u);return s;}
};
P var(int i){P x;fmpz_mpoly_gen(x.p,i,ctx);return x;}
P operator+(const P&x,const P&y){P z;fmpz_mpoly_add(z.p,x.p,y.p,ctx);return z;}
P operator-(const P&x,const P&y){P z;fmpz_mpoly_sub(z.p,x.p,y.p,ctx);return z;}
P operator-(const P&x){return P()-x;}
P operator*(const P&x,const P&y){P z;fmpz_mpoly_mul(z.p,x.p,y.p,ctx);return z;}
P operator/(const P&x,const P&y){P z;assert(fmpz_mpoly_divides(z.p,x.p,y.p,ctx));return z;}
P prim(const P&x){P c;slong v=0;assert(fmpz_mpoly_content_vars(c.p,x.p,&v,1,ctx));return x/c;}
struct V{P x,y;};
V operator*(const V&a,const V&b){return {a.x*b.x-a.y*b.y,a.x*b.y+a.y*b.x};}
V operator-(const V&a,const V&b){return {a.x-b.x,a.y-b.y};}
V operator+(const V&a,const V&b){return {a.x+b.x,a.y+b.y};}
P det(const V&a,const V&b){return a.x*b.y-a.y*b.x;}
P par(int i){P p=var(i/2+1);return i%2?-p:p;}
V pt(P a){return {a*a,1};} // divided by a
struct Row{
 int i,j,k;bool circ;
 int pivot()const{return i;}
 P eval(V X,P h)const{
    P a=par(i),b=par(j),t=par(k);
    V u=X*V{a,0}-pt(a)*V{h,0},v=X*V{b,0}-pt(b)*V{h,0};
    V r{a*t,-1},s{b*t,-1};
    return circ?det(u*r,v*s):det(u*v,r*s);
 }
};
vector<Row> list(int a,int c,int d,bool pair){
 vector<Row> z{{a,c,d,false},{a,d,c,false},{c,d,a,false},{a,c,d,true}};
 if(!pair)z.push_back({a,d,c,true});
 return z;
}
struct Form{P l,m,n;};
Form form(Row q,int i){
 P a=par(i),s=var(0);V v=pt(a),t{1,s};
 P u=q.eval(v,a),w=q.eval(t,0),r=q.eval(v+t,a)-u-w;
 return {u,r,w};
}

// Independently compare against a Sylvester determinant over a prime field.
void crossCheck(const P& f,const P& g,const P& res){
 const long p=1000003;
 nmod_t mod;nmod_init(&mod,p);
 int m=f.deg(),n=g.deg(),D=m+n;
 for(int u:{2,19,31}){
   ulong alpha[5]={0,ulong(3*u+1),ulong(7*u-3),ulong(11*u-2),ulong(17*u+5)};
   long a[8][8]={};
   for(int h=0;h<2;h++){
     int k=h?n:m;slong v=0;
     for(ulong i=0;i<=k;i++){
       P c;fmpz_mpoly_get_coeff_vars_ui(c.p,(h?g:f).p,&v,&i,1,ctx);
       long b=fmpz_mpoly_evaluate_all_nmod(c.p,alpha,ctx,mod);
       for(int j=0;j<D-k;j++)a[j+(h?n:0)][i+j]=b;
     }
   }
   long z=1;
   for(int i=0;i<D;i++){
      int j=i;while(j<D&&!a[j][i])j++;
      if(j==D){z=0;break;}
      if(j!=i){swap(a[j],a[i]);z=p-z;}
      long c=a[i][i],iv=1;z=z*c%p;
      for(int k=p-2;k;k>>=1,c=c*c%p)if(k&1)iv=iv*c%p;
      for(int l=i+1;l<D;l++){
        long t=a[l][i]*iv%p;
        for(int k=i;k<D;k++)a[l][k]=(a[l][k]+p-t*a[i][k]%p)%p;
      }
   }
   long w=fmpz_mpoly_evaluate_all_nmod(res.p,alpha,ctx,mod);
   assert(z==w||z+w==p);
 }
}

P resultant(Row seed,Row g,Row h,int i){
 auto [u,m,n]=form(seed,i);assert(u.zero());
 auto pull=[&](Row q){
  auto [a,b,c]=form(q,i);
  P r=a*n*n-b*m*n+c*m*m;
  if(a.zero())r=r/m;
  if(q.circ && seed.circ)r=r/(1+var(0)*var(0));
  assert(!r.zero());
  auto rr=prim(r);
  assert(rr.deg()==4-(a.zero()?1:0)-(q.circ&&seed.circ?2:0));
  return rr;
 };
 P f=pull(g),k=pull(h),res;
 int n0=max(f.deg(),k.deg());assert(n0>=1&&n0<=4);
 P A[5],B[5],H[4][4];slong v=0;
 for(ulong j=0;j<=n0;j++){
    fmpz_mpoly_get_coeff_vars_ui(A[j].p,f.p,&v,&j,1,ctx);
    fmpz_mpoly_get_coeff_vars_ui(B[j].p,k.p,&v,&j,1,ctx);
    for(int i=0;i<j;i++){
       P h=A[j]*B[i]-A[i]*B[j];
       for(int w=i;w<j;w++)H[w][i+j-1-w]=H[w][i+j-1-w]+h;
    }
 }
 auto sub=[&](int i,int j){return H[0][i]*H[1][j]-H[0][j]*H[1][i];};
 if(n0==1)res=H[0][0];
 if(n0==2)res=sub(0,1);
 if(n0==3)res=sub(0,1)*H[2][2]-sub(0,2)*H[2][1]+sub(1,2)*H[2][0];
 if(n0==4)for(int i=0;i<4;i++)for(int j=i+1;j<4;j++){
   int k=0;while(k==i||k==j)k++;int l=6-i-j-k;
   res=res+((i+j)%2?1:-1)*sub(i,j)*(H[2][k]*H[3][l]-H[2][l]*H[3][k]);
 }
 for(int j=0;j<abs(f.deg()-k.deg());j++)res=res/(f.deg()>k.deg()?A[n0]:B[n0]);
 crossCheck(f,k,res);
 return res;
}
int mask(Row r){return (1<<r.i)|(1<<r.j)|(r.circ?0:1<<r.k);}
P make(array<Row,3> l,int w){
 auto r=l[w],g=l[(w+1)%3],h=l[(w+2)%3];
 int m=mask(r)&mask(g)&mask(h);if(!m)m=mask(r)&(mask(g)|mask(h));if(!m)m=mask(r);
 int pole=__builtin_ctz(m);
 return resultant(r,g,h,pole);
}

P iso(Row r){
 P p=par(r.i),q=par(r.j),t=par(r.k);
 auto dist=[&](P a,P b){return (a-t)*(a-t)*(1+a*a*t*t)*b*b;};
 return (dist(p,q)-dist(q,p))/((p-q)*t);
}
void testDeg(Row r,Row g,Row h){
 P p=par(r.i),q=par(r.j),s=var(0);
 V a=pt(p)*V{q,0},b=pt(q)*V{p,0};
 P t=par(r.k);
 V X=pt(t)*V{p*q,0}+((a-b)*V{0,s*t});
 auto line=[&](Row l){
    P F=l.eval(X,t*p*q);assert(F.deg()==2);
    if(mask(l)&(1<<r.k))F=F/s;
    return F;
 };
 P f=line(g),k=line(h);
 if(f.deg()==1&&k.deg()==1){f=f*s;}
 P A[3],B[3];slong v=0;
 for(ulong i=0;i<=2;i++){
    fmpz_mpoly_get_coeff_vars_ui(A[i].p,f.p,&v,&i,1,ctx);
    fmpz_mpoly_get_coeff_vars_ui(B[i].p,k.p,&v,&i,1,ctx);
 }
 auto minor=[&](int i,int j){return A[i]*B[j]-A[j]*B[i];};
 P res=minor(2,1)*minor(1,0)-minor(2,0)*minor(2,0);
 P D=iso(r),common;
 assert(fmpz_mpoly_gcd(common.p,D.p,res.p,ctx));
 assert(fmpz_mpoly_total_degree_si(common.p,ctx)==0);
}

// Check the product over the 8 relabelings via one affine line mod a prime.
// Degree equality is mandatory. Repeated roots of order 3 are forbidden.
const ulong prime=1000000007;
struct Uni{
 nmod_poly_t v;
 Uni(){nmod_poly_init(v,prime);}
 ~Uni(){nmod_poly_clear(v);}
};
long degree=0; int nf=0,niso=0,nban=0,nright=0,nold=0;
void multiply(Uni& accum, const P& f, int type,int exp){
  long D=fmpz_mpoly_total_degree_si(f.p,ctx);
  assert(D>0&&D<100);
  nmod_t mod;nmod_init(&mod,prime);
  for(int l=0;l<8;l++){
    ulong u[100],v[100];
    for(ulong j=0;j<=D;j++){
      ulong a=13+j*617,b=27+j*151,c=81+j*73,d=139+j*43;
      if(!type&&(l&4))swap(a,b);
      if(type&&(l&4))swap(c,d);
      ulong alphas[5]={0,(l&1)?prime-a:a,(l&2)?prime-b:b,c,d};
      u[j]=j;v[j]=fmpz_mpoly_evaluate_all_nmod(f.p,alphas,ctx,mod);
    }
    Uni z;
    nmod_poly_interpolate_nmod_vec(z.v,u,v,D+1);
    assert(nmod_poly_degree(z.v)==D);
    for(int i=0;i<exp;i++) nmod_poly_mul(accum.v,accum.v,z.v);
    degree+=exp*D;nf+=exp;
  }
}
void process(Uni& accum,const P& p,int exp,int type,array<Row,3> rows,int w){
 auto same=[&](const P&q){return (p-q).zero()||(p+q).zero();};
 P a=var(1),b=var(2),c=var(3),d=var(4);
 if(p.len()<=2){
   for(int i=1;i<=4;i++){
     P x=var(i);
     if(same(x)){nban++;return;}
     for(int j=1;j<i;j++){
       P y=var(j);
       if(same(x+y)||same(x-y)||same(1+x*x*y*y)){nban++;return;}
     }
   }
   for(auto z:{a*b*c*d,a*a*c*d,b*b*c*d,a*a*b*c,b*b*a*c,a*a*b*d,b*b*a*d})
     if(same(z-1)||same(z+1)){nban++;return;}
   for(auto r:rows)if(r.circ && same(1+par(r.i)*par(r.j)*par(r.k)*par(r.k))){nright++;return;}
   // Three mirrors or conics pass through -c. This root uses the whole
   // multiplicity of the extraneous binomial on this chart.
   if(same(a*c*c*d-1)||same(b*c*c*d-1)||same(a*b*c*c-1)){
     assert(exp==1&&rows[w].circ);
     for(auto r:rows){
       if(r.circ&&r.k==4)continue;
       P prod=par(r.i)*par(r.j)*par(r.k)*c;
       assert(same(prod-1));
     }
     nold++;return;
   }
 }
 if(p.len()==6){
   assert(!rows[w].circ && same(iso(rows[w])));niso++;return;
 }
 multiply(accum,p,type,exp);
}
void report(Uni& f){
 assert(nmod_poly_degree(f.v)==degree);
 Uni deriv,d2,g,h;
 nmod_poly_derivative(deriv.v,f.v);
 nmod_poly_derivative(d2.v,deriv.v);
 nmod_poly_gcd(g.v,f.v,deriv.v);
 nmod_poly_gcd(h.v,g.v,d2.v);
 cout<<"ban "<<nban<<" iso "<<niso<<" right "<<nright<<" antipode "<<nold<<endl;
 cout<<"factors "<<nf<<" degree "<<degree<<" gcd1 "<<nmod_poly_degree(g.v)<<" gcd2 "<<nmod_poly_degree(h.v)<<endl;
 assert(nmod_poly_degree(h.v)==0);
}

int main(){
 fmpz_mpoly_ctx_init(ctx,5,ORD_LEX);
 int num=0;
 Uni joint;nmod_poly_one(joint.v);
 for(int t=0;t<2;t++){
 auto a=list(0,4,6,false), b=t?list(2,4,6,false):list(1,2,4,true), c=t?list(1,3,4,true):list(1,3,6,true);
 for(int i=0;i<a.size();i++)for(int j=0;j<b.size();j++)for(int k=0;k<c.size();k++){
   num++;
   array<Row,3> rows{a[i],b[j],c[k]};
   int w=t?0:1;
   for(int v:{0,1,2})if(rows[v].circ)w=v;
   if(!rows[w].circ)testDeg(rows[w],rows[(w+1)%3],rows[(w+2)%3]);
   auto res=make(rows,w);
   assert(res.zero()==(num==180));
   cout<<"row "<<num<<' '<<t<<i<<j<<k<<" n "<<res.len()<<flush;
   if(!res.zero()){
    fmpz_mpoly_factor_t f;fmpz_mpoly_factor_init(f,ctx);
    assert(fmpz_mpoly_factor(f,res.p,ctx));
    assert(fmpz_mpoly_factor_matches(res.p,f,ctx));
    for(int l=0;l<fmpz_mpoly_factor_length(f,ctx);l++){
      P p;fmpz_mpoly_factor_get_base(p.p,f,l,ctx);
      process(joint,p,fmpz_mpoly_factor_get_exp_si(f,l,ctx),t,rows,w);
      if(p.len()==6){
        assert(!rows[w].circ);
        P D=iso(rows[w]);assert((p-D).zero()||(p+D).zero());
      }
      cout<<" "<<p.len()<<"^"<<fmpz_mpoly_factor_get_exp_si(f,l,ctx);
      if(p.len()<=7)cout<<"("<<p.fmt()<<")";
    }
    fmpz_mpoly_factor_clear(f,ctx);
   }
   cout<<endl;
 }
 }
 assert(num==180);cout<<"rows "<<num<<" Sylvester checks "<<3*num<<endl;
 report(joint);
 fmpz_mpoly_ctx_clear(ctx);
}


