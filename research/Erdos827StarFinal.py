from Erdos827StarLink import *
EXTRA=Path('Erdos827StarTables/827starplus')
def keepers(i,folder=EXTRA):
    fp=folder/('%02d'%i)
    return {j:q for j,q in map(json.loads,fp.read_text().splitlines())}if fp.exists()else {}
def phase2(i,n=24,folder=EXTRA):
    B,_=extra0(i)
    folder.mkdir(exist_ok=True)
    done=keepers(i,folder);left=[]
    with (folder/('%02d'%i)).open('a')as out:
        for j,E in gaps(i):
            if j in done:continue
            if ranks(i,E)<5:continue
            R=output(i,E,n,B)
            if not R:
                X=seed0(i);g0=rootscap(X,B,E)
                print('gap',i,j,show(E),[(str(sig(X,g,k))if g else 'inf')for k,g in enumerate(g0)],flush=True)
                left.append(j)
                continue
            print(json.dumps([j,R],separators=(',',':')),file=out,flush=True)
    print('end',i,len(gaps(i)),len(left),left,flush=True)
if __name__=='__main__':
    for i in map(int,sys.argv[1:]):phase2(i)
