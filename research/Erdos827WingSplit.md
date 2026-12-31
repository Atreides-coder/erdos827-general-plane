# 两对余人只交一人时，四翼可同时被这一人标记

在[五枚分量与相邻曲线](./Erdos827EqualityJoint.md)的十点中，记共边两枚为 $xya,xyb$，三翼为 $xcd,xef,xgh$，余人为 $L,M,N$。以下有两个结果。

* 同一人 $L$ 可以同时标记三翼及 $xya$，三翼的反足曲线可以分别使用 $LM,LN,LM$。九项混合比较均可为各自窗口的唯一比较，半径分量恰有这五枚，两枚共边三角形与三翼都各有两名标记扩张者。甚至能令任意四点的相似形状秩都等于三。因此不能仅由这些局部条件推出降秩。
* 当前两条不同的余人对已经出现，而第三翼重用其中一对时，在下述外端点为观察者且相关面简单的情形，必须补入至少一个来自别的半径的零标记窗比较。若恰需一个，其余五窗的标记位置全部强制。

这里只检验局部障碍。所构造的点集有 **1,178 个好五点**，不是十三点反例。验证用精确有理数和纸笔推导，未做 Lean 形式化。

## 1. 精确基点

| 点 | 横坐标 | 纵坐标 |
|---|---:|---:|
| $x$ | $0$ | $0$ |
| $L$ | $1/2$ | $0$ |
| $M$ | $8/145$ | $344/145$ |
| $N$ | $69/1370$ | $483/1370$ |
| $c$ | $26788/41225$ | $-13616/41225$ |
| $d$ | $12/25$ | $16/25$ |
| $e$ | $261/1930$ | $297/1930$ |
| $f$ | $57/290$ | $99/290$ |
| $g$ | $-592/23425$ | $-156/23425$ |
| $h$ | $-16/25$ | $12/25$ |
| $y$ | $232/3545$ | $416/3545$ |
| $a$ | $304/3065$ | $832/3065$ |
| $b$ | $5856750515114472/10913886760908265$ | $-7394789752739424/10913886760908265$ |

无三点共线、无四点共圆。半径 $1/2$ 恰出现于指定五枚。其余半径有 259 个只出现一次，11 个各出现两次。所以并未引入额外的五枚同半径组。十二个标记面全为单一比较，其中 $xyab$ 交换 $a,b$，$xyLa$ 交换 $y,a$，$xyMb$ 交换 $y,b$。其余九面来自下表，每行以观察对和末列任意两人构成标记面。

| 观察对 | 单点 |
|---|---|
| $cd$ | $x,L,M$ |
| $ef$ | $x,L,N$ |
| $gh$ | $x,L,M$ |

按十个三角形中等半径的无序对数 $0,1,2,3$ 统计五点组数，依次为 $1178,104,2,3$。去掉含任何标记面的窗口后，仍有比较的恰为九个指定的混合窗口，每窗恰有一项。特别地，$Lcdef,Lcdgh,Lefgh$ 都是好五点。按分量的局部公式计算，$6j+2z-5u+\sum\beta_T=6+18-25+3\cdot2/3=1$，所以这一实例也达到了正贡献的局部条件。全局求和式需要全坏，不能应用于本例。

## 2. 构造及三秩延拓

取 $x=0,L=(l,0)$，以 $x$ 作单位反演，反演点用撇号表示。$R(xuv)$ 等于 $1/(2\,\mathrm{dist}(x,u'v'))$。取单位向量 $n=((1-t^2)/(1+t^2),2t/(1+t^2))$，在直线 $n\cdot Z=1$ 上，取与从 $L'$ 引出的斜率为 $s,-s$ 的两条直线的交点 $u',v'$。于是 $xuv$ 的半径为 $1/2$，且 $R(xLu)=R(xLv)$，因为两条线关于 $xL'$ 对称。

