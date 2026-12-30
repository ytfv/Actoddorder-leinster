# Alternating relations and the trace-two question in 19.79

This note proves a height test, a bound on the frequency of exceptions near the threshold, and a polynomial upper bound for the heights in a family of relations. The remaining question is whether the Springer hypotheses force a relation in the range covered by the test.

## 1. The relation being measured

Let $H\leq\mathrm{SL}_2(\mathbb Q)$. Write

$$
U(k)=\begin{pmatrix}1&k\\0&1\end{pmatrix},\qquad
V(s)=\begin{pmatrix}1&0\\s&1\end{pmatrix},\qquad
W_n(k)=V(n)U(k)V(-n).
$$

The $W_n(k)$ are **external**. No inclusion of a shear in $H$ is assumed. For an integer $n$, consider relations

$$
\prod_{i=1}^r W_n(k_i)f_i=I,\qquad
r\geq1,\quad 0\ne k_i\in\mathbb Z,\quad f_i\in H\setminus\{\pm I\}.
\tag{1}
$$

Write $f=D^{-1}\left(\begin{smallmatrix}a&b\\c&d\end{smallmatrix}\right)$ using the least positive common denominator. Thus $ad-bc=D^2$. Set $M(f)=\max(D,|a|,|b|,|c|,|d|)$. Let $m_H(n)$ be the least possible $\max_i M(f_i)$ in (1), with value $+\infty$ when no relation exists.

**Theorem 1.** If $n\geq100000$ and $m_H(n)\leq n-2$, then $H$ has a nonidentity element of trace two. There are no restrictions on the number of factors or the sizes of the nonzero exponents.

**Proof.** Suppose no such element exists. A nonscalar lower triangular matrix with equal diagonal entries squares to a nonidentity trace-two element. Thus every $f_i$ satisfies $b\ne0$ or $d\ne a$.

Conjugate (1) by $V(-n)$. Its blocks become $U(k)g$ with

$$
g=V(-n)fV(n)=\begin{pmatrix}A&B\\C&E\end{pmatrix}
=\frac1D\begin{pmatrix}a+nb&b\\c+n(d-a)-n^2b&d-nb\end{pmatrix}.
$$

Take a slope $t=y/x$ in $[-3/2,3]$. Put $P=A+Bt$ and $Q=C+Et$. We claim $Q\ne0$ and

$$
-\frac12\leq P/Q\leq\frac14.
\tag{2}
$$

* If $b\ne0$, then $BP>0$ since $|a/b|\le n-2$. Also $E/B=d/b-n\le -2$. The determinant identity gives $Q/P=E/B-1/(BP)<-2$, proving (2). Only the two ratios involving $b$ were used in this case.
* If $b=0$, put $w=d-a\ne0$. We have $|c+nw|\ge4(D+|a|+|d|)$. Indeed for $|w|\ge13$ this follows from $|c|\le n-2$ and $D,|a|,|d|\le n-2$. Otherwise $(a+d)^2=4D^2+w^2$ implies $|a+d|\ge2D+1$, so $4D+1\le w^2\le144$. It follows that $|w|\ge3$, $D\le35$ and $|a|+|d|=|a+d|<72$ since $ad=D^2>0$. Now $|c+nw|\ge2n$ suffices. Thus $|C|\ge4(1+|A|+|E|)$ and $|Q|\ge |C|-3|E|>4|P|$.

The new slope is $1/(k+P/Q)$. For a positive integer $k$ this lies in $(0,2]$, and for a negative integer $k$ it belongs to $[-4/3,0)$. All blocks send $[-3/2,3]$ into $[-3/2,2]$. Applying the rightmost block first, the starting slope $3$ cannot return to itself. This contradicts (1). $\square$

### The threshold is sharp for general subgroups

**Proposition.** For every $n\ge100000$ there is a free subgroup $H_n$ of rank two with no nonidentity unipotent and $m_{H_n}(n)=n-1$.

**Proof.** Put

