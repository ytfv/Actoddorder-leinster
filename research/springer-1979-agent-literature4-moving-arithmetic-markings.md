# Fixed alphabet, moving arithmetic marking: a countermodel to the arithmeticity-only route

This is a companion to [short alternation](springer-1979-short-alternation.md), not a solution to Springer 19.79. It gives an existence example in which the enlarged groups are literally the **same arithmetic group for every integer slope**, yet the coefficient length stays logarithmic. Full Springer uniqueness and no-finite-quotient assumptions are indispensable; our example does not have them.

## Proposition

There exist a finite nonempty prime set \(T\), a finite-rank free subgroup \(F\leq \mathrm{SL}_2(\mathbb Q)\), and a finite symmetric generating set \(\mathcal S\) such that:

1. \(F\) is real dense and has no nonidentity unipotent.
2. With \(R_T=\mathbb Z[1/p:p\in T]\), \(\Gamma_T=\mathrm{SL}_2(R_T)\), and \(W_n=V(n)U(1)V(-n)\) as in the short-alternation note, \(\langle F,W_n\rangle=\Gamma_T\) for **every** integer \(n\).
3. \(\ell_F(n)\asymp_{\mathcal S}\log n\) as \(n\to+\infty\).

The proof uses the repository's already audited Wang arithmeticity input and the usual strong approximation theorem. No additional conjecture is assumed.

### Constructing the fixed group

Fix a prime \(p\). In \(\mathbb P^1(\mathbb Q_p)\), choose four mutually disjoint nonempty clopen balls \(A_e^\pm,A_h^\pm\), leaving a nonempty open ball \(B\) disjoint from all four. For each pair of balls there is a matrix in \(\mathrm{SL}_2(\mathbb Q_p)\) sending the complement of its minus ball into its plus ball, and its inverse sending the complement of its plus ball into its minus ball. Indeed choose two distinct points in the designated balls, conjugate \(\operatorname{diag}(p^k,p^{-k})\) to have the prescribed attracting and repelling points, and choose \(k\) sufficiently large. Conjugacy can be taken in \(\mathrm{GL}_2(\mathbb Q_p)\); the resulting matrix still has determinant one. The requirements are open conditions on the local matrix (the complements are compact and the target balls open).

Choose rational matrices \(e,h\) satisfying these local conditions simultaneously with real trace \(0<\operatorname{tr}(e)<1\) and \(\operatorname{tr}(h)>2\). Weak approximation suffices: the open dense chart \(a\ne0\) of \(\mathrm{SL}_2\) is parametrized by \((a,b,c)\mapsto \bigl(\begin{smallmatrix}a&b\\c&(1+bc)/a\end{smallmatrix}\bigr)\), so simultaneous real and finitely many p-adic open requirements reduce to weak approximation in \(\mathbb Q\). The real-density proof in short alternation §2 applies to these two elements (the irrational elliptic angle yields a compact circle; its conjugate by the hyperbolic matrix generates the real Lie algebra).

Put \(F_0=\langle e,h\rangle\). The p-adic ping-pong rules imply that every nonempty reduced word sends a point chosen in \(B\) into one of the four domains. It follows that \(F_0\) is free and p-adically discrete. The latter assertion follows because the inverse image of \(B\) under the continuous orbit map of this point is an identity neighborhood meeting \(F_0\) only in the identity.

