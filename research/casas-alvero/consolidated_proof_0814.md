# Casas–Alvero: the proof developed so far

**What is established:** an unconditional finiteness theorem for each fixed number of distinct roots, with an explicit degree bound, a stronger prime-power multiplicity obstruction, and substantial exact degree-20 eliminations. The unrestricted conjecture is not yet proved.

## 1. Set-up

Suppose, towards a contradiction, that a nontrivial monic polynomial
$$f(X)=\prod_{i=1}^{r}(X-a_i)^{m_i},\qquad n=\sum_i m_i,$$
has a common root with every proper Hasse derivative $H_jf$, $1\le j<n$. The $a_i$ are distinct, $m_i>0$, and $r\ge2$. Let
$$M=\max_i m_i,\qquad \delta=n-M.$$

Write
$$f(X)=\sum_{i=0}^{n}\binom ni b_iX^{n-i},\qquad b_0=1.$$
For every complementary derivative index $k$, choose a witnessing root $w_k$. The Hasse identity gives
$$0=\sum_{i=0}^{k}\binom ki b_iw_k^{k-i}.$$
Consequently
$$b_k=-\sum_{i<k}\binom ki b_iw_k^{k-i}.\tag{1}$$
This triangular recurrence eliminates the coefficients in terms of the actual marked roots. It retains their dependence rather than treating the derivatives as independent.

## 2. Prime-power residue obstruction

Choose a root of maximal multiplicity as zero. Over a $p$-adic algebraic closure, scale the roots so that every root is integral and at least one nonzero root is a unit. This normalization is now formalized directly over characteristic-zero fields using valuation rings in Lean.

Equation (1) guarantees every $b_i$ is integral. More precisely write $f(X)=\sum a_iX^{n-i}$, where $a_i=\binom ni b_i$; since $X^M$ divides $f$, $a_i=0$ for $i>\delta$.

Let $q=p^e$ divide $n$. Lucas's theorem shows that $a_i$ reduces to zero whenever $q$ does not divide $i$. Hence
$$\bar f(X)=\Phi(X^q).\tag{2}$$
At complementary indices divisible by $q$, the Hasse equations descend to the corresponding derivative equations of $\Phi$, which has degree $n/q$. The zero root and a unit nonzero root survive reduction, so $\Phi$ is nontrivial.

In particular the roots split into residue clusters whose masses are multiples of $q$. The cluster away from zero has mass at least $q$, so
$$\boxed{\delta\ge q.}\tag{3}$$

This already proves the conjecture for prime-power degree: if $n=q$, then $\delta\ge n$, impossible because $M\ge1$.

## 3. Stronger characteristic-zero lift: $\delta\ge2q$

Let $q=p^e\parallel n$ and $N=n/q$. Suppose $q\le\delta<2q$. By (2), the contracted polynomial has deficiency one, so its two roots have multiplicities $N-1$ and $1$.

Its centroid must itself be a root. Since $p\nmid N$, this forces $N\equiv1\pmod p$. Write $s=v_p(N-1)\ge1$.

Normalize the heavy residue cluster at zero and the light cluster at one. The critical witness $w=w_q$ for $H_{n-q}f$ is in the light cluster, so it is a unit. The equations $f(w)=0$ and $H_{n-q}f(w)=0$, after cancellation of the common term of index $q$, yield the exact identity
$$
\begin{aligned}
(\binom nq-1)w^\delta={}&
\sum_{i=1}^{q-1}\binom ni
(1-\binom{n-i}{q-i})b_iw^{\delta-i}\\
&+\sum_{i=q+1}^{\delta}\binom ni b_iw^{\delta-i}.
\end{aligned}
\tag{4}
$$
Now
$$\binom{qN}{q}=N\prod_{h=1}^{q-1}\left(1+\frac{q(N-1)}h\right).$$
Every factor differs from one by an element of valuation at least $s+1$. Therefore
$$v_p(\binom nq-1)=s.$$
Similarly, for $1\le i<q$,
$$v_p(1-\binom{n-i}{q-i})\ge s+1.$$
For $1\le t<q$ use
$$\binom n{q+t}\binom{q+t}{q}=\binom nq\binom{q(N-1)}t.$$
The second factor on the left and the first on the right are units, and $v_p(\binom{q(N-1)}t)\ge s+1$.

Thus the left side of (4) has valuation exactly $s$, while every term on its right has valuation at least $s+1$. Contradiction.

We have proved the stronger necessary condition
$$\boxed{\delta\ge2p^e\quad\text{for every }p^e\parallel n.}\tag{5}$$
The valuation proof is written and independently audited; its constituent binomial identities are formalized, but the entire stronger lift is not yet assembled in Lean.

## 4. The tensor recurrence: an upper bound for deficiency