$$
f=\begin{pmatrix}0&1\\-1&n-1\end{pmatrix},\qquad
h=\frac1{35}\begin{pmatrix}49&0\\49-n&25\end{pmatrix},
\qquad H_n=\langle f,h\rangle .
$$

Both determinants are one and both heights are at most $n-1$. Write $W=W_n(1)$. Direct multiplication gives

$$
WfW^{-1}h=
\begin{pmatrix}
-10n/7&5/7\\
-20n^2/7-7/5&10n/7
\end{pmatrix}.
$$

This has trace zero, so $(WfW^{-1}h)^4=I$, a relation of type (1).

Here is a uniform proof that every nonidentity element of $H_n$ is hyperbolic. On the real projective line use $r=y/(nx)$ and then $z=(r-s)/(1-s)$ with $s=(49-n)/(24n)$. In the $r$ coordinate, $h$ acts by $r\mapsto (25r+49/n-1)/49$ and $f$ acts by $r\mapsto 1-1/n-1/(n^2r)$. Thus in the $z$ coordinate their actions are

$$
h(z)=\lambda z,\qquad f(z)=z_1-\frac{\delta}{z-z_0},\qquad
\lambda=\frac{25}{49},\quad z_0=\frac{n-49}{25n-49},
\quad z_1=1-\frac{1}{n(1-s)},\quad \delta=\frac1{n^2(1-s)^2}.
$$

Set $A=[0.99,1.01]$ and $B=[0.039,0.041]$, with exact terminating decimals. We have $|z_0-0.04|<0.00002$, $|z_1-1|\le0.00001$ and $0<\delta\le10^{-10}$. Hence $f$ sends the complement of $B$ into the interior of $A$. Its inverse sends the complement of $A$ into the interior of $B$. These assertions include the point at infinity.

For every nonzero integer $j$, the sets $h^j(A\cup B)$ and $A\cup B$ are disjoint. It suffices by inversion to check $j>0$. One step takes $A$ below $A$ and $B$ below $B$. The only possible crossing is excluded by $0.99\lambda^4>0.041$ and $1.01\lambda^5<0.039$.

Every cyclically reduced mixed word, after cycling, is a product of blocks $f^i h^j$ with $i,j\ne0$. Each block maps $A\cup B$ inside the interior of $A$ for $i>0$ or of $B$ for $i<0$. In particular the product maps one of these two closed intervals strictly inside itself. It has a fixed point in the interior, and its inverse maps the complementary closed arc into its own interior, giving a second fixed point. The product is nonidentity by strict inclusion, hence hyperbolic. Pure nonzero powers of either generator are hyperbolic directly. This also proves freeness. Theorem 1 now gives equality $m_{H_n}(n)=n-1$. $\square$

The groups depend on $n$. They are free and have nontrivial finite quotients. They also miss the open real elliptic locus. They do not answer the Springer question. The sharpness statement concerns only Theorem 1 without extra assumptions.

### A fixed subgroup eventually gains one more unit

**Theorem 1b.** If a fixed $H$ has no nonidentity unipotent, then $m_H(n)\ge n$ for all sufficiently large positive integers $n$. The starting point may depend on $H$. Thus the boundary examples above cannot all occur inside one group without unipotents.

**Proof.** Enlarge $H$ by $-I$ if needed, as justified in Theorem 3. Put $L=n-1$ and consider all nonscalar matrices of height at most $L$. After changing signs we may assume $b\ge0$. We use the ordinary slope $r=y/x$. The lower triangular elements all commute since their commutators are lower unipotents. If there is a nonscalar one, its eigenvalues are distinct, so all such matrices fix the same finite slope $s$ in addition to infinity.