$u,v$ 为观察对，$x,L$ 为单点的标记轨迹记为
$$
 H_{uv}(X,Y)=X^2-Y^2-lX+2BXY+CY=0,\qquad
 B=(l-P)/S,\quad C=S-BP,\quad (P,S)=u+v .
$$
这是中心为 $(u+v)/2$ 且过 $x,L$ 的无迹二次曲线，经过 $u,v$ 可直接代入上式并使用等半径条件，也可用[三次方向式](./Erdos827EqualityCubics.md)。下列有理参数下所需双曲线非退化，且只有本行所列反足对，后者亦可用坐标直接核对。

| $uv$ | $t$ | $s$ |
|---|---:|---:|
| $cd$ | $1/7$ | $4/5$ |
| $gh$ | $4/3$ | $1/4$ |
| $ef$ | $2$ | $3$ |
| $ya$ | $3$ | $4$ |

前两条曲线的 $(B,C)$ 为 $(-911/448,73/28)$ 与 $(709/288,19/9)$。相减，除去 $Y=0$ 得 $X=8/145$，取其上 $Y=344/145$ 的公共点 $M$。代回 $Y^2-(2BX+C)Y-X(X-l)=0$，该根的导数为 $137/58\ne0$。故这枚实根可在邻域内连续代数地选取。取 $H_{ef}$ 与直线 $Y=7X$ 的非原点交点为 $N$。最后将 $y'a'$ 关于 $xy'$ 反射，将 $M'y'$ 关于 $xM'$ 反射，所得两直线交于 $b'$。第一重反射保证 $R(xyb)=1/2$，第二重反射保证 $R(xyM)=R(xbM)$。由第一节基点及以下核验，所有分母和所需非零条件都可保持，有限张不等式在足够小的开邻域内仍成立。

按表序取八个 $t,s$ 和直线斜率 $7$ 及 $l=1/2$，从 $k=1$ 起编号。将第 $k$ 个参数改成原值加 $U+kV+k^2W$。所有点的坐标对 $U,V,W$ 代数。任意四点 $A,B,C,D$ 的四个相似归一坐标，是对 $P=C,D$ 分别取
$$
 \frac{(B-A)\cdot(P-A)}{|B-A|^2},\qquad
 \frac{\det(B-A,P-A)}{|B-A|^2}.
$$
在有理基点，715 组的上述四函数对 $U,V,W$ 的雅可比均秩三，见第 4 节。每组各取一个非零三阶子式，逆函数定理说明该组三个归一坐标在参数函数域上代数独立。也可取同一小开邻域中的一般实参数，剔除每组所选三函数的所有非零有理多项式的零集，这些零集是可数个无内点的闭集。可同时做到全部四点组秩至少三，且整体秩至多三。由此本节各种局部性质与任意四点以上的形状秩三完全相容。

## 3. 必须额外覆盖的六窗

以下重回真正的全坏假设，并使用[三标记结构](./Erdos827MovingConclusion.md)、无四标记及无全标记。仅考虑两翼重用余人对，记 $I=\{x,L,M\}, C=\{c,d\}, G=\{g,h\}$。假设两条反足曲线为 $C$ 配 $I$ 以及 $G$ 配 $I$，各自三个标记面均简单。特别地，两条曲线的反足对不经过 $x$。保留 $x+C+G$ 零标记的原条件。

这七人中，除了已覆盖的窗口，还要检验
$$
 W_L=L+C+G,\quad W_M=M+C+G,\qquad
 U_{uv}=I+u+v\quad(u\in C,\ v\in G).
$$
这里“已覆盖”只动用了两条反足曲线的六张标记面以及 $x+C+G$ 的混合比较。直接按所取 $I$ 中人数分类即可核对六窗穷尽。

**结论。** 六窗中至少一窗没有标记。若恰有一窗没有标记，重标号后该窗必为 $U_{cg}$，其余五窗依次只带下表的一张标记面。

| 窗 | 唯一标记面 |
|---|---|
| $W_L$ | $Lcdg$ |
| $W_M$ | $Mcgh$ |
| $U_{dg}$ | $xMdg$ |
| $U_{ch}$ | $xLch$ |
| $U_{dh}$ | $LMdh$ |

