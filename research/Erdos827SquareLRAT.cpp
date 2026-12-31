// Checks positive LRAT hints only. Deletions can be ignored because each
// earlier accepted clause is a logical consequence of the input CNF. 
#include <cstdio>
#include <vector>
#include <cstdlib>
#include <climits>
#include <cstring>
using namespace std;
static long long step_no;
[[noreturn]] static void bad(const char *m){
    fprintf(stderr,"Unverified step %lld: %s\n",step_no,m);
    exit(1);
}
static int integer(FILE *p){
    int c;
    do {c=getc_unlocked(p);}while(c!=EOF && c<=32);
    int sign=1;
    if(c=='-'){sign=-1;c=getc_unlocked(p);}
    if(c<'0'|| c>'9')bad("expected integer");
    int x=0;
    do{
        if(x>(INT_MAX-9)/10)bad("overflow");
        x=x*10+c-'0'; c=getc_unlocked(p);
    }while(c>='0' && c<='9');
    if(c>32)bad("bad integer terminator");
    return x*sign;
}
int main(int argc,char**argv){
    if(argc!=3) bad("usage: square-check input.cnf proof.lrat");
    FILE* input=fopen(argv[1],"r"); FILE* proof=fopen(argv[2],"r");
    if(!input||!proof)bad("cannot open files");
    int n,m;
    if(fscanf(input,"p cnf %d %d",&n,&m)!=2||n<1||n>10000000||m<0||m>10000000)bad("unexpected header");
    vector<vector<int>> db(1);
    auto clause=[&](FILE *f){
        vector<int> C;
        for(int lit;(lit=integer(f));){
            if(abs(lit)>n)bad("bad literal");
            C.push_back(lit);
        }
        return C;
    };
    for(int i=1;i<=m;i++)db.push_back(clause(input));
    for(int c;(c=fgetc(input))!=EOF;)if(c>32)bad("extra input");
    vector<int> val(n+1), trail;
    while(true){
        step_no=integer(proof);
        int c;
        do {c=getc_unlocked(proof);} while(c!=EOF && c<=32);
        if(c=='d'){while(integer(proof)!=0){}continue;}
        if(c==EOF||ungetc(c,proof)==EOF)bad("truncated proof");
        if(step_no!=(long long)db.size())bad("ids must be consecutive");
        vector<int> C=clause(proof);
        bool contradiction=false;
        auto assign=[&](int lit){
            int& z=val[abs(lit)];
            if(z==-lit)contradiction=true;
            else if(!z){z=lit;trail.push_back(abs(lit));}
        };
        for(int lit:C)assign(-lit);
        for(int j;(j=integer(proof));){
            if(j<0||j>=step_no)bad("RAT or invalid forward reference");
            if(contradiction) continue;
            bool skip=false; int lone=0;
            for(int lit:db[j]){
                int value=val[abs(lit)];
                if(value==lit){skip=true;break;}
                if(!value){
                    if(lone && lone!=lit){skip=true;break;}
                    lone=lit;
                }
            }
            if(skip)continue;
            if(lone)assign(lone);
            else contradiction=true;
        }
        if(!contradiction)bad("hints do not give a conflict");
        if(C.empty()){
            printf("VERIFIED %s  %d input clauses  %lld RUP steps\n",argv[1],m,step_no-m);
            return 0;
        }
        for(int i:trail)val[i]=0;
        trail.clear();
        db.push_back(std::move(C));
    }
}
