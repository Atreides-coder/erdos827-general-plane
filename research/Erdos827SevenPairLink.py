import subprocess
src=subprocess.check_output(['node','Erdos827ParMarked.mjs'],text=True)
head=src.split("proc ck(")[0].replace('(x,y,u,v)','(x,y,u,v,X,Y,U,V)')
cpp='''list L; int j,n,total;
proc ck(ideal II,string s){
 II=std(II); int k;
 for(k=1;k<=size(avoid)&&dim(II)>-1;k++){II=std(sat(II,ideal(avoid[k])));}
 if(II[1]!=1){n=n+1;L[n]=II;}
}
'''
# 8-variable ring dimensions, n counts cases.
print(head+cpp+'\nck('+src.split('\nck(',1)[1].split('quit;')[0])
print('map swap=R,X,Y,U,V,x,y,u,v;')
print('''int jj,jk;ideal A,B,CI;
proc runp(ideal sdata,poly ffone,poly fftwo){
 total=total+1;
 ideal sout=std(sdata);
 if(sout[1]!=1){sout=std(sat(sout,ideal(ffone)));}
 if(sout[1]!=1){sout=std(sat(sout,ideal(fftwo)));}
 if(sout[1]!=1){print(string(jj)+" "+string(jk)+" "+string(vdim(sout)));}
}
for(jj=1;jj<=n;jj++){
 for(jk=1;jk<=n;jk++){
 A=L[jj];B=L[jk];CI=A+swap(B);''')
def sub(a,b):return tuple(f'({x}-{y})'for x,y in zip(a,b))
def prod(a,b):
 x,y=a;u,v=b
 return (f'({x}*{u}-{y}*{v})',f'({x}*{v}+{y}*{u})')
def det(a,b):return f'({a[0]}*{b[1]}-{a[1]}*{b[0]})'
def points(prefix):
 u,v,x,y=('u','v','x','y') if not prefix else ('U','V','X','Y')
 A=[(f'(-1-{u})',f'(-{v})'),(f'(1-{u})',f'(-{v})'),(f'({u}-1)',v),(f'(1+{u})',v)]
 return A,(f'(2*{x}-1-{u})',f'(2*{y}-{v})')
first,x=points(False);second,y=points(True)
count=0
for i in range(2):
 for k in range(4):
  a,b=first[i],first[1-i]
  c,d=second[k],second[1-k%2]
  z,t=sub(prod(x,c),prod(a,y))
  # c * b and a * d not collinear
  co=det(prod(c,b),prod(a,d))
  # diagonal a,c nonzero
  norm='*'.join(f'({w}^2+{h}^2)' for w,h in (a,c))
  print(f'runp(CI+ideal({z},{t}),{norm},{co});')
  count+=1
print('}}print(n);print(total);quit;')
