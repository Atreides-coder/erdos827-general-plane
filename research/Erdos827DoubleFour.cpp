#define ERDOS827_USE_DOUBLESEVEN
#include "Erdos827DoubleSeven.cpp"
int main(){
    load7(); Support q; gen(q,4);
    assert(pool.size()==610);cerr<<"supports "<<pool.size()<<endl;
    nodes=tries=solutions=0;on_seven=found8;
    int i=0;
    for(auto&v:pool){
       setup(v);int p=0;
       for(int a=0;a<reps.size();a++)if(accept(reps[a])){p++;cout<<a;for(int z:v)cout<<" "<<z;cout<<"\n";}
       if(++i%50==0)cerr<<i<<" "<<p<<" "<<nodes<<" "<<tries<<" "<<solutions<<endl;
    }
    assert(solutions==188836);cerr<<"total "<<nodes<<" "<<tries<<" "<<solutions<<endl;
}
