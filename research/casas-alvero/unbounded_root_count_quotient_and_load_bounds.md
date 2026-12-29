# Unbounded-root-count attack: prime-power quotient and witness loads

**Status (29 December 2026).** Two exact general-degree reductions. Neither closes the unrestricted conjecture. The characteristic-\(p\) quotient theorem is a new root-count-independent strengthening of the prime-power coefficient argument; the witness-load theorem extends the audited pairwise Pascal obstruction to boundary labels. The full quotient descent and the all-label Pascal statement are not yet Lean-formalized.

## 1. Prime-power quotient theorem

Let \(f\) be a hypothetical nontrivial complex Casas–Alvero polynomial of degree \(n\), with maximum root multiplicity \(M\), deficiency \(\delta=n-M\), and \(q=p^a\parallel n\). Set \(m=n/q\), so \(p\nmid m\).

After choosing one root witness for each of the \(\delta\) high derivative orders, the incidence system is finite algebraic data over \(\mathbb Q\): root distinctness and the existence of a nonzero root are encoded by inverse variables. A complex solution therefore gives a solution over \(\overline{\mathbb Q}\) by the weak Nullstellensatz. Embed its number field in \(\overline{\mathbb Q}_p\). Translate a maximum-multiplicity root to zero and scale by a root of maximal \(p\)-adic absolute value. Every root and every selected witness is now integral, and at least one nonzero root is a unit.

Write
\[
 f(X)=X^{n-\delta}Q(X),\qquad
 Q(X)=X^\delta+a_1X^{\delta-1}+\cdots+a_\delta,
 \quad a_0:=1.
\]
All \(a_i\) are integral. For every \(1\le j\le\delta\), choose a root \(w_j\) of \(f\) satisfying \(H_{n-j}f(w_j)=0\), where \(H_s\) denotes the \(s\)-th Hasse derivative. Expanding gives the exact identity
\[
 0=\sum_{i=0}^{j}\binom{n-i}{j-i}a_iw_j^{j-i}. \tag{1}
\]

**Coefficient-gap claim.** If \(q\nmid j\), then \(a_j\equiv0\pmod p\).

Proof is induction on \(j\). In (1), the \(i=j\) term is \(a_j\). For \(i<j\) with \(q\nmid i\), the term vanishes modulo \(p\) by induction. If \(q\mid i\), then \(q\mid n-i\), whereas \(q\nmid j-i\). Lucas's theorem, applied to the lowest \(a\) base-\(p\) digits, gives
\[
 \binom{n-i}{j-i}\equiv0\pmod p.
\]
Thus every term except \(a_j\) vanishes modulo \(p\), proving the claim.

Put \(L=\lfloor\delta/q\rfloor\) and
\[
 F(Y)=Y^m+\sum_{\ell=1}^{L}\bar a_{q\ell}Y^{m-\ell}
 \in\overline{\mathbb F}_p[Y],
\]
where bars denote reduction. The coefficient-gap claim gives the exact identity
\[
 \bar f(X)=F(X^q). \tag{2}
\]
At least one nonzero root of \(f\) was normalized to be a unit. Its residue is a nonzero root of \(\bar f\), so (2) shows that \(F\) has a nonzero root. In particular, \(F\) is nonmonomial.

For each \(1\le\ell\le L\), Lucas's theorem also gives
\[
 H_{n-q\ell}\bar f(X)
   =\bigl(H_{m-\ell}F\bigr)(X^q). \tag{3}
\]
The selected witness \(w_{q\ell}\) for order \(n-q\ell\) therefore reduces to a common root of \(F\) and \(H_{m-\ell}F\), after applying \(x\mapsto x^q\). Meanwhile \(F\) has a root at zero of multiplicity at least \(m-L\), so zero automatically witnesses \(H_jF\) for \(1\le j<m-L\). These are all derivative orders \(1,\ldots,m-1\). We have proved:

**Theorem 1.** The zero-cover hypothesis in characteristic zero implies that, for every \(q=p^a\parallel n\), there is a **nonmonomial Hasse–Casas–Alvero polynomial**
\[
 F\in\overline{\mathbb F}_p[Y],\qquad \deg F=m=n/q,
\]
whose deficiency satisfies
\[
 \delta(F)\le \left\lfloor\frac{\delta}{q}\right\rfloor. \tag{4}
\]

In particular \(L\ne0\), since \(L=0\) would make \(F=Y^m\), contrary to its nonzero root. Thus \(\delta\ge q\). This recovers the established prime-power lower bound, but (4) retains the entire descended Hasse–CA structure, not merely the residue-cluster mass.

### A sharper consequence when \(q\le\delta<2q\)

The following small-deficiency classification is exact in characteristic \(p\).

**Lemma 2.** Let \(G\) be a nonmonomial Hasse–CA polynomial of degree \(m>1\) over an algebraically closed field of characteristic \(p\). If \(\delta(G)\le1\) and \(G\) has a root of multiplicity at least \(m-1\) at zero, then, after scaling the other root to \(1\),
\[
 G(Y)=Y^{m-1}(Y-1),
\]
and necessarily \(m\equiv1\pmod p\). Conversely, this polynomial is Hasse–CA whenever \(m\equiv1\pmod p\).

Indeed nonmonomiality forces the deficiency to be exactly one, so the displayed factorization follows. For \(1\le j\le m-2\), \(H_jG\) vanishes at zero. The last derivative is
\[
 H_{m-1}G=mY-1.
\]
Its common root with \(G\) must be \(Y=1\), which is a root exactly when \(m\equiv1\pmod p\). This also proves the converse.

Consequently, if \(q\le\delta<2q\), Theorem 1 has \(L=1\), and
\[
 \boxed{m=n/q\equiv1\pmod p.}
\]
If this congruence fails, then
\[
 \boxed{\delta\ge2q.} \tag{5}
\]
In the exceptional congruence case the first residue polynomial is forced to have the exact form
\[
 \bar f(X)=X^{n-q}(X^q-c),\qquad c\ne0,
\]
after the chosen normalization. Thus the possible interval just above the prime-power lower bound is reduced to a very rigid two-cluster residue shape.

**Red-team boundary.** It is false that a nonmonomial Hasse–CA polynomial of degree prime to \(p\) must be monomial. For example, over \(\mathbb F_2\),
\[
 G(X)=X^3+X
\]
is Hasse–CA: \(H_1G=X^2+1\) shares the root \(1\), and \(H_2G=X\) shares the root \(0\). Its degree \(3\) is prime to \(2\), and its deficiency is \(1\). The congruence \(3\equiv1\pmod2\) is exactly the exceptional case in Lemma 2. Any argument that tries to turn the quotient in Theorem 1 into a contradiction using only \(p\nmid m\) is therefore invalid.

## 2. All-label Pascal witness-load inequality

Let \(a_1,\ldots,a_r\) be the distinct complex roots, with multiplicities \(m_i\), and choose one witness label for each derivative \(H_{n-k}f\), \(1\le k\le\delta\). Let
\[
 K_i=\{k:\text{the selected witness for }H_{n-k}f
                    \text{ is the root }a_i\}.
\]
Then the \(K_i\) partition \(\{1,\ldots,\delta\}\). By the convex-hull boundary-witness lemma, a boundary root cannot witness an order \(n-k\ge M\); hence \(K_i=\varnothing\) for every boundary label.

