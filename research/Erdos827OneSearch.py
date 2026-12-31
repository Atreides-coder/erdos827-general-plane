from Erdos827OnePassive import *
from pathlib import Path
def main(order=(0,3,4,5,1,2)):
    ep.relation=lambda P:eqtable(P)
    for i in order:
        m=M[i]
        degree_check(m)
        for T,c in reps0(m):
            dest=Path("Erdos827PassiveJobs")/f"{i}-{''.join(map(str,T))}-{c}"
            if dest.exists():continue
            nd=discovery(m,T,c,12000)
            lines=[]
            for j in range(39):
                kind,_=prep(m,T,c,j)
                if kind!='use':continue
                if j not in nd:
                    print('missing',i,T,c,j,flush=True)
                    continue
                a,b,l,q=nd[j]
                L=peers(m,T,c,j)
                A=points(m,a)[b]
                line=[i,''.join(map(str,T)),c,j,a,b,l]
                for x in q:
                    try: result=evaluate(L,A+[x])
                    except (AssertionError,ValueError,ZeroDivisionError) as e: result='error'
                    if result not in ('transitive',) and ('=' not in result or int(result.split('=')[-1])>6):
                        print('residual',i,T,c,j,a,b,l,x,result,flush=True)
                    line.append(result)
                lines.append(' '.join(map(str,line)))
            dest.write_text('\n'.join(lines)+'\n')
            print('done',i,T,c,len(lines),flush=True)
            start.cache_clear()
            eqtable.cache_clear()
            points.cache_clear()
if __name__=='__main__':main()