证明。每个 $U_{uv}$ 的四点面 $I+u,I+v$ 都好。故它的标记只能来自 $ijuv$，其中 $ij\subset I$。以 $u$ 为行、$v$ 为列，标记的颜色取 $ij$。

1. 每种颜色是一个匹配。否则如 $ijcg,ijdg$ 同标记，和已标记的 $ijcd$ 合为三标记。公共观察对只能是 $ij$，而 $ijcd$ 的唯一观察对是 $cd$，矛盾。同一行同色亦然。
2. $W_i$ 中的 $C+G$ 无标记，所以若有标记就形如 $i+C+v$ 或 $i+u+G$。前者使整列 $v$ 在两种含 $i$ 的颜色上均不可标记。否则如 $ijcv$ 标记，则 $ijcd,icdv,ijcv$ 同标记，公共观察对须为 $ic$，矛盾。后者同理禁掉整行的两种颜色。
3. 因此只要 $W_i$ 有标记，必有一行或一列只剩一种可用颜色。由匹配性质，该行或列中至少一格不带标记。若两张 $W$ 都不标记，已经有两窗。若仅一张标记，至少有两窗不标记。
4. 若两张 $W$ 都标记，同向禁色时，不论禁在同一列或不同列，总有至少两格无标记。同行情形也一样。恰一格无标记时，两张 $W$ 必分别禁一列、一行。取 $W_L$ 禁列 $g$、$W_M$ 禁行 $c$。交格 $cg$ 无色。余下两格 $dg,ch$ 被迫用 $xM,xL$，继而 $dh$ 只能用 $LM$。再加任意一张 $W$ 上的新标记，必禁掉这三色中的至少一个。得表。

每个被迫的零标记窗都须由恰交一点的两枚三角形见证，不能再用原分量的半径，因为没有一个窗完整含有原分量的两枚。这里说的是至少一条额外混合比较，不主张这些比较方程独立。若两条曲线没有重用余人对，或观察对含 $x$，上述网格结论未覆盖。仍缺把这些新比较与两条旧曲线和其余人的比较联立排除的证明。

## 4. 基点和全部四点形状的核对

运行下面的 Python 3 代码。只用标准库，需开启断言。类 J 同时记录函数值和三个一阶偏导。对 $M$ 的纵坐标从基点根做一步牛顿修正，只在有理基点求导，因原函数在该处为零，这一步给出的导数恰为隐函数导数。输出 rank 后的数字是秩不足三的四点组数，预期为 0。

~~~python
from fractions import Fraction as Q
from itertools import combinations as C
class J:
 def __init__(self,x,v=(0,0,0)):self.x=Q(x); self.v=v
 def __add__(a,b):
  b=j(b); return J(a.x+b.x,tuple(u+v for u,v in zip(a.v,b.v)))
 __radd__=__add__
 def __neg__(a): return J(-a.x,tuple(-u for u in a.v))
 def __sub__(a,b):return a+-b
 def __rsub__(a,b):return b+-a
 def __mul__(a,b):
  b=j(b);return J(a.x*b.x,tuple(u*b.x+v*a.x for u,v in zip(a.v,b.v)))
 __rmul__=__mul__
 def inv(a):return J(1/a.x,tuple(-u/a.x**2 for u in a.v))
 def __truediv__(a,b):return a*j(b).inv()
 def __rtruediv__(a,b):return b*a.inv()
def j(t):return t if isinstance(t,J) else J(t)
def dot(p,q):return sum(a*b for a,b in zip(p,q))
def sub(p,q):return tuple(a-b for a,b in zip(p,q))
def det(p,q):return p[0]*q[1]-p[1]*q[0]
def inv(p):return tuple(i/dot(p,p) for i in p)
def refl(p,q):return tuple(2*i*dot(q,p)/dot(p,p)-v for i,v in zip(p,q))
def wing(t,s):
 a,b=(1-t*t)/(1+t*t),2*t/(1+t*t)
 def p(r):
  k=(1-a/l)/(a+b*r)
  return inv((1/l+k,k*r))
 u,v=p(s),p(-s)
 P,S=[i+j for i,j in zip(u,v)]
 B=(l-P)/S
 return (u,v),B,S-B*P