The audited pairwise Pascal-minor argument in pairwise_pascal_witness_obstruction.md in fact gives, for **any two distinct root labels**, not merely two interior labels,
\[
 \boxed{m_a+m_b+|K_a|+|K_b|\le n.} \tag{6}
\]
If both labels are boundary labels, this is immediate from \(m_a+m_b\le n\). Otherwise repeat the existing proof after the affine normalization \(a=0,b=1\). The Taylor support at zero is
\[
 \{u,\ldots,M-1\}\cup Q_b\cup Q_R\cup\{n\},
\]
where \(u=m_a\), \(Q_b=\{n-k:k\in K_b\}\), and \(Q_R\) consists of the high derivative orders assigned to all other labels. A violation of (6) forces the multiplicity \(v=m_b\) at one to satisfy
\[
 v\ge (M-u)+|K_R|+1.
\]
The zero derivatives at one then provide the consecutive Pascal rows together with the rows indexed by \(Q_b\). The square matrix has entries \(\binom{c_j}{r_i}\), with increasing row and column indices satisfying \(r_i\le c_i\); its determinant is strictly positive by the same Lindström–Gessel–Viennot argument already recorded in the pairwise note. All Taylor coefficients, including the leading one, would vanish, a contradiction. The proof does not require either selected label to be interior; boundary labels simply contribute empty witness sets.

Set \(x_i=m_i+|K_i|\). Then
\[
 \sum_i x_i=n+\delta,\qquad x_i+x_j\le n\quad(i\ne j). \tag{7}
\]
Two consequences are immediate.

First, if \(x_{(1)}\ge x_{(2)}\) are the two largest loads, then
\[
 x_{(2)}\ge\frac{\delta}{r-2}\qquad(r\ge3),
\]
because \(n+\delta=\sum_i x_i\le x_{(1)}+(r-1)x_{(2)}
\le n+(r-2)x_{(2)}\).

Second, let \(i_*\) be a maximum-multiplicity label, \(m_{i_*}=M\), and write \(K_*=|K_{i_*}|\). Summing (6) over all \(j\ne i_*\) gives
\[
 \boxed{(r-2)K_*\le(r-3)\delta\qquad(r\ge3).} \tag{8}
\]
In particular, for \(r=3\) the maximum-multiplicity root cannot witness any of the \(\delta\) high derivatives. (The separate geometric theorem that every nontrivial example has at least two interior labels already rules out \(r\le3\); (8) is a compatible algebraic load constraint, not a new solution of those cases.)

## 3. What these reductions do—and do not—resolve

Theorem 1 is independent of \(r\), and (5) improves the known p-adic lower bound for every prime-power divisor whose cofactor is not \(1\) modulo its prime, unless the deficiency has already reached twice that prime power. But it still permits the exceptional case \(n/q\equiv1\pmod p\), and characteristic-\(p\) Hasse–CA polynomials do exist there. It also does not couple the different primes strongly enough to force a contradiction.

The load inequality (6) controls how the \(\delta\) marked high-order witnesses can be distributed among all root labels. For large \(r\), (8) still allows the maximum-multiplicity label to carry a positive fraction of the assignments, and (7) permits the load to spread over many labels. Thus it does not give a uniform bound on \(r\).

The tensor audit also rules out a tempting shortcut: the generic observability rank of the existing \(r\)-fold tensor system is at least \(2^{r-2}\). A polynomial-in-\(r\) deficiency estimate cannot follow from a generic rank bound for that same tensor system alone.

The next mathematically viable target is to preserve the **higher \(p\)-adic lift** of the non-\(q\)-multiple equations (1), together with the actual witness labels \(w_j\), after the residue has collapsed to \(F(X^q)\). Merely recording residue multiplicity partitions or a few marked derivative incidences is insufficient; the repository's hostile \(F_t\) family in cross_prime_marked_witness_sieve.md already shows this. In the exceptional case \(q\le\delta<2q\), the first residue is forced to \(X^{n-q}(X^q-c)\); the remaining task is to show that the first nonzero \(p\)-adic layers of the other marked equations cannot lift this residue for all primes dividing \(n\), or to derive a stronger characteristic-\(p\) quotient constraint for \(L\ge2\).

## 4. Formalisation boundary

The existing ModularSupport.lean formalizes Lucas-driven coefficient vanishing, the \(p^a\)-Frobenius expand/contract identity, and divisibility of root multiplicities in characteristic \(p\). TaylorCoeff.lean formalizes the zero-cover/Hasse-CA equivalence. Those are the formal foundations used here. The complete quotient theorem above, Lemma 2, and the all-label Pascal extension have not yet been added to Lean; no formal verification is claimed for those new paper arguments.


