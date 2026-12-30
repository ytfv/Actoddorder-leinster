# A finite trace criterion for Kourovka 19.79

Let $G$ have exactly one isomorphism class of irreducible complex representations in each positive finite dimension. Fix any irreducible representation $\rho$ of degree two, and write $\chi=\mathrm{tr}\,\rho$.

**Theorem.** The following statements are equivalent.

1. Some normal subgroup $N$ of $G$ satisfies $G/N\simeq\mathrm{SL}_2(\mathbb Q)$.
2. There are $u,a\in G$ with
   $$\chi(u)=2,\qquad \chi(ua)-\chi(a)=1.$$

The Lean statement is `quotient_iff_unit_pair` in [Springer/Quotient.lean](../Springer/Quotient.lean). Existence of the pair from the representation hypothesis alone remains open. The word “finite” refers to the number of witnesses and equations. No bound on a search for them is asserted.

## Proof

The forward implication follows by lifting the two matrices

$$
U(1)=\begin{pmatrix}1&1\\0&1\end{pmatrix},
\qquad
J=\begin{pmatrix}0&-1\\1&0\end{pmatrix}
$$

along a surjection. Its natural complex representation is irreducible and therefore has character $\chi$.

For the reverse implication we use the previously established determinant and character consequences of uniqueness. All determinants equal one, and all the values of $\chi$ are rational.

**Choosing a basis.** The trace difference excludes $\rho(u)=I$. Choose a nonzero fixed vector $v$ of $\rho(u)$. In a basis beginning with $v$ write $\rho(u)=U(c)$, where $U(c)$ denotes the upper shear with parameter $c$. The trace difference equals $c\,\rho(a)_{21}=1$, so $v,\rho(a)v$ are independent. In this new basis
$$
\rho(u)=U(1),\qquad \rho(a)=\begin{pmatrix}0&-1\\1&\chi(a)\end{pmatrix}.
$$
For $Y=\rho(g)$ its lower left entry is $\chi(ug)-\chi(g)$ and its lower right entry is $(Y\rho(a))_{21}$. The trace gives $Y_{11}$ and $(Y\rho(a))_{11}=Y_{12}$. Thus all entries are rational. Write $\varphi$ for this realization and $H=\varphi(G)$. Conjugating $U(-1)$ by $\varphi(a)$ gives the lower shear $L(1)$. Multiplying on both sides by $U(-1)$ yields $J$. This is `integral_form`.

**Excluding finite images in this case.** We give the interpolation argument used in the file. It avoids an algebraic group classification. For $n\ge0$ set
$$
V_n(x,y)=(x^i y^{n-i})_{0\le i\le n}.
$$
A matrix $A$ acts by $P_n(A)V_n(x,y)=V_n(A(x,y)^t)$. Existence follows by the binomial formula. The vectors $V_n(m,1)$ for $m=0,\ldots,n$ form a basis by Vandermonde, giving uniqueness and the multiplication law.

The group $H$ contains $U(m)$ and $L(m)$ for every integer $m$. For any nonzero vector $v$, some $P_n(L(m))v$ has nonzero zeroth coordinate. This coordinate is the polynomial $\sum_i\binom ni m^i v_i$. Choose weights $w_0,\ldots,w_n$ with $\sum_m w_m m^i=\mathbf{1}_{i=n}$ for $0\le i\le n$, again by Vandermonde. Then
$$
\sum_m w_m P_n(U(m))v=v_0 V_n(1,0).
$$
It suffices to test on $V_n(x,y)$, where the left hand side extracts the leading coefficient in $m$ of $V_n(x+my,y)$. Finally $P_n(U(m)J)V_n(1,0)=V_n(m,1)$. Every nonzero orbit spans the space. For $n>0$ that last orbit is infinite. This proves `Powers.irred` and the orbit assertion used in `finite_irred_trivial`.

By uniqueness every irreducible representation of dimension greater than one has infinite image. The only one-dimensional representation is trivial. A nontrivial finite quotient would have a nontrivial irreducible complex representation. Explicitly, act by right translation on functions on the quotient modulo constants. A minimal nonzero invariant subspace is irreducible. A fixed function class would give an additive homomorphism into $\mathbb C$ by taking differences, hence would be constant. The proof in `FiniteAction.no_finite_images` also covers maps into finite monoids by passing to the image.

**Recovering all rational parameters.** Suppose $g\in H$ has first column $(x,y)^t$. Clear the two denominators by one positive integer. Integer row additions and $J$ implement the Euclidean algorithm, producing an upper triangular element of $H$ with first column $(d,0)^t$. Both $x$ and $y$ are integer multiples of $d$. Conjugating $U(1)$ by this element gives $U(d^2)$. Write $d=r/s$ in lowest terms. Bézout applied to $r^2,s^2$ gives $U(1/s^2)$, hence $U(d)$. We have $U(x),U(y)\in H$. Replace $g$ by $gJ$ for its second column. This proves `IntegralShears.entries`.

