// A deletion-free reverse unit propagation checker. Usage: program file.cnf file.rup
#include <algorithm>
#include <cstdlib>
#include <fstream>
#include <iostream>
#include <stdexcept>
#include <string>
#include <vector>
using namespace std;
void require(bool ok) { if (!ok) throw runtime_error("Invalid trace/input"); }
struct Checker {
    int n;
    vector<vector<int>> clauses,watch;
    vector<int> units,trail;
    vector<signed char> value;
    Checker(int nn): n(nn),watch(2*n+1),value(2*n+1,0){}
    vector<int> read(istream& in){
        vector<int> c;
        for(int x;;){
            require(bool(in>>x) && x>=-n && x<=n);
            if(!x) return c;
            c.push_back(x);
        }
    }
    void insert(const vector<int>& c) {
        require(!c.empty());
        if(c.size()==1){units.push_back(c[0]);return;}
        int idx=clauses.size();
        for(int i=0;i<2;i++)watch[n+c[i]].push_back(idx);
        clauses.push_back(c);
    }
    bool settrue(int x){
        if(value[n+x])return value[n+x]==1;
        value[n+x]=1;
        value[n-x]=-1;
        trail.push_back(x);
        return true;
    }
    bool conflict(const vector<int>& c){
        fill(value.begin(),value.end(),0);
        trail.clear();
        for(int x:c)if(!settrue(-x))return true;
        for(int x:units)if(!settrue(x))return true;
        for(size_t i=0;i<trail.size();++i){
            int f=-trail[i];
            auto &list=watch[n+f];
            for(size_t j=0;j<list.size();){
                int idx=list[j];
                auto& a=clauses[idx];
                if(a[0]==f)swap(a[0],a[1]);
                require(a[1]==f);
                if(value[n+a[0]]>0){++j;continue;}
                size_t k=2;
                while(k<a.size() && value[n+a[k]]<0)++k;
                if(k<a.size()){
                    swap(a[1],a[k]);
                    watch[n+a[1]].push_back(idx);
                    list[j]=list.back();list.pop_back();
                }else{
                    if(!settrue(a[0]))return true;
                    ++j;
                }
            }
        }
        return false;
    }
};
int main(int argc,char** argv){
    require(argc==3);
    ifstream a(argv[1]),b(argv[2]);
    string p,cnf;int n,m;
    require(bool(a>>p>>cnf>>n>>m)&&p=="p"&&cnf=="cnf"&&n>0&&m>0);
    Checker g(n);
    for(int i=0;i<m;++i)g.insert(g.read(a));
    a>>ws;require(a.eof());
    for(int i=1;;++i){
        auto c=g.read(b);
        if(!g.conflict(c)){cerr<<"failed on line "<<i<<endl;return 1;}
        if(c.empty()){
            b>>ws; require(b.eof());
            cout<<"verified "<<i<<" RUP clauses"<<endl;return 0;
        }
        g.insert(c);
    }
}