For every actual root define
$$G_i(t)=\prod_{j\ne i}(1+(a_i-a_j)t)^{m_j}=\sum_{k\ge0}g_{k,i}t^k.$$
By expanding $f(a_i+X)$,
$$g_{k,i}=H_{n-k}f(a_i).$$
Therefore the CA assumption says
$$Y_k:=\prod_{i=1}^rg_{k,i}=0\quad(k\ge1),\qquad Y_0=1.\tag{6}$$
For $k\ge n$ this remains true because the individual coefficient sequences terminate.

Put $d=r-1$ and
$$A_i(t)=\prod_{j\ne i}(1+(a_i-a_j)t),\qquad B_i(t)=A_i(t)G_i'(t)/G_i(t).$$
Then $\deg A_i=d$, $\deg B_i\le d-1$, and
$$[t^{d-1}]B_i=(n-m_i)[t^d]A_i.$$
Comparing coefficients in $A_iG_i'=B_iG_i$ yields the order-$d$ recurrence
$$
(k+1)g_{k+1,i}
=\sum_{j=0}^{d-1}(B_{ij}-(k-j)A_{i,j+1})g_{k-j,i}.
\tag{7}
$$
The vector $v_{k,i}=(g_{k,i},\ldots,g_{k-d+1,i})^T$ evolves by a companion matrix $M_i(k)$. Its determinant, up to sign, is
$$\det M_i(k)=\frac{A_{id}(n-m_i-k+d-1)}{k+1}.$$
Thus it is invertible at every nonnegative integer $k<n-m_i+d-1$.

Tensor these $r$ systems. The state $W_k=\bigotimes_i v_{k,i}$ has dimension $D=d^r$, evolves by $M(k)=\bigotimes_iM_i(k)$, and has a fixed observation row $e$ satisfying $eW_k=Y_k$. The matrix $M(k)$ is invertible up to
$$S=\delta+d-1.$$
Its denominator is $(k+1)^r$ and its numerator has degree at most $r$.

Define rational observation rows
$$O_0(k)=e,\quad O_j(k)=eM(k+j-1)\cdots M(k).$$
The semilinear map $T:v(k)\mapsto v(k+1)M(k)$ is invertible. If the first $s$ rows are independent and $O_s$ dependent, applying $T$ repeatedly shows all later rows lie in the same span. This span is also preserved by $T^{-1}$.

Clear the denominator of each $O_j$. Its polynomial entries have degree at most $rj$. A nonzero $s\times s$ minor $\Delta(k)$ of the first $s$ rows therefore satisfies
$$\deg\Delta\le\frac{rs(s-1)}2\le\frac{rD(D-1)}2.$$

Suppose $S>\deg\Delta$. Some $L\in\{1,\ldots,S\}$ satisfies $\Delta(L)\ne0$. Equation (6) then makes every observation $O_j(L)W_L$ vanish. Since the backward row $T^{-L}e$ lies in the same span, its row identity specializes at $L$: denominators are nonzero and all backward updates are invertible.

But
$$ (T^{-L}e)(L)W_L=eW_0=Y_0=1,$$
contradicting its vanishing. Hence
$$\boxed{\delta+r-2\le\frac{rD(D-1)}2,\qquad D=(r-1)^r.}\tag{8}$$

This is an actual, unconditional characteristic-zero theorem. Its complete Hasse-root-factor proof has compiled in Lean with only the standard axioms.

## 5. Combining the lower and upper bounds

Define
$$B_r=\frac{rD(D-1)}2-r+2.$$
By (3) every exact prime-power divisor of $n$ is at most $\delta\le B_r$. Hence
$$\boxed{n\mid\operatorname{lcm}(1,2,\ldots,B_r).}\tag{9}$$

Using the stronger audited paper proof (5) gives the sharper bound
$$n\mid\operatorname{lcm}(1,2,\ldots,\lfloor B_r/2\rfloor).\tag{10}$$

Thus for every fixed $r$, the degrees of all possible nontrivial counterexamples are restricted to a finite explicit set. This is the strongest general conclusion of the current proof. For a fixed bound on $r$, exact polynomial elimination is therefore a terminating decision procedure.

The valuation normalization and deficiency theorem are separately compiled; their direct combined Lean file is currently being compiled.

## 6. A new near-prime obstruction

Let $n=p+u$ with $1\le u<p$. For integral normalized roots, (1) gives integral $b_i$ and Lucas forces
$$\bar f=X^pA+B,\qquad A\text{ monic of degree }u,\quad\deg B\le u.$$
Since $H_p\bar f=A$ must share a root with $\bar f$, $D_0=\gcd(A,B)$ has positive degree $d_0$.