Fix a prime $p$. If $U(1/p)\notin H$, no entry of any $g\in H$ can have reduced denominator divisible by $p$. Indeed $U(r/s)$ and $U(1)$ give $U(1/s)$ by Bézout. Thus reduction modulo $p$ gives a finite image of $G$ in which $U(1)$ survives. This contradicts the preceding paragraph.

For each prime $p$ the product $U(1/p)J U(p)J U(1/p)J$ is diagonal with ratio $1/p^2$ between its two entries. Conjugation followed by taking a $p$-th power sends $U(x)$ to $U(x/p)$. Factoring denominators gives $U(\mathbb Q)\subset H$, and $J$ gives the opposite shears. Elementary elimination yields $H=\mathrm{SL}_2(\mathbb Q)$. Take $N=\ker\varphi$. This finishes the equivalence without any commensurator or arithmeticity conjecture.

## An alternative sufficient test with trace bounds

The Lean result `quotient_iff_power_test` replaces the first trace equation by the following bounds. For some $k\ge0$ and $g,a\in G$, set $u=g^{3\cdot 2^{k+2}}$ and $q=\chi(u)\in\mathbb Q$. Require
$$
\operatorname{den}(q)\le 2^{k+2},\qquad
q\le k+3,\qquad
\chi(ua)-\chi(a)=1.
$$
Here $\operatorname{den}$ means positive reduced denominator. To see why this works, put $r=\chi(g)$ and $s=r^3-3r$. Squaring a determinant-one matrix changes its trace by $t\mapsto t^2-2$. In lowest terms this squares the denominator at every step. The bound forces $s$ integral, and then $r$ is integral by the monic cubic equation. If $|s|\ge3$, one squaring already gives at least $7$ and each later squaring increases the value by at least one. This violates the upper bound. Thus $|s|\le2$, giving $r\in\{-2,-1,0,1,2\}$. In every case two squarings after cubing give trace two. Conversely, in the quotient use $k=0$, $U(1/12)$ and $J$.

## A criterion using only inequalities on fractions

There are two further equivalents of the quotient, checked as `quotient_iff_small_power` and `quotient_iff_all_roots`.

* For some $g,a\in G$ and some positive integer $n$, put $m=n!$, $L=3\cdot 2^{n+2}$ and $u=g^{2mL}$. Write $q=\chi(u)$ and $s=\chi(ua)-\chi(a)$ in lowest terms. Then
  $$
  \operatorname{den}(q)\le 2^{n+2},\qquad q\le n+3,\qquad 0<|\operatorname{num}(s)|\le n .
  $$
* In $\rho(G)$ there is one $X\ne I$ for which every positive integer $r$ admits some $Y_r\in \rho(G)$ with $Y_r^r=X$. There is no compatibility condition between these roots.

For the first condition, the previous trace estimate applied to $g^{2m}$ gives $q=2$. The nonzero numerator rules out the identity. In a suitable rational basis $\rho(u)=U(c)$ with $c\ne 0$. Put $Y=\rho(g^L)$. As $Y^{2m}=U(c)$, $Y$ commutes with $U(c)$. Comparing entries gives $Y_{21}=0$ and equal diagonal entries. Their product is one. Thus $Y^2=U(d)$ with $md=c$.

Writing $A=\rho(a)$ gives $s=cA_{21}$. Since $0<|\operatorname{num}(s)|\le n$, this numerator divides $m$. Therefore $j=m/s$ is a signed integer. The image contains $(Y^2)^j=U(jd)$, and its trace difference against $A$ is $jdA_{21}=js/m=1$. This gives the required pair.

For the second condition write $X=\rho(u)$. Take $k$ sufficiently large that the fixed rational trace of $X$ satisfies both bounds in the previous trace estimate. Apply that estimate to a $(3\cdot2^{k+2})$-th root of $X$. It gives $\chi(u)=2$. Irreducibility now supplies an $a$ for which the trace difference is nonzero, by moving the unique fixed line of $X$. Take $n$ equal to the absolute numerator of the difference and lift a $(2n! \cdot 3\cdot 2^{n+2})$-th root to $g$. This proves the first condition.

Finally a quotient provides all roots of $U(1)$ via $U(1/r)$, and the given degree-two representation is equivalent to the one from the quotient.

## Remaining question

Does the representation hypothesis alone force `UnitPair ρ`? This is the unresolved implication of 19.79. The integral-generator proof above uses the pair. There is now a separate [proof using eigenvalue ratios](springer-1979-quotient.md#9-excluding-finite-quotients-before-finding-a-unipotent) of `Springer.no_finite_images`, which allows this obstruction to be used before finding the pair. The [growth argument](springer-1979-growth.md) has a separate hypothesis on the number of integral elements. None of the equivalences above supplies that hypothesis.

The source problem is [T. Springer, communicated by J.-P. Serre, Kourovka Notebook, 21st edition, p. 155](https://kourovkanotebookorg.wordpress.com/wp-content/uploads/2026/12/21tkt-2.pdf#page=155). The broader question of Zariski-dense rational subgroups without nontrivial finite quotients is [McKay and Serre, Problem 15.57, p. 94](https://kourovkanotebookorg.wordpress.com/wp-content/uploads/2026/12/21tkt-2.pdf#page=94).
