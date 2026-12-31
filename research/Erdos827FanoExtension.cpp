// Consequences of a seven-point Fano subset under the six-point obstruction.
// Compile with c++ -std=c++17 -O2 Erdos827FanoExtension.cpp -o /tmp/fano_ext
#define ERDOS827_USE_EIGHT
#include "Erdos827EightGlue.cpp"
using Lines=vector<int>;
using Pack=vector<Lines>;
int extensions=0, current_size=0;
map<int,int> labels;

bool inspect(const St& s){
    // The new vertex is 0, hence old triangle masks have the low bit clear.
    int count7=0,extra=0;
    for(int i=0;i<56;i++) if(i==__builtin_ctzll(s.C[i])){
        int covered=0,n=0;
        for(U z=s.C[i];z;z&=z-1){
            int t=rev8[__builtin_ctzll(z)];
            if(!(t&1)){n++;covered|=t;}
        }
        if(n==7)count7++;
        else if(n>1){assert(n==2&&pop(covered)==6);extra++;}
    }
    assert(count7==1);
    if(current_size==5)assert(extra==1);
    else assert(current_size==3);
    extensions++;
    if(current_size==3)return true;
    return false;
}

// Disjoint refers to triples, not their underlying point sets.
bool clique(const Pack& blocks,int need){
    if(!need)return true;
    for(int i=0;i+need<=int(blocks.size());i++){
        Pack next;
        for(int j=i+1;j<int(blocks.size());j++){
            bool ok=true;
            for(int u:blocks[i])for(int v:blocks[j])if(u==v)ok=false;
            if(ok)next.push_back(blocks[j]);
        }
        if(clique(next,need-1))return true;
    }
    return false;
}
void check_orbit(){
    set<int> lines={7,25,97,42,82,76,52};
    set<pair<int,int>> orbit;
    int aut=0;
    array<int,7> p={0,1,2,3,4,5,6};
    do{
        auto act=[&](int m){int out=0;for(int i=0;i<7;i++)if(m>>i&1)out|=1<<p[i];return out;};
        bool ok=true;for(int l:lines)if(!lines.count(act(l)))ok=false;
        if(ok){int x=act(14),y=act(112);orbit.insert({min(x,y),max(x,y)});aut++;}
    }while(next_permutation(p.begin(),p.end()));
    assert(aut==168&&orbit.size()==42);
    for(int x=0;x<128;x++)for(int y=x+1;y<128;y++)
        if(pop(x)==3&&pop(y)==3&&!(x&y)&&!lines.count(x)&&!lines.count(y))
            assert(orbit.count({x,y}));
}
int main(){
    check_orbit();
    initialize_eight();
    // S7 acts on old points, fixing the extension point 0.
    P8.erase(remove_if(P8.begin(),P8.end(),[](const auto&p){return p[1]!=1;}),P8.end());
    assert(P8.size()==5040);
    set<Support> layer={Support{}};
    on_solution=inspect;
    for(current_size=0;current_size<=5;current_size++){
        if(current_size){
            set<Support> next;
            for(const Support&q:layer)for(int z=1;z<256;z+=2)if(pop(z)==4){
                bool ok=true;
                for(int m:q)if(pop(m&z)>2)ok=false;
                if(!ok)continue;
                Support r=q;r.push_back(z);next.insert(canonical(r));
            }
            layer=std::move(next);
        }
        for(const Support&q:layer){
            extensions=0;
            bool early=check(q);assert(!early||current_size==3);
            cerr<<"k="<<current_size<<" sets";
            for(int z:q)cerr<<" "<<z;
            cerr<<" solutions_or_first_hit="<<extensions<<"\n";
            if(extensions){
                if(current_size==3)assert(q==Support({15,51,195}));
                else assert(q==Support({15,51,85,153,225}));
                labels[current_size]+=extensions;
            }
        }
    }
    assert(labels.size()==2&&labels[5]==1728);
    // Extract the 30 labelled Fano systems on seven points.
    Pack p;
    for(const auto&s:K7[0]){
        Lines f;
        for(int i=0;i<35;i++)if(__builtin_popcountll(s.cc[i])==7)f.push_back(triangles[i]);
        assert(f.size()==7);
        for(int x:f)for(int y:f)if(x!=y)assert(pop(x&y)==1);
        for(int omit:f){
            Lines g;
            for(int x:f)if(x!=omit)g.push_back(x);
            p.push_back(g);
        }
    }
    sort(p.begin(),p.end());
    assert(p.size()==210&&adjacent_find(p.begin(),p.end())==p.end());
    // A three-line star has representative 7,25,97.
    Pack avoid;
    for(auto&v:p){
        bool ok=true;
        for(int x:v)if(x==7||x==25||x==97)ok=false;
        if(ok)avoid.push_back(v);
    }
    assert(!clique(p,6));
    assert(!clique(avoid,5));
    cerr<<"No six disjoint six-line blocks. No five avoiding the star.\n";
}