If $A,B$ are not proportional, put $A_0=A/D_0$, $B_0=B/D_0$, and $G=X^pA_0+B_0$. The Wronskian
$$W=A_0B_0'-A_0'B_0$$
is nonzero, since the coprime polynomials have degree below $p$. Its degree is at most $2(u-d_0)-2$. The identity $A_0G'-A_0'G=W$ bounds the excess multiplicity of $G$ by $\deg W$. Reduction cannot increase the number of distinct roots, so
$$\boxed{n-r\le d_0+\deg W\le2u-3.}$$

Otherwise $A,B$ are proportional, and $\bar f=(X-\beta)^pA$, giving a single cluster containing at least $p$ roots. This dichotomy is valid for arbitrary configurations, not just two-witness words.

For $u=2$, I can exclude every nonproportional pattern. Centering at the centroid gives $A=X^2+c$, $B=bX^2+eX$:
- If $c=0$, nonproportionality requires $e\ne0$. Then $\bar f=XG$ with $G=X^{p+1}+bX+e$ and $G-XG'=e$. It is squarefree, contradicting the required repeated root.
- If $c\ne0$, write $A=(X-\alpha)(X+\alpha)$. The common $H_p$ witness forces $B=bX(X-\alpha)$ after renaming $\alpha$. Then $G=\bar f/(X-\alpha)$ is squarefree by the same Wronskian argument. A repeated root must occur at $\alpha$, giving $b=-2\alpha^p$. The Hasse derivative $H_2\bar f=X^p+b$ has unique root $2\alpha$, but $\bar f(2\alpha)=2\alpha^{p+2}\ne0$. Contradiction.

Therefore in degree $p+2$, the only possible nontrivial residue shapes after scaling are
$$X^p(X^2-1)\quad\text{or}\quad X^2(X-1)^p.$$
This is a newly obtained restriction, not a proof that neither shape lifts.

## 7. Degree 20: exact computational specialization

The degree-20 search uses the actual characteristic-zero recurrence at exponent $i$:
$$b_i=-\sum_{j>i}\binom{20-i}{j-i}b_jy_i^{j-i}.$$
Combine residue constraints at primes 2, 5 and 19 with the Newton polygon and the root and centroid equations. The independent census produces 340 candidate multiplicity-six masks. The specialists have provisionally eliminated 331 of them; the remaining nine masks are:

- 1824, 3680, 5280, 7456
- 3776, 6592, 6594
- 7040, 6400

The masks correspond to explicit witness index sets, not nine potential counterexamples. Many branches within these nine are already ruled out. All 68 seven-support masks were independently eliminated. The remaining maximum-multiplicity five and below cases are still open. Not every valuation reduction underlying the 331 exclusions has yet been independently audited.

## 8. The exact unrestricted gap

The upper bound $B_r$ grows with $r$. Although (5) and (8) bound possible counterexamples with a fixed number of roots, they do not exclude a counterexample with an arbitrarily large number of distinct roots.

Ghosh's Hypothesis L concerns a uniform local estimate for the system $Q_i=E_i+c_iG_i$, where $E_i$ and $G_i$ have successive homogeneous degrees. If the leading forms $E_i$ have no common nonzero zero, compactness on the unit sphere gives the required uniform estimate. The unresolved implication is:

**Isolated origin at the all-one parameter $\implies$ the leading homogeneous system has isolated origin.**

One cannot simply assert the second condition: it is essentially the original conjecture. That is the gap the all-degree research is attacking.

## Full reproducible research
- [Integrated tensor proof and degree bound](https://github.com/ytfv/Actoddorder-leinster/blob/research/casas-alvero/research/casas-alvero/effective_deficiency_bound.md)
- [Prime-power coefficient lift](https://github.com/ytfv/Actoddorder-leinster/blob/research/casas-alvero/research/casas-alvero/critical_witness_coefficient_lift.md)
- [Lean tensor theorem](https://github.com/ytfv/Actoddorder-leinster/blob/research/casas-alvero/research/casas-alvero/CACompanionStateBound.lean)
- [Lean valuation normalization](https://github.com/ytfv/Actoddorder-leinster/blob/research/casas-alvero/research/casas-alvero/PrimePowerResidue.lean)
- [Degree-20 remaining nine cases](https://github.com/ytfv/Actoddorder-leinster/blob/research/casas-alvero/research/casas-alvero/degree20_m6_high_r_frontier_0800.md)
- [Complete research index and all auxiliary proofs](https://github.com/ytfv/Actoddorder-leinster/blob/research/casas-alvero/research/casas-alvero/RESEARCH.md)

**Conclusion:** The fixed-distinct-root finiteness theorem is proved; the full Casas–Alvero conjecture and Hypothesis L remain open. The swarm is continuing the unrestricted attack.