Let \(T_0\) contain \(p\), all primes in denominators of the entries of \(e,h\), and the finitely many exceptions needed for strong approximation. Thus \(F_0\) maps densely into \(\prod_{q\notin T_0}\mathrm{SL}_2(\mathbb Z_q)\); see [Rapinchuk, *On strong approximation for algebraic groups*, Theorem 3.1](https://arxiv.org/pdf/1207.4425).

For each \(q\in T_0\setminus\{p\}\) choose one more rational matrix \(g_q\) with \(q\)-adically nonintegral trace. At \(p\), insist that it and its inverse satisfy ping-pong on a fresh pair of clopen balls inside \(B\), disjoint from all other pairs. There are enough disjoint balls for this finite collection and one can leave a nonempty residual ball. The local condition on trace is open and nonempty (use \(\operatorname{diag}(q,q^{-1})\)); weak approximation again gives such \(g_q\).

Let \(F=\langle e,h,g_q:q\in T_0\setminus\{p\}\rangle\). The common p-adic ping-pong argument with the residual ball shows \(F\) is free and p-adically discrete. In particular \(F\) is NIU: a nontrivial rational unipotent \(u=1+N\) has \(u^{p^k}=1+p^kN\to1\) p-adically, contradicting discreteness. No classification of p-adic matrices is needed. The group remains real dense.

Let \(T\) be precisely the denominator support of these finitely many generators. It contains \(T_0\): at every \(q\in T_0\setminus\{p\}\), the nonintegral trace of \(g_q\) forces a denominator; at \(p\), the infinite discrete subgroup cannot lie in the compact group \(\mathrm{SL}_2(\mathbb Z_p)\). The group is unbounded at every \(q\in T\). At \(p\) this follows from discreteness and infinitude; at the other old primes from the nonintegral trace and its powers. At a new prime in \(T\setminus T_0\), it follows from the dense old compact subgroup and an added matrix outside it: if \(a\notin K_q=\mathrm{SL}_2(\mathbb Z_q)\), Cartan decomposition writes \(a=k_1\operatorname{diag}(q^m,q^{-m})k_2\) with \(m\ne0\), so any closed group containing \(K_q,a\) is unbounded. At primes outside \(T\) all generators are integral.

### Arithmetic overgroup, uniformly in the slope

For every integer \(n\), \(L_n=\langle F,W_n\rangle\) is real dense, lies in \(\Gamma_T\), contains a nonidentity unipotent and is unbounded precisely at \(T\). Apply [Wang, Theorem 1.2](https://hexagonmath.org/2612.02352v1), independently replayed in the [repository's Lean CI](https://github.com/ytfv/Actoddorder-leinster/actions/runs/52698324153). It shows that \(L_n\) contains a rational conjugate of a principal congruence subgroup over \(R_T\). After clearing the entries' denominators in that conjugation and its inverse, \(L_n\) contains a principal congruence subgroup of \(\Gamma_T\). But \(F_0\) surjects onto each congruence quotient of \(\Gamma_T\) by its dense closure outside \(T\), since \(T\supseteq T_0\). Thus \(L_n=\Gamma_T\). This is precisely the exact-generation argument in short alternation §2, now with the explicit NIU class of possible \(F\) constructed independently of the slope.

Finally short alternation's word-length dichotomy gives logarithmic growth for this fixed \(F,\mathcal S\). \(\square\)

## Marked-group and finite presentation implication

Work projectively to remove the sign issue. For each \(n\) the canonical epimorphism
\[
\pi_n:\overline F*\langle t\rangle\longrightarrow\overline{\Gamma_T},
\qquad t\mapsto\overline{W_n}
\]
is injective on each factor. For every fixed integer \(D\), once \(n\) is large enough, its kernel contains no nonidentity cyclically reduced word whose \(\overline F\)-syllables have \(\mathcal S\)-length at most \(D\). A projective relation would lift to a sign \(\pm I\) and squaring an alternating relation in the negative-sign case does not increase the maximum coefficient length. The height estimate of short alternation Theorem 1 (or 1b) then rules it out. In fact there is no restriction on the number of syllables or the integer exponents of \(t\). The claim for bounded ordinary-length words follows by cyclic reduction in the free product, allowing \(2D\) as coefficient radius to absorb the possible merging of endpoint coefficients.

Consequently the SAME arithmetic group with moving marking \((\mathcal S,\overline{W_n})\) converges in the space of marked groups to \(\overline F*\mathbb Z\), here a free group of rank one greater than the rank of \(F\). In this example \(F\cap\{\pm I\}=1\). In particular **there cannot be a uniform bounded-radius relative presentation in these markings**, even if one allows unlimited coefficient-block count and unlimited \(t\)-powers: a nonempty relative relator must have coefficient radius \(\gg\log n\).

This observation separates finite presentation (even a uniform bound on the number of relators by elementary Tietze moves from a fixed finite presentation of an arithmetic group) from a bound on the coefficient radius in these moving markings. The latter is exactly what the short alternation target needs. Neither bounded elementary generation of an arithmetic overgroup nor representation rigidity of the overgroup alone provides it.

## Relevant literature and exact limits

* Akhmedov, [*The girth of groups satisfying Tits Alternative*](https://www.sciencedirect.com/science/article/pii/S0021869305001663) (J. Algebra 287, 275–282, 2005; bibliographic [MaRDI record](https://portal.mardi4nfdi.de/wiki/Item%3AQ556961)), and his [earlier girth paper](https://www.sciencedirect.com/science/article/pii/S0021869303003752) concern shortest **ordinary** relations with arbitrary finite generating sets. The girth alternative for linear groups gives unbounded girth in the non-virtually-solvable case, not a short relative relation for a prescribed marking.
* Avni–Gelander, [*Mixed identities in linear groups — effective version*, arXiv:2510.03492v2](https://arxiv.org/html/2510.03492v2), abstract and §1.2, bounds the word length of a **non-solution** to a mixed identity by logarithmic size of the input word, and gives a common non-solution to all bounded-total-length nontrivial mixed words with length linear in the bound. Variables range over the fixed finitely generated MIF group, not the external prescribed conjugate parabolic, and the direction of the inequality is opposite the required relation. Their super-approximation statement therefore does not provide sublog coefficients for an external parabolic.
* [Morgan–Rapinchuk–Sury's bounded generation theorem and subsequent work](https://pmc.ncbi.nlm.nih.gov/articles/PMC6754582/) bound the number of elementary matrices in products over S-integer rings. The elementary parameters are unrestricted, and the theorem does not express these elementary matrices by bounded coefficients in a specified free subgroup together with the moving parabolic. The proposition above shows precisely why the distinction matters.

No theorem was found proving the sublog criterion using full Springer uniqueness. The constructed fixed alphabet is a free group and therefore has abundant extra irreducibles and finite quotients; it is p-adically discrete and not an actual Springer image. The task still requires an implication from the actual H's representation hypotheses to coefficient control in some fixed F, rather than control of its enlarged arithmetic groups alone.
