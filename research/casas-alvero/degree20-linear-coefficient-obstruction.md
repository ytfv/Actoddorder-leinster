# Degrees one above a prime: a mandatory linear coefficient

**Proposition.** Let $p$ be prime and $n=p+1$. If a nontrivial centered Casas–Alvero polynomial of degree $n$ exists over characteristic zero, then its coefficient of $X$ is nonzero. Equivalently, in
$$
f(X)=X^{p+1}+\sum_{m\in S}a_mX^{p+1-m},\qquad
S\subseteq\{2,\ldots,p\},\quad a_m\ne0,
$$
one necessarily has $p\in S$.

In particular, for degree 20 ($p=19$), the coefficient of $X$ must be nonzero. This is an all-support obstruction: it does not assume that $S$ has size at most three.

## Proof

Suppose instead that $p\notin S$, so $S\subseteq\{2,\ldots,p-1\}$. For each $m\in S$, choose a common root $r_m$ of $f$ and its Hasse derivative of order $p+1-m$. The Hasse-derivative equation is
$$
0=\sum_{i=0}^{m}\binom{p+1-i}{m-i}a_i r_m^{m-i},
\qquad a_0=1,
$$
where $a_i=0$ for $i\notin S\cup\{0\}$. In particular,
$$
a_m=-\binom{p+1}{m}r_m^m-
\sum_{\substack{i\in S\\i<m}}
\binom{p+1-i}{m-i}a_i r_m^{m-i}.
\tag{1}
$$

We may take an algebraic-number solution of this finite polynomial system with the prescribed $a_m\ne0$: encode each nonvanishing condition by an auxiliary inverse variable and apply the weak Nullstellensatz. Pass to a splitting field of the polynomial and embed it into an algebraic closure of $\mathbb Q_p$. Scale all roots by a root of minimum valuation among the full root multiset. Then every scaled root, every witness (each of which is a root of the polynomial), and every scaled coefficient is integral, and at least one root of the polynomial is a unit. The Casas–Alvero equations and the support are preserved by this scaling.

For every integer $m$ with $2\le m\le p-1$,
$$
p\mid\binom{p+1}{m},
$$
because $\binom{p+1}{m}=\frac{p+1}{m}\binom{p}{m-1}$ and $p\mid\binom{p}{m-1}$. Reduce (1) modulo the maximal ideal. Induction on $m\in S$, in increasing order, now gives $\bar a_m=0$ for every $m\in S$: the first term vanishes by the displayed divisibility, and every term in the sum contains an earlier coefficient already shown to vanish.

Thus the reduced polynomial is exactly $X^{p+1}$. But at least one scaled root of the polynomial is a unit, and it remains a root of the reduced polynomial. This is impossible, since the only root of $X^{p+1}$ in the residue field is zero. Contradiction. Therefore $p\in S$. The degree-20 statement follows by taking $p=19$. $\square$

## Consequence and relation to existing certificates

The reduction is independent of support size and applies in every degree one above a prime. In degree 20, combined with the existing exact support sieve, which excludes every support of size at most three, it says that a hypothetical nontrivial example must have at least four nonleading nonzero coefficients, one of which is the linear coefficient.

The argument uses the prime $p=n-1$ and a simple divisibility identity; it is not a finite enumeration over candidate supports. It does not resolve degree 20, since supports containing 19 and at least three further indices remain possible. The algebraic-realization and valuation-scaling bridge should be formalized separately before this is treated as a machine-checked theorem. No novelty claim is made.
