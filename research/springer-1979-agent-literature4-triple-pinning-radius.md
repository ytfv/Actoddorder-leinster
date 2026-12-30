# Triple pinning, partial lifting and rational parametrization

Companion to [movable pinning witnesses](springer-1979-agent-literature4-movable-pinning-witnesses.md). The new useful reduction is that the pinning system may vary arbitrarily with the slope, without a relator-length penalty. An algebraic parametrization obstruction below explains why a single univariate rational-function word template cannot produce the desired upper bound. Neither result resolves the central estimate.

## 1. Universal three-letter pinning radius

In the finite algebraic compactness construction of the preceding note, the group relations are multiplication equations \(x_gx_h=x_{gh}\), together with \(x_1=1\). Thus all relators have length at most three in the variables, even if the selected finite subsystem depends on a distinguished element \(b\) or on the slope \(n\).

Let \(F\le H\) be free as before, \(P=\overline F*\langle t\rangle\), \(\pi_n(t)=\overline W_n\), and suppose \(\pi_n\) is onto some arithmetic overgroup \(\overline{\Gamma_T}\). Given ANY finite trace-pinning multiplication system obtained from the full Springer group as in the preceding note, choose ANY solution in \(\overline{\Gamma_T}\) with nonidentity distinguished entry, and lifts of the variables to \(P\) of maximum coefficient radius \(L\). Borel's word-map dominance gives at least one substituted nontrivial kernel relator. The normal-form estimate there now gives
\[
\ell_F(n)\ \le\ 6L.
\]
The factor six is absolute: neither the number of witnesses nor the number of multiplication equations occurs. In particular, one may vary \(b\), the finite pinning system and its rational solution with \(n\), as long as \(F,\mathcal S\) stay fixed and all variables have lifts of radius \(o(\log n)\). This is strictly weaker transport data than a single fixed pinning system with fixed arithmetic witnesses. The existence of such transport data is not proved.

## 2. Lifting a multiplication chunk

A more general formulation, independent of the way pinning was obtained: write \(B_{n,L}\subseteq\overline{\Gamma_T}\) for the evaluation of all reduced words in \(P\) with coefficient radius at most \(L\), allowing arbitrarily many syllables and arbitrary t-exponents.

Assume \(\ell_F(n)>6L\). If \(K\leq \overline{\Gamma_T}\) is any subgroup contained in \(B_{n,L}\), then \(K\) is free.

Indeed choose one short-radius lift \(s(k)\) of each \(k\in K\), and \(s(1)=1\). If two short lifts coincide under evaluation, their difference is a kernel word with reduced radius at most \(2L\), cyclically reduced radius at most \(4L\). If nontrivial, it gives a mixed relation (the factors each inject), contrary to \(\ell_F(n)>6L\). They therefore coincide already in \(P\). Similarly \(s(k)s(h)s(kh)^{-1}\) evaluates to identity and has reduced radius at most \(3L\), cyclically reduced radius at most \(6L\). It is trivial in \(P\). Thus \(s\) is a section homomorphism \(K\to P\); in particular it is injective. As \(P\) is free, so is \(K\).

Equivalently, finding any nonfree subgroup entirely covered by these short-radius words gives \(\ell_F(n)\le6L\). Finite multiplication chunks with a trace-pinned variable in §1 provide a finite substitute for covering a whole nonfree subgroup.

A sufficient transport mechanism would be bounded generation of such a \(K\) by fixed finitely many cyclic groups with all powers admitting short-radius lifts. For a given lift conjugate in \(P\) to a cyclically reduced mixed word, powers have bounded coefficient radius (after the same conjugation and boundary reduction); thus finding suitable short mixed lifts and a **uniform bound on the number of such cyclic factors** would suffice. Ordinary bounded generation of an arithmetic overgroup does not guarantee these particular short lifts.

## 3. Univariate rational-function template obstruction