def gen():
 H,J0,K,I=[wing(*w[i:i+2]) for i in range(0,8,2)]
 for (p,q),B,C0 in (H,J0,K,I):
  X,Y=[(a.x+b.x)/2 for a,b in zip(p,q)]
  assert X*X-Y*Y-l.x*X+2*B.x*X*Y+C0.x*Y!=0
 _,B,C0=H
 _,D,E=J0
 X=(E-C0)/(2*(B-D)); t=B*X+C0/2
 Y=j(Q(344,145))
 Y=Y-(Y*Y-2*t*Y-X*(X-l))/(2*(Y-t))
 M=X,Y
 _,B,C0=K
 s=w[8]; X=(l-C0*s)/(1-s*s+2*B*s)
 N=X,X*s
 y,a=I[0]
 p,q,r=map(inv,[y,a,M])
 v,u=refl(p,sub(q,p)),refl(r,sub(p,r))
 k=det(sub(r,p),u)/det(v,u)
 b=inv(tuple(i+k*h for i,h in zip(p,v)))
 return dict(zip('xabcdefghyLMN',[(j(0),j(0)),a,b,*H[0],*K[0],*J0[0],y,(l,j(0)),M,N]))
w=[J(a,(1,k,k*k)) for k,a in enumerate([Q(1,7),Q(4,5),Q(4,3),Q(1,4),2,3,3,4,7,Q(1,2)],1)]
l=w[9]; A=gen()
def tr(p,q,r):
 return p[0]*det(q[1:],r[1:])+p[1]*det(q[2:]+q[:1],r[2:]+r[:1])+p[2]*det(q[:2],r[:2])
def test(T):
 a,b,c,d=[A[i] for i in T]; z=sub(b,a)
 U=[(f(z,sub(p,a))/dot(z,z)).v for p in [c,d] for f in (dot,det)]
 return any(tr(*r) for r in C(U,3))
bad4=[''.join(t) for t in C(A,4) if not test(t)]
print('rank',len(bad4),bad4[:25])
assert not bad4
A={i:tuple(t.x for t in p) for i,p in A.items()}
for i,p in A.items():print(i,*p)
def sq(p):return dot(p,p)
def R(a,b,c):
 p,q=sub(b,a),sub(c,a)
 return sq(p)*sq(q)*sq(sub(p,q))/(4*det(p,q)**2)
tab={T:R(*(A[i] for i in T)) for T in C(sorted(A),3)}
assert {''.join(T) for T,r in tab.items() if r==Q(1,4)}==set('axy bxy cdx efx ghx'.split())
for t in C(A,4):
 o,*rest=t
 a,b,c=[sub(A[i],A[o]) for i in rest]
 assert sq(a)*det(b,c)+sq(b)*det(c,a)+sq(c)*det(a,b)!=0
def pairs(t):
 return [(''.join(a),''.join(b)) for a,b in C(C(sorted(t),3),2) if tab[a]==tab[b]]
marks={frozenset(t):pairs(t) for t in C(A,4) if pairs(t)}
assert len(marks)==12 and all(len(z)==1 for z in marks.values())
print('marks',list(marks.values()))
from collections import Counter
cnt=Counter()
mix=[]
for t in C(A,5):
 z=pairs(t)
 cnt[len(z)]+=1
 if z and not any(frozenset(u) in marks for u in C(t,4)):mix.append(z)
print(cnt,mix)
assert cnt=={0:1178,1:104,2:2,3:3}
assert len(mix)==9 and all(len(z)==1 for z in mix)
assert Counter(Counter(tab.values()).values())=={1:259,2:11,5:1}
~~~

