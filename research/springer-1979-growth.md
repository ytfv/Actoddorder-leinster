# A growth obstruction for Springer's question

**Research argument for Kourovka 19.79, 29 December 2026.** This is a partial result. Part I is an independent estimate. Part II uses specific counting results from [Wang, *Arithmeticity of rational two-parabolic groups*, v1](https://hexagonmath.org/pdf/2612.02352v1), denoted by [W]. The extension to the present hypotheses is an argument here and still needs independent review. The linked paper's Lean project does not check that extension.

Let $S=\mathrm{SL}_2(\mathbb Q)$, $\Lambda_0=\mathrm{SL}_2(\mathbb Z)$, $\|x\|=\max_{ij}|x_{ij}|$ and $D(x)$ be the least positive denominator of the entries. For $H\le S$ put
$$
\Gamma=H\cap\Lambda_0,\qquad
\alpha=\limsup_{R\to\infty}
  \frac{\log\#\{h\in\Gamma:\|h\|\le R\}}{\log R}.
$$

**Claim using [W].** Suppose $H$ is dense in $\mathrm{SL}_2(\mathbb R)$ and in every $\mathrm{SL}_2(\mathbb Q_p)$. If $\alpha>1$ then $H$ contains a nonidentity unipotent. By [W, Theorem 1.2] it then equals $S$, since the set of unbounded primes is all primes. Thus the [rational image reduction](springer-1979-quotient.md) leaves the range $\alpha\le1$, including finite $\Gamma$. The exponent in this statement uses matrix height. In the usual hyperbolic distance convention the threshold is $1/2$.

## I. An upper bound from the absence of a unipotent

Fix a prime $p$ and put
$$
L=\mathrm{SL}_2(\mathbb R)\times\mathrm{SL}_2(\mathbb Q_p),
\qquad \Lambda=\mathrm{SL}_2(\mathbb Z[1/p]).
$$
For any subgroup $\Delta\le\Lambda$ with no nonidentity unipotent, there are positive constants $C,c$ depending only on $p$ such that for integers $r,n\ge1$,
$$
\#\{x\in\Delta: 2^r\le\|x\|<2^{r+1},\ D(x)=p^n\}
\ \le C r n\,2^{2r} p^{2n}\exp(-c\min(r,n)^{1/3}).
\tag{1}
$$

### 1. Compressing powers on a coset space

On $\Delta\backslash\Lambda$ every orbit of $u=U(1)$ is free as a $\mathbb Z$-orbit. A period $k\ne0$ would put a conjugate of $U(k)$ in $\Delta$. For $d=\operatorname{diag}(p,1/p)$ and $q=p^2$, one has $du=u^q d$. Hence every $u^i$ for $0\le i<q^m$ has word length at most $m(q+2)$ in $u,d$ and their inverses. Use $u^{qk+j}=du^kd^{-1}u^j$ for $0\le j<q$.

If $b\ge0$ on this coset space, $\|b\|_1\le M$ and $\|R_s b-b\|_2\le\varepsilon$ for $s=u,d$ (right translations), then
$$
\|b\|_2^2 \le M^2/q^m + m^2(q+2)^2\varepsilon^2.
\tag{2}
$$
Indeed $\sum_{i<q^m}\langle b,R_{u^i}b\rangle\le M^2$ by freeness and nonnegativity. Each inner product differs from $\|b\|_2^2$ by half the squared displacement. The triangle inequality and the word bound give (2).

### 2. Passing from the continuous quotient to the cosets

Use compatible Haar and quotient measures throughout. On $Y=\Delta\backslash L$ write $R_g f(y)=f(yg)$. In each factor take the symmetric probability $\mu_v$ that is half an atom at the identity and half normalized Haar on the ball of displacement at most two about the basepoint. Use the hyperbolic plane and the $(p+1)$-regular Bruhat–Tits tree with base vertex $[\mathbb Z_p^2]$, respectively. Put $T_v=R_{\mu_v}$, $T=T_\infty T_p$ and
$$
E(f)=\langle(I-T)f,f\rangle .
$$
These are commuting positive self-adjoint contractions, so $I-T$ dominates $I-T_v$. For any compact $C_0\subset L$,
$$
\sup_{g\in C_0}\|R_gf-f\|_2^2 \ll_{C_0} E(f).
\tag{3}
$$
In each factor, integration of squared displacements against $\mu_v$ gives twice the factor energy. For $g$ near the identity average the triangle inequality for $g=(gx)x^{-1}$ over a fixed small neighborhood on which both $x,gx$ are in the ball. For the finite factor this also works throughout the compact vertex stabilizer. Each element of displacement two belongs to one compact double coset of positive Haar mass. The same averaging on the right by the stabilizer gives (3) there as well. Products of bounded length cover compact sets, by connectedness at infinity and the tree Cartan decomposition at $p$.

The diagonal $\Lambda$ is a lattice. Its projection is dense at $p$ by elementary generation and density of $\mathbb Z[1/p]$ in $\mathbb Q_p$, and the inverse image of $K_p=\mathrm{SL}_2(\mathbb Z_p)$ is $\Lambda_0$. Thus a measurable fundamental domain is a real modular fundamental domain times $K_p$, up to null sets. The action on the base $Z=\Lambda\backslash L$ has a spectral gap off the constants. In fact almost invariant unit vectors orthogonal to constants could first be averaged over $K_p$ with $o(1)$ norm error. The resulting space is $L^2(\Lambda_0\backslash\mathrm{SL}_2(\mathbb R))$, where this contradicts [Bekka–Cornulier, Theorem 1](https://arxiv.org/abs/0903.4367).

Choose a relatively compact open neighborhood $B$ of the identity with $BB^{-1}\cap\Lambda=\{1\}$. For $f\ge0$ in $L^1\cap L^2(Y)$ put
$$
F(\Lambda x)=\left(\sum_{\Delta\lambda\in\Delta\backslash\Lambda}
 |f(\Delta\lambda x)|^2\right)^{1/2},
\qquad
b(\Delta\lambda)=|B|^{-1}\int_B f(\Delta\lambda x)\,dx.
$$
Then $\|F\|_2=\|f\|_2$ and $\|R_g F-F\|_2\le\|R_g f-f\|_2$ by the reverse triangle inequality. The base spectral gap and (3) bound the squared distance of $F$ from its constant projection by $O(E(f))$. Hence
$$
\int_B F(\Lambda x)^2\,dx\ge c_0\|f\|_2^2-O(E(f))
$$
for some $c_0>0$. Here the constant projection has squared norm $\|f\|_2^2-O(E(f))$, and $B$ projects injectively onto a fixed positive measure subset of the base.

Also $\|b\|_1\le |B|^{-1}\|f\|_1$. The sum of the variances over the sets $\Delta\lambda B$ is $O(E(f))$. To see this, integrate squared differences between $f(\Delta\lambda x)$ and $f(\Delta\lambda y)$ for $x,y\in B$, change variables to $g=x^{-1}y$, and use disjointness of the sets and (3) on $\overline{B^{-1}B}$. Subtracting these variances gives $\|b\|_2^2\gg\|f\|_2^2-O(E(f))$. For fixed $s=u,d$ compare $f(\Delta\lambda x)$ and $f(\Delta\lambda s y)$ instead. The same integral with $g=x^{-1}s y$ and Jensen's inequality gives $\|R_s b-b\|_2^2\ll E(f)$. From (2) we obtain
$$
\|f\|_2^2\le C_1(q^{-m}\|f\|_1^2 + m^2 E(f))\qquad(m\ge1).
\tag{4}
$$

### 3. Decay and counting

Let $\phi$ be the indicator of the image of $B$ in $Y$ and $a_j=\|T^j\phi\|_2^2$. The $L^1$ norm is constant and $a_j-a_{j+1}\ge E(T^j\phi)$ by $0\le T\le I$. Iterate (4) with a fixed $m$ and $C_1\ge1$ to get
$$
a_j\le a_0\exp(-j/(C_1m^2))+C_1 q^{-m}\|\phi\|_1^2.
$$
Taking $m=\lceil j^{1/3}\rceil$ gives $a_j\ll\exp(-c j^{1/3})$. Joint functional calculus then gives
$$
\langle T_\infty^i T_p^k\phi,\phi\rangle
\ll \exp(-c\min(i,k)^{1/3})
\tag{5}
$$
by bounding the operator by $T^{2\lfloor\min(i,k)/2\rfloor}$.

We detail how to recover shell counts from (5). At either place the walk started at the basepoint has a first passage to radius at least $t$ in $[t/2,C_2 t]$ steps with probability bounded below for all sufficiently large $t$. At $p$ take $t$ even. Nonzero moves have length two and, away from the root, the probabilities of increasing and decreasing radius are $p/(p+1)$ and $1/(p(p+1))$ respectively. At infinity use the function $\log\cosh r$ of the radius. Conditionally on a nonzero step length $s$, the increment has mean
$$
\frac1{2\pi}\int_0^{2\pi}\log(\cosh s+\tanh r\,\sinh s\cos\theta)\,d\theta .
$$
Pair opposite angles to bound this below by the integral with $\tanh r$ replaced by one. The paired product is $1+\sinh^2 s\sin^2\theta$, giving a strictly positive average. Integrating over step lengths gives uniform positive drift. In both cases, stop at the minimum of the first passage time and a deterministic cutoff. Expected drift times the expected stopped time is at most $t+2$, by bounded overshoot. Markov's inequality gives the assertion.

Consequently on the tree $\sum_{t/2\le k\le C_2t}\mu_p^{*k}$ dominates a constant times $p^{-t}$ times Haar on the sphere of radius $t$, by radial symmetry and its volume $(p+1)p^{t-1}$ with $|K_p|=1$. At infinity the analogous sum has mass bounded below on $[t,t+2]$. On that annulus it is bi-invariant under the real maximal compact group. After a bounded number of extra steps it dominates $c_1 e^{-t}$ times Haar on any prescribed fixed-width annulus $[t-C_3,t+C_3]$. Indeed a fixed convolution power of the step measure has density bounded below on the compact ball of radius $C_3+5$, by covering it with products of open balls. From each sphere of radius in $[t,t+2]$, a fraction $\gg e^{-t}$ of angular directions is within distance $C_3+5$ of any specified point of the target annulus. This follows by taking angular difference at most $e^{-t}$ and using the hyperbolic cosine law. These extra steps only change the upper time constant.

For $x$ counted by (1) its finite displacement is $2n$, by elementary divisors, and its hyperbolic displacement is $2r\log 2+O(1)$ by the singular value formula. Left and right multiplication by elements of $B^{\pm1}$ changes the latter by a bounded amount. Take $B$ with finite component in $K_p$ so the former is unchanged. Apply the two domination statements with these target radii. In the integral of $\langle R_g\phi,\phi\rangle$ against the product of the two sums of measures, each counted $x$ contributes at least $c_2|B|^2 2^{-2r}p^{-2n}$. Indeed for each $z\in B$ integrate over $g\in z^{-1}x B$, disjoint for different $x\in\Delta$. The upper bound from summing (5) proves (1) for large radii. If either radius is bounded, disjoint small translates of the counted lattice elements and the ambient ball volume bound give (1) after adjusting $C$.

## II. Large integral growth leads to incompatible counts

Here we use [W] by lemma number. In that paper the ambient group for some propositions is a particular two-generator group. We explain the replacements needed in their proofs. Until the final application of Theorem 1.2 we invoke estimates from [W] on arbitrary rational matrices, integral shells, and codes. We include the numerical iteration.

### 4. Minimal real-dense section

Assume $\alpha>1$. For finite sets $E$ of primes write $\Delta_E=H\cap\mathrm{SL}_2(\mathbb Z[1/\ell:\ell\in E])$. Then $\Gamma=\Delta_\varnothing$ is infinite and Zariski dense by commensuration, as in Section 5 of the original reduction. Every $\Delta_E$ is commensurated by $H$. Its real closure is discrete or full. Indeed the Lie algebra of this closure is invariant under the dense real group $H$, by finite-index invariance of the identity component. Choose $E$ minimal with full real closure. This exists because $H$ contains an infinite-order elliptic element. For instance choose trace strictly between zero and one, which excludes all rational traces of finite-order elements. We have $E\ne\varnothing$, and $\Delta_{E\setminus\{\ell\}}$ is real discrete at every $\ell\in E$. In the rest of Part II write $J=\Delta_E$.

By [strong approximation of Matthews, Vaserstein and Weisfeiler, as stated in Rapinchuk's survey](https://arxiv.org/pdf/1207.4425), the closure of $\Gamma$ in the compact product $\prod_\ell\mathrm{SL}_2(\mathbb Z_\ell)$ is open. Here $\Gamma$ is a Zariski-dense integral subgroup of the simply connected absolutely almost simple group $\mathrm{SL}_2$ over $\mathbb Q$. In particular the compact closure contains a noncentral subgroup supported at each individual prime. In the finite-adelic closure of $H$ the intersection with the one-place group is closed and normalized by the dense local projection of $H$. Simplicity modulo the center and perfectness give every one-place group. The finite-adelic closure is therefore full. Intersecting with open sets proves the following two facts.

* $\Gamma$ is dense in the integral compact product.
* For each $\ell\in E$, $\Delta_{\{\ell\}}$ is dense in $\mathrm{SL}_2(\mathbb Q_\ell)$.

Write $B_j=\{h\in\Gamma:2^j\le\|h\|<2^{j+1}\}$, $b_j=|B_j|$, $g_j=2^{-2j}b_j$, and $A(D)=\#\{x\in J:D(x)=D,\ \|x\|\le4\}$. We record the inputs to the growth argument.

* **Bounded multiplicity.** At any $\ell\in E$, a fixed forward vertex $x o_\ell$ of the local tree allows only boundedly many such $x$ of height at most four, independently of $D$. For two choices $x,y$, the quotient $x^{-1}y$ lies in $\Delta_{E\setminus\{\ell\}}$ and has height at most 32. Use real discreteness. The same holds for inverse vertices. Thus $A(D)\ll\ell^{2v_\ell(D)}$ for **every** $\ell\in E$, including when the valuation vanishes.
* **Controlled denominators.** For each $\ell\in E$ pick in $\Delta_{\{\ell\}}$ one representative of each vertex at distance two from the origin. There are finitely many, by local density and openness of vertex stabilizers. To clear the $\ell$-denominator of a matrix, follow the geodesic toward its forward vertex for two edges and multiply on the left by the inverse representative. This subtracts one from $v_\ell(D)$ and leaves the other valuations unchanged. Thus for $D(x)\mid D$ we can write $x=w h$ with $h\in\Gamma$, $\|w\|\le D^{O(1)}$ and at most $D^{O(1)}$ possibilities for $w$ (use primes in fixed order). In particular for $a>\alpha$ and $L\ge1$ we have
  $$
  \#\{x\in J:D(x)\mid D,\ \|x\|\le L\}\ll_a L^a D^{C}
  \tag{6}
  $$
  with a common $C$ for $a\le3$.
* **Many bounded real matrices.** Pick $z\in J$ of trace in $(0,1)$. At some $\ell\in E$ its nonintegral trace makes it hyperbolic on the tree, since the trace denominator is nontrivial. Conjugate by an element of $\Gamma$ so that the two axes have disjoint endpoint sets, possible by Zariski density. Sufficiently large common positive powers of the two elements generate a free semigroup by ping-pong on the tree boundary. They can at the same time have real operator norms at most $2^{1/8}$ because powers of the elliptic element return arbitrarily close to the identity. The $2^{4k}$ words of length $4k$ have height at most $2^{k/2}$. The real partition of [W, Lemma 3.4] puts $\gg 2^{3k}$ words in one cell. Left division by one of them gives distinct elements of height at most four and denominator dividing $F^k$ for one fixed integer $F>1$ supported on $E$. Put $C_k=\sum_{D\mid F^k}A(D)$. Thus $C_k\gg 2^{3k}$.
* **Codes.** For any $\eta>0$ take arbitrarily large $k$ with $k^{-1}\log_2 C_k$ within $\eta$ of the supremum on its tail. Choose $D\mid F^k$ maximizing $A(D)$. There are $k^{O(1)}$ divisors. For large $k$ all primes in $E$ occur in $D$, by bounded multiplicity. Retain a constant fraction with distinct forward and inverse vertices at each prime, by greedy selection, then a constant fraction with common reduction of $Dx$ modulo $\prod_{\ell\in E}\ell$. Each reduction at $\ell$ has rank one. Choose $w\in\Gamma$ so that multiplication of the common rank-one matrix on both sides of $w$ is nonzero modulo every $\ell$. This just requires sending a line to one different from a specified kernel at each prime, possible by compact density. We can choose from a fixed finite set of $w$ for this fixed $E$. Left multiplying the letters by $w$ gives exactly a code in [W, Definition 4.3]. No local cancellation occurs in a two-letter product, and the two vertex injectivities persist. For $N$ letters we have $N\ge2^k$, $D\le2^{Tk}$ and a uniform real height bound $K$, with $T,K$ independent of $\eta$. Moreover, by choosing $k$ large,
  $$
  C_{jk}\le N^j 2^{2\eta jk}\quad(j\ge1).
  \tag{7}
  $$

### 5. The integral exponent is two

Here are details of the growth comparison adapted from [W, Proposition 5.3]. The input $\alpha>1$ replaces the two specific parabolic elements used to start [W, Lemma 5.2]. The integral ball has $O(R^2)$ points by [W, Lemma 12.6]. Suppose $1<\alpha<2$. Use scales $n\to\infty$ with $b_n=2^{\alpha n+o(n)}$. The upper bounds $b_l\le2^{\alpha l+o(n)}$ hold uniformly for $0\le l\le3n$ by the definition of $\alpha$.

Apply [W, Theorem 5.1] to the codes just constructed. We spell out the order of choices in the $o(n)$ notation. Use word-estimate error $\epsilon\downarrow0$, obtaining $B_*=B_*(\epsilon,K,T)$. Take $\eta B_*\le\epsilon$, and then $k$ arbitrarily large with $B_*\log_2(2K)/k\le\epsilon$. Finally take a good shell $n$ arbitrarily large compared with all thresholds for that code and $k/\epsilon$. In (6) use $a=\alpha+\epsilon$ and absorb its fixed constant by increasing $n$. For some $n\le km\le B_*n$, the $P=N^m$ words have heights $2^{o(n)}$, and (7) gives $C_{2mk}\le P^2 2^{o(n)}$. The word estimate bounds the proportion of words $w$ of any length in $[m/2,m]$ with $\|a_1 w a_2\|\le W$ by
$$
\frac{W\,2^{\epsilon n}}{\|a_1\|\|a_2\|}
\qquad(\|a_1\|\|a_2\|\le W2^{6n}).
\tag{8}
$$

Use the $P b_n$ distinct products $X=w h$, $h\in B_n$. The words are recovered from forward vertices as in [W, Lemma 4.4]. Partition by the real cells of [W, Lemma 3.4]. There are at most $2^{2n+o(n)}$ cells. The number of pairs $X,V$ in a common cell is at least $P^2 2^{(2\alpha-2)n-o(n)}$. For fixed $X$ and a fixed initial string of $j\le m/2$ letters, there are at most
$$
N^{m-j}\,b_n\,2^{-2n+O(\epsilon n)+O(1)}
$$
such $V$. Indeed $\|X^{-1}V\|\le4$, and in (8) the two outside matrices are $X^{-1}$ times the prefix and the integral right factor of $V$. Both heights are $2^{n+O(\epsilon n)+O(1)}$, by applying the height bound in both directions. Thus we may discard pairs sharing their first $j$ letters, for $jk=o(n)$ chosen large compared with the error terms. More explicitly, all word heights are at most $2^{\epsilon n}$ and one can take $j=\lceil 40\epsilon n/k\rceil$ for sufficiently small $\epsilon$. Here the two factors $b_n$ cancel in comparing the discarded count to the Cauchy lower bound.

The quotients $V^{-1}X$ have height at most four and denominator dividing $F^{2mk}$. By Cauchy and (7), the number of ordered repetitions $(X,V),(X',V')$ of the same quotient is at least
$$
P^2\,2^{(4\alpha-4)n-o(n)}.
\tag{9}
$$
For each repetition put $z=X'X^{-1}=V'V^{-1}$. By the prefix argument [W, Lemma 4.5], $D(z)\mid D^{2j}$. Put $\|z\|\asymp2^l$ with $0\le l\le 2n+o(n)$. From (6) there are at most $2^{\alpha l+o(n)}$ choices at this level. Write $X'=w'h'$, put $y=h'h^{-1}$, and note $zwy^{-1}=w'$. Thus $\|y\|=2^{l+o(n)}$ and $y\in\Gamma$. For each of at most $2^{\alpha l+o(n)}$ choices of $y$, (8) gives at most $P2^{-2l+o(n)}$ choices for $w$. There are at most $2^{\min(\alpha n,2n-l)+o(n)}$ choices for $h$ by the intersection of the integral shells for $h$ and $yh$ [W, Lemma 3.5]. Once $X$ is known the cell bound with empty prefix counts $V$. Then $z$ determines the primed pair.

The upper bound at level $l$ is therefore
$$
P^2 2^{(\alpha-2)n+(2\alpha-2)l+\min(\alpha n,2n-l)+o(n)}.
$$
The exponent is below that of (9) by at least $\min(2(\alpha-1)^2,2-\alpha)n-o(n)$, as seen at the corner $l=(2-\alpha)n$ and the endpoint $2n$. Summation over $O(n)$ levels contradicts (9). Thus $\alpha=2$. **This comparison has no positive saving at $\alpha=1$.**

### 6. A single denominator prime

The equality $\alpha=2$ yields a lower bound on good shells at all scales. Write $B(t)=\#\{h\in\Gamma:\|h\|<2^{t+1}\}$. There is a constant integer $a_0$ with
$$
b_j B(t)\le 2^{a_0} B(j+t+a_0).
\tag{10}
$$
Indeed choose four elements $W\subset\Gamma$ spanning the real matrix algebra, using Zariski density. For $x\in B_j$ and $\|y\|<2^{t+1}$ in $\Gamma$, choose $w\in W$ with $\|xwy\|\gg\|x\|\|y\|$ by expanding matrix units in this basis. For fixed $z=xwy$ we have $\|x^{-1}z\|\ll\|z\|/2^j$. For two possible first factors $x,x'$ the two-dimensional minor identity [W, (5.4)] gives
$$
\|z\|\|x^{-1}x'\|\le
2\|x\|\|z^{-1}x'\|+\|x^{-1}z\|\|x'\|.
$$
Hence the integral quotient $x^{-1}x'$ has bounded height. Once $x,w,z$ are known, $y$ is fixed. This proves (10). Applying it with an arbitrarily large fixed $j$ with $b_j\ge 2^{(2-\varepsilon)j}$ and iterating shows $B(t)=2^{2t-o(t)}$ as $t\to\infty$ without passing to a subsequence. Subtract the ball at $t=v$ from that at $t=2v$ and take the largest intervening shell. This gives
$$
\forall v\text{ sufficiently large},\quad
\exists r\in[v,2v],\quad g_r\ge 2^{-o(v)}.
\tag{11}
$$

We give the precise denominator comparison. For a finite set $X$ with two labels $\lambda,\nu$, set $E_\lambda=\sum_i|\lambda^{-1}(i)|^2$. Let $P$ count distinct pairs $(\lambda(x),y^{-1}x)$ with $\nu(x)=\nu(y)$. The elementary inequality [W, (13.3)] is
$$
|X|^3\le P E_\lambda |\nu(X)|.
\tag{12}
$$
To check this, write $b(x)$ and $e(x)$ for the sizes of the $\nu$ and $\lambda$ fibers. Each fixed $x$ produces $b(x)$ distinct quotients. Summing the average of $b(x)$ per $\lambda$-fiber gives $\sum_x b(x)/e(x)\le P$. Apply Hölder to $b(x)/e(x),e(x),1/b(x)$.

Let $\mathcal A_D$ be the set counted by $A(D)$ and $X=\mathcal A_D B_r$. Each product has bounded multiplicity since two first factors giving it differ by a bounded integral right multiplier. Use $\lambda(x)=x^{-1}\Lambda_0$ and the forward real cell of [W, Lemma 3.4] for $\nu$. For $2^r\ge D^{30}$ the following estimates hold:
$$
|\nu(X)|\ll 2^{2r},\quad
E_\lambda\ll A(D)^2\,2^{4r}/D^2,\quad
P\ll_E D^2\sum_{d\mid D^2} A(d)/d .
$$
For the middle estimate, fixing the first factor and the inverse vertex tuple imposes at most $D^4$ allowed residue classes modulo $D^2$ on the second factor, by [W, Lemma 13.2]. Each contains $O(2^{2r}/D^6)$ integral matrices by [W, Lemma 12.6]. For the last estimate the quotient has height at most four and denominator $d\mid D^2$. In the local tree the inverse vertex has distance $2v_\ell(D)$ from the origin and from the vertex of the quotient inverse. When these centers are $2v_\ell(d)$ apart, the vertex lies at distance $2v_\ell(D)-v_\ell(d)$ from their midpoint. Multiplication over the fixed primes gives $O_E(D^2/d)$ possibilities. These counts use only membership in a group and height bounds. Applying (12) proves
$$
A(D)g_r^3\ll_E\sum_{d\mid D^2} A(d)/d.
\tag{13}
$$

Let $\beta=\limsup_{D\to\infty}\log(1+A(D))/\log D$. The bounded real words in Section 4 give $\beta>0$. The single-prime multiplicity estimates give $\beta\le 2/|E|$ by taking their geometric mean. In (13) choose $r$ by (11) at $v=\lceil30\log_2 D\rceil$. Since the divisor count is $(\log D)^{O_E(1)}$ for the denominators in use, taking upper exponents gives $\beta\le 2\max(\beta-1,0)$. Thus $\beta=2$ and $E=\{p\}$.

### 7. Simultaneous high densities

Put $f_j=A(p^j)/p^{2j}$ and $M_z(a)=\sum_{0\le i\le a}2^i z_i$ for either bounded sequence $z=f,g$. The estimates of [W, Section 15] give, with fixed $K$ large enough,
$$
\begin{aligned}
2^{2n}g_r^3 f_n^2 &\ll (f_n+2^{-\lfloor r/100\rfloor}) M_f(2n+K)
  &&(n,r\ge K),\\
2^{2n}f_r^3 g_n^2 &\ll g_n M_g(2n+K)
  &&(n\ge K,\ r\ge Kn).
\end{aligned}
\tag{14}
$$
For clarity the transfer of the proof to $J$ is as follows.

* For $\mathcal A_{p^n} B_r$ keep the labels of (13). Replace the congruence count by [W, Proposition 14.1], applicable to **any** inverse-closed subset $B_r$ of the integral shell. Indeed the function on the sphere counting inverse vertices of $\mathcal A_{p^n}$ has sum $A(p^n)$ and bounded supremum by Section 4. The level is $p^{2n}$. Lift the function to the finite group by the transitive orbit map, whose fibers all have the same cardinality. Exactly as in [W, (15.5)–(15.6)], this gives
  $E_\lambda\ll p^{2n}2^{4r} f_n(f_n+2^{-\lfloor r/100\rfloor})$.
  The quotient count is $\ll p^{4n}2^{-2n} M_f(2n)$ since $p^{j-2n}\le2^{j-2n}$ for $j\le2n$. Apply (12).
* For $B_n\mathcal A_{p^r}$, label by inverse real cell and by forward tree vertex. Equal forward vertices give an integral quotient in $\Gamma$. The inverse real cell bound in [W, Lemma 3.4] gives $P\ll 2^{2n}M_g(2n+K)$ by summing over integral heights at most $2^{2n+9}$. For fixed first factor and inverse real cell, [W, Lemma 15.3] bounds the choices of the second factor by $O(p^{2r}2^{-2n})$ for $r\ge20n$. That lemma counts ambient rational matrices, with no generator restriction. Thus $E_\lambda\ll b_n^2 p^{4r}2^{-2n}$, and there are $O(p^{2r})$ forward vertices. The bounded product multiplicity in this order follows by taking inverses. Apply (12) again.

We include the numerical iteration to specify the scales needed. Write a loss $a$ at index $n$ for the lower bound $z_n\ge 2^{-a}$. For a bounded nonnegative sequence the estimate $M_z(2n+K)\ge2^{2n-b}$ gives an index in $[2n-b-O(1),2n+K]$ with loss at most $b+O(1)$. This follows by discarding the initial geometric tail of the sum and comparing with its total weight. Constants below are independent of the indices.

* Starting with loss $a$ for $f_n$, choose $r\in[200a,400a]$ using (11), rounding $a$ up to an integer. Then the error term in (14) is at most $f_n$ and the loss for $g_r$ is $o(a)$. The first inequality gives a new $f$ index $2n-a-o(a)-O(1)\le n'\le2n+K$ with loss at most $a+o(a)+O(1)$. For large enough $a$, we may label this loss by $1.01a$. Since $\beta=2$, start with $a$ large and $a/n<1/10$. The ratios of successive indices are between $3/2$ and $3$ and the loss-to-index ratio stays small. At the first crossing of any sufficiently large $v$ this gives an index in $[v,3v]$ with loss $O(v^{1/20})$, since $1.01<(3/2)^{1/20}$.
* For $g_n$ use the resulting $f$ index $r\in[Kn,3Kn]$. The second inequality gives a new $g$ index between $2n-a-O(n^{1/20})$ and $2n+K$ with loss at most $a+O(n^{1/20})$. Start with a large index from (11) with $a/n<1/10$. By enlarging the initial threshold the indices keep growing by factors in $[3/2,3]$ and the ratio stays below $1/10$. Summing the geometric series of loss increments gives a $g$ index in $[v,3v]$ with loss $O(v^{1/20})$ for all sufficiently large $v$.

Thus we can take $r,n\in[v,3v]$ with $g_r f_n\ge \exp(-O(v^{1/20}))$. The distinct products in $\mathcal A_{p^n}B_r$ have denominator $p^n$ and real heights between $2^r/8$ and $16\cdot2^r$. There are at least
$$
c_3 p^{2n} 2^{2r} \exp(-O(v^{1/20}))
$$
of them by bounded multiplicity. This contradicts (1), applied to $\Delta=J$ and a bounded number of adjacent real shells, if $J$ has no nonidentity unipotent. This proves the claim subject to the cited inputs.

## Scope

The upper estimate (1) does not use [W]. Its discrete short-word and overlap steps are checked in [Springer/Quotient.lean](../Springer/Quotient.lean) in a finite form, with a harmless factor two on the mass term. The spectral argument, the extension of the counting proof and its use for the rational image are mathematical arguments outside Lean. This note does not supply a lower bound $\alpha>1$ from uniqueness of complex representations.