For a rational number \(x=a/b\) in lowest terms let \(h(x)=\max(|a|,|b|)\). If \(R(z)=P(z)/Q(z)\in\mathbb Q(z)\) is nonconstant, choose coprime integer polynomials \(P,Q\). A polynomial Bezout identity yields \(A,B\in\mathbb Z[z]\) and a nonzero integer \(d\) with \(AP+BQ=d\). Hence \(\gcd(P(n),Q(n))\) divides \(|d|\) for every integer n where the fraction is defined. As \(\max(|P(n)|,|Q(n)|)\gg n^e\) for \(n\to+\infty\), \(e=\max(\deg P,\deg Q)\ge1\), it follows that
\[
h(R(n))\gg_R n^e.
\]

Consequently suppose one proposes a **fixed finite word template** for each witness lift, with coefficient matrices \(f_i(z)\in\mathrm{SL}_2(\mathbb Q(z))\), t-powers \(k_i(z)\in\mathbb Q(z)\), and infinitely many positive integer specializations \(n\) for which:

* the \(f_i(n)\) belong to the fixed \(F\) and have \(\mathcal S\)-word lengths \(o(\log n)\);
* all t-powers \(k_i(n)\) are integers.

Every rational entry of \(f_i(n)\) has height bounded by the cleared-matrix height \(M(f_i(n))\le(2K_0)^{|f_i(n)|_\mathcal S}=n^{o(1)}\). The lower bound above forces every entry-function to be constant. Furthermore every \(k_i(z)\) is a polynomial in \(z\): divide to get \(k_i(z)=P_i(z)+r_i(z)\), \(\deg(\mathrm{num}\,r_i)<\deg(\mathrm{den}\,r_i)\). A fixed integer \(d_i>0\) clears the rational coefficients of \(P_i\), so \(P_i(n)\in d_i^{-1}\mathbb Z\); on an unbounded sequence where \(k_i(n)\in\mathbb Z\), the remainder tending zero must vanish once its absolute value is \(<1/d_i\). If a nonzero proper fraction had infinitely many zeros this would be impossible. Thus \(r_i=0\).

Such a template would already give fixed coefficient bounds and integer polynomial exponents. If it solved the pinning equations with nonidentity distinguished variable for arbitrarily large \(n\), it would directly contradict NIU through §1. This shows in particular why searching purely for rational-function-in-slope expressions with sublog coefficient heights is not a wider class of candidates than fixed coefficient templates. It does **not** rule out multi-parameter Diophantine constructions with independently varying parameters, non-rational sequences of coefficients, or growing word shapes.

## 4. Literature audit and exact missing step

* Vaserstein, [*Polynomial parametrization for the solutions of Diophantine equations and arithmetic groups*, Annals 171 (2010), 979–1009, Theorem 1](https://annals.math.princeton.edu/2010/171-2/p07), gives a multivariate integer polynomial parametrization of the ordinary matrix group \(\mathrm{SL}_2(\mathbb Z)\) (46 parameters). It parametrizes matrix entries, not short-radius words in a specified fixed free subgroup and one prescribed parabolic.
* [*On the bounded generation of arithmetic SL2*, arXiv:1810.12972](https://arxiv.org/abs/1810.12972) and the Morgan–Rapinchuk–Sury result it recalls concern the number of elementary matrices over S-integer rings, allowing unrestricted ring parameters. This is not a bound on the coefficient radius of integer powers of a prescribed single root shear and fixed-F words.
* Sela's [*Diophantine geometry over groups I*, Publ. Math. IHÉS 93 (2001)](https://numdam.org/articles/10.1007/s10240-001-8188-y/) classifies free-group equation solutions and describes shortening; related free-product or acylindrically hyperbolic shortening theorems concern actions on appropriate hyperbolic spaces. The moving arithmetic markings converge locally to a free product but do not supply globally hyperbolic spaces or a uniform solution-scale shortening statement, and their ordinary lengths count all powers and syllables rather than the coefficient-radius functional.

No published theorem was identified producing the movable-witness upper estimate from the full Springer hypotheses. The multiplication-triple formulation removes the need to hold the finite pinning system fixed; the remaining task is still to exhibit actual arithmetic solutions whose complete multiplication chunks lift with sublogarithmic radius.