We first prove that for some constant $0<\eta\le1/2$ depending only on $H$, every matrix with $b=1$ and $d=L$ satisfies $D^2\ge\eta n$ for large $n$. Indeed $D^2=aL-c>0$ forces $a\ge0$. For $a\ge2$ we have $D^2\ge L$. For each $a\in\{0,1\}$ two candidates $f,f'$ with that $a$, even at different values of $n$, have lower triangular quotient $f'f^{-1}$ with first row $(D/D',0)$. If the stabilizer of infinity is scalar there is at most one such matrix for each $a$. Otherwise, as in Theorem 3, $(d-s)/D^2$ is a constant depending on $a$ for all these candidates. A zero constant fixes $d=s$ and a negative one bounds $d$ above. A positive constant gives the claimed lower bound for large $n$. By applying this argument to $-f^{-1}$ we obtain the same estimate for $b=1,\ a=-L$, in which case $d\le0$.

Fix $\epsilon=\eta/4$ and $R=3+3/\eta$. We show that for all sufficiently large $n$ every block $W_n(k)f$ maps

$$
I_n=[L-\epsilon,n+R]
$$

strictly inside itself. In the following formulas $k$ is any nonzero integer. On an intermediate slope $u$ the last action is

$$
W_n(k)(u)=n+\frac{1}{k+1/(u-n)}.
$$

For $u=\infty$ use $n+1/k$. Two elementary bounds suffice. When $u\le L-\eta/3$, the output lies in $[n-1,n+1+3/\eta]$. When $|u-n|$ tends to infinity uniformly, the output lies in $[n-1-\epsilon/2,n+1+\epsilon/2]$ for large $n$.

* If $b=0$, then $f(r)=s+\mu(r-s)$ with $\mu=d/a\ne1$. This is a positive rational square since $ad=D^2$. Write $\mu=p^2/q^2$ in lowest terms with $p,q>0$. We have $q^2\le |a|\le L$, so $|\mu-1|\ge1/q\ge1/\sqrt L$. Consequently $|f(r)-n|\ge |r-s|/\sqrt L-|r-n|$ tends to infinity uniformly on $I_n$.
* For $b>0$ away from its pole,
  $f(r)=d/b-D^2/(b(a+br))$. Unless $b=1$ and $a=-L$, the denominator is positive throughout $I_n$. If also $(b,d)\ne(1,L)$, then $d/b\le L-1$ and the first bound applies. For $(b,d)=(1,L)$ we have $a+r\le3n$ for large $n$, so $f(r)\le L-\eta/3$ by the estimate on $D^2$.
* Finally take $b=1,\ a=-L$. For $r>L$ the image is below $d\le0$. For $r=L$ it is infinity. For $r<L$ it is $d+D^2/(L-r)\ge-L+\eta n/\epsilon\ge3n$. All three cases give outputs in the interior.

A nonempty product of these blocks cannot fix both endpoints of $I_n$. This excludes (1) at height $n-1$ and proves the theorem. $\square$

### One fixed group attains height $n$ infinitely often

Let

$$
T=\operatorname{diag}(1/5,5),\qquad
B=\begin{pmatrix}1&1\\5&6\end{pmatrix},\qquad J=\langle T,B\rangle.
$$

This group is free of rank two and purely hyperbolic away from the identity. In the slope coordinate $r=y/x$ its generators act by $r\mapsto25r$ and $r\mapsto6-1/(1+r)$. The second maps the complement of $[-2,-1/2]$ inside $(3,9)$ and its inverse maps the complement of $[3,9]$ inside $(-2,-1/2)$. Every nonzero power of the first moves the union of the two closed intervals off itself. The same strict-interval proof as for $H_n$ applies.

For $j\ge1$ put $D=5^j$, $n=6D^2$ and

$$
f=T^jB=\frac1D\begin{pmatrix}1&1\\5D^2&6D^2\end{pmatrix}.
$$

Then $M(f)=M(f^{-1})=n$. Write $W=W_n(1)$ and $P=W^6 f$. In the shifted basis

$$
V(-n)PV(n)=\begin{pmatrix}1/D&1/D\\-D&0\end{pmatrix},
\qquad
V(-n)P^2V(n)=\begin{pmatrix}-1+D^{-2}&D^{-2}\\-1&-1\end{pmatrix}.
$$

For any determinant-one $X$, the trace of $U(1)XU(1)X^{-1}$ is $2-X_{21}^2$. Thus $WP^2WP^{-2}$ has trace one and sixth power $I$. Expand and cycle the last $W^{-6}$ to the front to get

$$
\left(W f W^6 f W f^{-1} W^{-6} f^{-1}\right)^6=I.
$$

This proves $m_J(6\cdot25^j)\le6\cdot25^j$ for every $j\ge1$. Equality holds for all sufficiently large $j$ by Theorem 1b. In particular no improvement from $n-1$ to $n$ in the infinitely-many-slopes test is possible for general fixed groups. As in the preceding examples, $J$ has finite quotients and misses all real elliptics.

## 2. Relations of polynomial height from a fixed finite set

**Theorem 2.** Assume real density. There is a single finitely generated $F\le H$ such that $m_F(n)<\infty$ for every integer $n$. This uses [Wang, Theorem 1.2](https://hexagonmath.org/2612.02352v1), whose arithmeticity statement was [replayed in Lean](https://github.com/ytfv/Actoddorder-leinster/actions/runs/52698324153).

**Proof.** By real density take $e,h\in H$ with $0<\operatorname{tr}e<1$ and $\operatorname{tr}h>2$. The rational nonintegral trace excludes finite order for $e$. Hence its powers are dense in a conjugate of $\mathrm{SO}(2)$. The subgroup $F=\langle e,h\rangle$ is real dense. Indeed its closure contains this circle and its conjugate by $h$. In a basis making the first circle standard, the singular value decomposition reduces the second to conjugation by $\operatorname{diag}(s,s^{-1})$ with $s>1$. The two tangent matrices span the off-diagonal subspace and their bracket gives the diagonal direction.

At a prime $p$ dividing the denominator of $\operatorname{tr}e$, the traces of $e^j$ are unbounded by the trace recurrence. For each integer $n$ the real-dense group $L_n=\langle F,W_n(1)\rangle$ has a nontrivial unipotent and is unbounded at $p$. Wang's theorem gives a rational conjugate of a congruence subgroup with $p$ inverted. It follows that for some positive integer $q$ the matrices $W_n(q/p^j)$ belong to $L_n$ for every $j\ge0$. Indeed write $W_n(x)=I+xZ$ and clear the denominators of the rational conjugate of $Z$ in $q$, including a multiple of the level.

Pass to projective images. The centralizer of $\overline W_n(1)$ in $\overline L_n$ thus contains more than its infinite cyclic group. In $\overline F*\mathbb Z$ the centralizer of the generator of the second factor is precisely that factor by reduced normal form. Consequently the natural surjection onto $\overline L_n$ has nontrivial kernel. Each factor injects. A cyclically reduced nontrivial kernel word alternates between the factors, so after cycling and lifting it gives (1) up to sign. Repeat the word twice if the sign is negative. $\square$

There is a stronger generation statement under density also at every finite prime. Start with this $F$ and apply [strong approximation, Theorem 3.1 in Rapinchuk's survey](https://arxiv.org/pdf/1207.4425) to its Zariski-dense inclusion. Outside a finite set $T_0$ containing the denominators, the closure in $\prod_{p\notin T_0}\mathrm{SL}_2(\mathbb Z_p)$ is the whole product. For each $p\in T_0$ adjoin to $F$ an element of $H$ with $p$-adically nonintegral trace by local density. Write $F'$ for the resulting group and $T$ for the union of $T_0$ with the prime divisors of the new denominators.

For a new prime of $T\setminus T_0$, the old group is already dense in $\mathrm{SL}_2(\mathbb Z_p)$. A matrix outside this compact subgroup together with it generates an unbounded group by the Cartan decomposition. Hence $\langle F',W_n(1)\rangle$ is unbounded precisely at $T$ for every integer $n$. Wang gives a congruence subgroup after rational conjugation. Clearing denominators of the conjugation in both directions shows the group contains a principal congruence subgroup of $\Gamma_T=\mathrm{SL}_2(\mathbb Z[1/p:p\in T])$. It lies in $\Gamma_T$ and $F'$ surjects onto each of its congruence quotients by projection of the old closure. Therefore

$$
\langle F',W_n(1)\rangle=\Gamma_T\qquad\text{for every }n\in\mathbb Z.
$$

### A quantitative version with only one pair of matrices from the subgroup

**Theorem 2a.** For the same $F=\langle e,h\rangle$ there is a constant $C_F$ such that

$$
m_H(n)\le m_F(n)\le C_F(1+|n|)^{C_F}
$$

for every integer $n$. More precisely, a relation can be chosen with the $f_i$ alternating between $f$ and $f^{-1}$ where $f$ is a conjugate of the fixed $e$, of word length $O_F(\log(2+|n|))$ in $e,h$. No bound on the total number of blocks is asserted.

**Proof.** For each real unit vector $x$ there is a real determinant-one matrix sending $x$ to a vector of norm less than $1/2$. Use an orthonormal basis with first vector $x$ and a diagonal matrix with entries $1/3$ and $3$. By real density, some element of $F$ has the same strict inequality, which persists on a neighborhood of $x$. Compactness gives a finite set $\mathcal A\subset F$ such that for every real vector $v\ne0$ some $a\in\mathcal A$ satisfies $\|av\|<\|v\|/2$.

Choose $\epsilon>0$ with $\|e\|_{\rm op}\epsilon^2<1$. Starting at $v=(1,n)^{\mathsf T}$, successive contractions give a product $P$ of $O_F(\log(2+|n|))$ members of $\mathcal A$ such that $0<\|Pv\|\le\epsilon$. Set $f=P^{-1}eP$. Its height has the asserted polynomial bound since $M(XY)\le 2M(X)M(Y)$ by clearing denominators, and $M(X^{-1})=M(X)$. Moreover

$$
0<|\gamma|:=|\det(v,fv)|=|\det(Pv,ePv)|
\le\|e\|_{\rm op}\epsilon^2<1.
$$

The strict lower bound holds because $e$ is elliptic with no invariant real line.

Write $W=W_n(1)$. The shear $W$ acts by $z\mapsto z+\det(v,z)v$, and $fWf^{-1}$ is the corresponding shear along $fv$. In the rational determinant-one basis $(v,fv/\gamma)$, where $\gamma=\det(v,fv)$, these two matrices become $U(1)$ and $V(-\gamma^2)$ respectively. Their product has rational trace $2-\gamma^2$ strictly between one and two. Thus the product generates a dense subgroup of a compact circle in the real group. The shear does not normalize the circle, so the two generators are real dense by the argument of Theorem 2. They are unbounded at a prime dividing the denominator of that trace.

Wang's theorem and the centralizer argument of Theorem 2 now rule out the free product of the two cyclic groups, also projectively. A nontrivial cyclically reduced relation, squared if necessary for the sign, expands to a product of factors $W^{k_i} f W^{l_i} f^{-1}$ with nonzero integer exponents. This gives precisely (1) with the indicated $f$ and $f^{-1}$. $\square$

The contraction proof alone cannot put this particular pair in the range of Theorem 1. For example, if $M(f)\le n-2$ and $b\ne0$, then $|a+nb|,|d-nb|\ge2$ and the two expressions have opposite signs. More precisely,

$$
|\det(v,fv)|=\frac{|a+nb|\,|d-nb|+D^2}{|b|D}
\ge \frac{2\sqrt{|a+nb|\,|d-nb|}}{|b|}\ge4.
$$

Here each absolute value is at least $n|b|-(n-2)\ge2|b|$. For $b=0$ and $a\ne d$ the estimate of Theorem 1 gives the same lower bound. The fixed elliptic $e$ cannot have a lower triangular conjugate over the reals. Thus improving the polynomial upper bound all the way to the threshold requires changing the choice of matrices.

In fact there is a **quadratic lower bound for the elliptic construction**, even in the full group. Fix $|\operatorname{tr}f|<2$ and put $\kappa=1-(\operatorname{tr}f)^2/4>0$. Choose the sign of $Q_f(z)=\pm\det(z,fz)$ to make it positive definite. Its symmetric matrix has determinant $\kappa$ by direct expansion. In the basis $v=(1,n)^{\mathsf T},e_2=(0,1)^{\mathsf T}$ with determinant one this gives

$$
Q_f(v)Q_f(e_2)\ge\kappa.
$$

Whenever $|\det(v,fv)|<1$ we have $Q_f(e_2)>\kappa$. The norm $\sqrt{Q_f}$ and $e_1=v-ne_2$ give, for $|n|\sqrt\kappa\ge1$,

$$
M(f)\ \ge\ |c|=D Q_f(e_1)\ \ge\ D(|n|\sqrt\kappa-1)^2.
$$

For $e$ as in Theorem 2, $\kappa>3/4$. This obstruction applies to every conjugate used in Theorem 2a. It does not give a lower bound on $m_F(n)$ itself, since (1) permits many other matrices.

Moreover, for fixed trace and constant $K$, all such matrices of height at most $Kn^2$ for large $|n|$ satisfy $V(-n)fV(n)\in\mathcal B$ for a **finite** set $\mathcal B$ independent of $n$. Indeed $D$ is bounded by the last display and $Q_f(e_2)^{1/2}\le (Q_f(e_1)^{1/2}+Q_f(v)^{1/2})/|n|$ is bounded as well. In the shifted matrix both off-diagonal entries are thus bounded. The trace and determinant then bound the diagonal entries, and the integral change of basis preserves the denominator bound.

### A dichotomy in word length

Let $F$ be **any** finitely generated real-dense subgroup of $\mathrm{SL}_2(\mathbb Q)$, with any fixed finite symmetric generating set $\mathcal S$. For (1) in $F$, minimize $\max_i |f_i|_{\mathcal S}$ and call this minimum $\ell_F(n)$. This measures only the longest intervening word in $F$, ignoring the number of blocks and the powers of the external shear. Then precisely one of the following holds.

1. $F$ contains a nonidentity unipotent and $\sup_{n\in\mathbb Z}\ell_F(n)<\infty$.
2. $F$ contains no such element and $\ell_F(n)\asymp_{\mathcal S}\log n$ as $n\to+\infty$.

For the upper bound in both cases use Theorem 2a with a real-dense two-generator subgroup of $F$. In the second case put $K=\max_{s\in\mathcal S}M(s)$. Every word of length at most $l$ has height at most $(2K)^l$, so Theorem 1b gives $\ell_F(n)\ge\log n/\log(2K)$ eventually.

For the first case take $p$ dividing the denominator of an elliptic trace in $(0,1)$ in $F$. Wang's theorem applied directly to $F$ supplies $V(q/p^j)\in F$ for a fixed positive integer $q$ and every $j\ge0$, by the same clearing of the level as in Theorem 2. Fix $x=q/p^j\in(0,1)$. The two matrices $U(1),V(-x)$ have product of trace $2-x\in(1,2)$. The proof of Theorem 2a gives a nonempty alternating relation between their nonzero integer powers. Conjugation by $V(n)$ leaves the lower shear unchanged, so the very same finite list of lower shears works in (1) for all $n$.

Thus in the Springer setting it would suffice to prove

$$
\liminf_{n\to+\infty}\frac{\ell_F(n)}{\log n}=0
$$

for a single finitely generated real-dense $F\le H$. Conversely, if $H$ has a nonidentity unipotent, adjoining it to a real-dense two-generator subgroup inside $H$ supplies such an $F$. The finite alphabet must remain fixed as $n$ varies.

## 3. Counting relations close to the threshold

**Theorem 3.** Suppose $H$ contains no nonidentity element of trace two. For $N$ sufficiently large and $0\le B\le N/4$, set

$$
E_H(N,B)=\{n\in[N,2N]\cap\mathbb Z:m_H(n)\le n+B\}.
$$

Then

$$
\#E_H(N,B)\ll_H (B+1)\sqrt N.
$$

If the stabilizer of the line $\mathbb Q(0,1)$ in $H$ is scalar, the bound improves to $O(B+1)$. If all denominators in $H$ are supported on a fixed finite set $T$, another bound for $N$ sufficiently large in terms of $H$ is $O_T((B+1)(1+\log N)^{\max(0,|T|-1)})$.

**Proof.** We may enlarge $H$ to $\{\pm I\}H$. This preserves the absence of nonidentity trace-two elements, since the square of a nonidentity unipotent in characteristic zero is again nonidentity and unipotent.

For each $n$ counted, some factor $f$ in (1) satisfies, with $t=d-a-nb$,

$$
|c+nt|<8(D+|a+nb|+|d-nb|).
\tag{3}
$$

To see this, if the reverse weak inequality holds for all factors, then each shifted matrix $g$ satisfies $|C|\ge8(1+|A|+|E|)$. For $|y|\le2|x|$, write $(u,v)=g(x,y)$. Then $|v|\ge8|x|$ and $Cu=Av-y$ gives $2|u|\le|v|$. Hence $|u+kv|\ge|v|/2\ge4|x|$ for $|k|\ge1$. The cone is preserved and the absolute first coordinate grows starting at $(1,0)$, contradicting (1).

Here $M\le n+B\le5n/4$. Applying the triangle inequality in (3) gives

$$
|t|\le50+16|b|,\qquad n|b|\le 2(n+B)+|t|.
$$

Therefore $|b|\le2$ and $|t|\le82$ for large $N$. If $b=0$, then $t\ne0$ and $4D+1\le t^2\le2500$ as in Theorem 1. So $|t|\ge3$, $D,|a|,|d|$ are bounded, and $|c+nt|\ge3n-M$, contradicting (3).

Change sign to make $b>0$ and put $x=d-a=bn+t$. We have

$$
(a+d)^2=x^2+4D^2+4bc\ge x^2-16n\ge(x-20)^2
$$

for large $N$, since $x\ge n-82$. Thus $M\ge (|a+d|+x)/2\ge bn-92$, forcing $b=1$. Replacing $f$ by $-f^{-1}$ if necessary preserves $t,b,c,D,M$ and arranges $a+d\ge0$. Consequently

$$
-10\le a\le B+82,\qquad d=n+a+t,\qquad
n-92\le d\le n+B,\qquad D^2=ad-c\ll N(1+|a|).
\tag{4}
$$

There are $O(B+1)$ choices of $a$ and at most $165$ of $t$. For each fixed $a$ and $D$, there is at most one such matrix, since two matrices with identical first row have a lower unipotent quotient. This already proves the finite-prime bound by counting the possible exponents in $D\le 3N$.

For a fixed $a$ let $f,f'$ be any two candidates. The matrix $f'f^{-1}$ is lower triangular with first row $(D/D',0)$. This proves the scalar-stabilizer case immediately. In the remaining case all lower triangular elements commute, since their commutators are lower unipotent. One nonscalar lower triangular element has two distinct rational eigenvalues. Its other eigenline has the form $\mathbb Q(1,s)$ for a single rational $s$ depending only on the group. Every lower triangular element preserves both eigenlines. Thus

$$
V(-s) f'f^{-1}V(s)=\operatorname{diag}(D/D',D'/D),
\qquad
\frac{d-s}{D^2}=\frac{d'-s}{D'^2}=\lambda_a.
$$

The second identity follows by comparing the bottom right entries of $V(-s)f'$ and $\operatorname{diag}(D/D',D'/D)V(-s)f$. Write $s=u/v$, $v>0$, and $v\lambda_a=R/Q$ in lowest terms with $Q>0$. This rational is nonzero for $N$ sufficiently large by (4), and $Q\mid D^2$. When $|a|\ge8$, (4) gives $D^2=ad-c\gg N|a|$ and hence $|v\lambda_a|\ll_H1/|a|$. Since $|R|\ge1$, this yields $Q\gg_H1+|a|$, valid also for bounded $a$ by adjusting the constant.

Every such $D$ is a multiple of $\prod_{p^e\parallel Q}p^{\lceil e/2\rceil}\ge\sqrt Q$. Together with (4) this leaves $O_H(\sqrt N)$ choices of $D$ per $a$. Each choice fixes $d$ and then $n=d-a-t$ for each allowed $t$. This proves the general bound.

For the sharper finite-prime estimate assume $T$ is nonempty and use the same common $s$ and $\lambda_a$ in the nonscalar case. For each fixed $a$, all $D^2$ lie in $[N/(2\lambda_a),3N/\lambda_a]$ when $N$ is sufficiently large, since $D^2=(d-s)/\lambda_a$ and $N/2\le d-s\le 3N$ by (4). In particular $\lambda_a>0$ if the class occurs. Fix all but one of the prime exponents in $D\le3N$. There are only $O(1)$ possibilities for the final exponent because the upper and lower bounds on $D$ have ratio $\sqrt 6$. This saves one logarithm. If $T$ is empty there is only $D=1$. $\square$

In particular a fixed group without nonidentity unipotents has $m_H(n)>n+o(\sqrt n)$ on a set of natural density one, in the sense that for every prescribed nonnegative $b(n)=o(\sqrt n)$ the exceptions $m_H(n)\le n+b(n)$ have density zero. Apply the theorem with the maximum of $b(n)$ in each dyadic interval and sum. For a finitely generated $H$, use its finite denominator support $T$ to allow any $b(n)=o(n/(1+\log n)^{\max(0,|T|-1)})$.

In particular when only one prime occurs, there are $O(1)$ exceptions per dyadic interval at height $n$, or $O_H(1+\log X)$ in $[1,X]$. The fixed group $J$ of Section 1 with prime $5$ attains order $\log X$ in this cumulative count.

## 4. What remains in the Springer case

Under the three hypotheses in the subgroup question, Wang's theorem and unboundedness at every prime imply that one nonidentity unipotent gives $H=\mathrm{SL}_2(\mathbb Q)$. In the latter case $m_H(n)=1$ for all $n$, by taking six copies of $k=1,\ f=V(-1)$ since $U(1)V(-1)$ has order six. Hence each of the following would suffice.

* Prove $m_H(n)\le n-2$ for one integer $n\ge100000$.
* Prove $m_H(n)\le n-1$ for infinitely many positive integers $n$.
* Prove $\#E_H(N,0)/\sqrt N$ is unbounded.
* For one fixed finitely generated $F\le H$ with finite denominator support $T$, prove $\#E_F(N,0)/(1+\log N)^{\max(0,|T|-1)}$ is unbounded.

Theorem 2a gives a polynomial upper bound for $m_F(n)$ simultaneously for every $n$ for a suitable $F$. The missing implication is a sufficiently small height estimate or some other argument extracting an element of $H$ itself. In particular the arithmeticity of the enlarged groups alone does not establish any of these conditions.

## 5. Scope of the Lean statements

[ShortAlternation.lean](../Springer/ShortAlternation.lean) formalizes the relation test of Theorem 1 as `Springer.Alternation.of_interval_relation`, with factors in the conjugated basis. Its assumption `Short (32*((n:ℚ)-2)) f` bounds the common positive denominator and all cleared entries by $n-2$, since `Short` includes a factor of 32. Allowing any such common denominator is equivalent to using the least one. `HasUnipotent H` literally asks for a matrix of $H$ different from the identity whose trace equals two. The file also gives the cone estimate used in Theorem 3 and two weaker height tests. The sharpness examples, Theorem 1b and the existence and counting results of Sections 2 and 3 are mathematical arguments outside this Lean file.

For the earlier passage from the original group to a rational image see the [rational descent proof](springer-1979-rational-form.md).