## Root multiplicities in the quotient obey Lucas digit support

The quotient Hasse–Casas–Alvero polynomial \(F\) has an additional restriction beyond its deficiency bound. More generally, let \(P\in K[X]\) be any Hasse–Casas–Alvero polynomial of degree \(m\) over a field of characteristic \(p\), and let \(\mu\) be the multiplicity of any root \(b\). Then
\[
\boxed{\binom m\mu\not\equiv0\pmod p.}
\tag{14}
\]
Indeed, translate \(b\) to zero. The coefficient of \(X^\mu\) in \(P(b+X)\) is nonzero by the definition of root multiplicity. If \(\binom m\mu=0\) in the field, the coefficient-vanishing theorem ModularSupport.lean::coeff_zero_of_choose_zero, applied to this translated Hasse–CA polynomial, forces that coefficient to vanish, a contradiction. Translation preserves the Hasse–CA conditions because Hasse differentiation commutes with Taylor translation.

By Lucas' theorem, (14) is equivalent to the digitwise inequalities
\[
\mu_j\le m_j\quad\text{for every base-\(p\) digit position }j,
\]
where \(\mu=\sum_j\mu_jp^j\) and \(m=\sum_jm_jp^j\). In particular, if \(M_F\) is the maximum root multiplicity of the quotient and \(d_F=m-M_F\) its deficiency, then
\[
\boxed{\binom m{d_F}\not\equiv0\pmod p,}
\tag{15}
\]
so \(d_F\) is also digitwise bounded by \(m\); the subtraction \(m-d_F=M_F\) has no borrowing in base \(p\).

This is an all-degree arithmetic filter on the quotient multiplicity profile. It rules out any proposed quotient deficiency whose base-\(p\) digits exceed those of \(m\), even when the quotient deficiency is too large for the deficiency-one/two classification. The branch's exact hostile family with \(m=1+(p+1)p^b\) and \(d_F=p^b\) passes the test, since its nonzero digits are supported at positions already present in \(m\). Thus (15) is a genuine necessary condition, not a contradiction by itself.


### A gap in the quotient deficiency spectrum when \(m\equiv1\pmod p\)

Let \(h=v_p(m-1)\ge1\). If \(d_F\) is the quotient deficiency, then
\[
\boxed{d_F=1\quad\text{or}\quad d_F\ge p^h.}
\tag{16}
\]
Indeed, (15) says the base-\(p\) digits of \(d_F\) are bounded by those of \(m\). Since \(m\equiv1\pmod{p^h}\), its digits below position \(h\) are \(1,0,\ldots,0\). A positive digitwise-bounded integer smaller than \(p^h\) can therefore only be \(1\). This proves (16).

Combining \(q d_F\le\delta\) with (16), we obtain the following sharper alternative for every exact prime-power divisor \(q=p^a\parallel n\), with \(m=n/q\):
\[
\boxed{
v_p(m-1)=h\ge1
\quad\Longrightarrow\quad
\left[
\begin{array}{ll}
d_F=1,&\text{the quotient is }X^{m-1}(X-c),\ c\ne0,\\[1mm]
\text{or}&\delta\ge q p^h.
\end{array}
\right.
}
\tag{17}
\]
The first branch is precisely the exceptional deficiency-one quotient left by the critical-witness coefficient-lift theorem; that theorem still gives \(\delta\ge2q\) in this branch. For odd \(p\), the gap \(2,\ldots,p^h-1\) is completely removed, and for \(p=2,h\ge2\) the next quotient deficiency is at least \(4\). When \(p=2,h=1\), the threshold \(p^h=2\) is consistent with the known deficiency-two hostile quotient.

This narrows the unresolved lift problem: below \(q p^h\), the quotient is forced to be exactly the two-root deficiency-one polynomial. It does not prove that this exceptional quotient cannot lift when \(2q\le\delta<q p^h\); the exact coefficient identities at the next q-multiple indices are still needed.
