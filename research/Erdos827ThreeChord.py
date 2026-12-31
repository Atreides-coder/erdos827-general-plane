"""Integer certificates for common-radius triples. No new geometric assumptions in the scorer."""
from pathlib import Path
from tempfile import TemporaryDirectory
import subprocess

root = Path(__file__).resolve().parent
source = (root / "Erdos827RootedLinks.cpp").read_text()
assert source.count("if(s<lo)") == 1
# Keep all 156 six-link classes, including the two formerly screened out.
# Keep the original score (a=4, b=0) and only change which local minima we record.
source = source[:source.index("int main(")]
source = source.replace("struct Row {", """
int mode, stat[32768];
I minima[3]={};
struct Row {""")
source = source.replace("if(s<lo)", """
        int h=0, e=0;
        for(int i=0;i<7;i++){
            int z=stat[v[i]];
            if(z<0)return;
            h+=(z>=14);
            e+=z;
        }
        if(h>=2)return;
        assert(e%3==0);
        // h=1: mark-free extensions of the unique complete six have e=45.
        int bucket=h+(mode==2 && h && e>45);
        if(!minima[bucket] || s<minima[bucket]) minima[bucket]=s;
        if(s<lo)""")
source += r"""
int main(){
    cin>>mode;
    assert(mode==1||mode==2);
    classify();init_root();
    for(int i=0;i<32768;i++){
        int f=0,e=__builtin_popcount(i);
        for(int j=0;j<6;j++)f+=deg(i,j)==5;
        bool ok=mode==1 ? (e<=14) : ((e<=11&&f<=2)||e==15);
        stat[i]=ok?e:-1;
    }
    rows[0].read();
    assert(rows[0].a==4 && rows[0].b==0);
    unrestricted=true;
    enumerate(false);
    cout<<"minima";
    for(I s:minima)cout<<" "<<s;
    cout<<endl;
}
"""
D = 7*504*120*10**10
with TemporaryDirectory() as d:
    exe = Path(d)/"three"
    src = exe.with_suffix(".cpp")
    src.write_text(source)
    subprocess.run(["c++","-std=c++17","-O3","-fsanitize=signed-integer-overflow",
                    "-fno-sanitize-recover=all",str(src),"-o",str(exe)],check=True)
    for mode, table in enumerate(["Rooted","Overlap"],1):
        w=(root/f"Erdos827{table}Weights.txt").read_text()
        row=w[w.index("154 4 10000000000 0"):]
        out=subprocess.check_output([str(exe)],input=str(mode)+"\n"+row,text=True)
        print(table,out.strip())
        a,b,c=map(int,out.split("minima")[-1].split())
        if mode==1:
            assert (a,b,c)==(1798745350481280,1533331185192096,0)
            assert 1716*a>729*D and 1709*a+7*b>728*D
        else:
            assert (a,b,c)==(1808960964811680,261533503044000,1005979298082720)
            assert 1716*a>733*D and 1709*a+4*b+3*c>731*D and 1709*a+7*b>730*D
print("OK")
