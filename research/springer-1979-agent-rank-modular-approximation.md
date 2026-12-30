# Symmetric-power rank approximation via finite-field projective evaluation

**Scope.** A fixed rational embedding of a finitely generated group into \(\mathrm{SL}_2(\mathbb Q)\) permits a new rank estimate for every fixed matrix over its rational group algebra. For a free group the estimate is sharp and gives an exact asymptotic rank theorem; in particular a nonzero scalar group-ring operator has normalized rank tending to one. This strengthens the finite-convolution interpolation argument in `springer-1979-agent-character-amalgam-rank.md`. It is not a proof of the existence of a nonidentity unipotent in the hypothetical Springer image.

## 1. Finite-field evaluation and regular blocks

Let \(F\leq\mathrm{SL}_2(\mathbb Q)\) be finitely generated and \(M\in\operatorname{Mat}_{v\times u}(\mathbb Q[F])\) be fixed, with finite support. Write \(\rho_n=\operatorname{Sym}^n\) on the rational homogeneous-polynomial model. The natural 2-dimensional module and its dual are isomorphic via the determinant pairing, so this model gives the same ranks as the standard symmetric power in characteristic zero. Clear the finitely many coefficient denominators in \(M\) by a fixed nonzero rational multiplier, harmless for its ranks.

Fix an odd prime \(p\) outside the denominators of the chosen generators and of the coefficients, and let \(G_p\leq\mathrm{SL}_2(\mathbb F_p)\) be the reduction image. For even \(n\) it suffices to work with \(\bar G_p\leq\mathrm{PSL}_2(\mathbb F_p)\), with group-ring coefficients combined after projective reduction. More generally put \(Z_p=G_p\cap\{\pm I\}\) and let \(\epsilon_n:Z_p\to\{\pm1\}\) send \(-I\) to \((-1)^n\) when present. Denote the integral signed-permutation module \(\operatorname{Ind}_{Z_p}^{G_p}\epsilon_n\) by \(W_{p,n}\); its dimension is \(s_p=|G_p/Z_p|\). The parity of \(n\) determines this module.

Take any \(q=p^r\). In \(\mathbb F_q[X,Y]\), the homogeneous polynomial
\[
D_q=X^qY-XY^q
\]
of degree \(q+1\) is invariant under determinant-one matrices over \(\mathbb F_q\). Its linear factors (up to scalar) correspond exactly to the \(q+1\) projective lines over \(\mathbb F_q\). Let \(V_n\) be the polynomials homogeneous of degree \(n\) with action \(f(x)\mapsto f(g^{-1}x)\). For \(n\ge q\) the quotient
\[
 V_n/D_q V_{n-q-1}
\]
(with negative degrees interpreted as zero) is identified by evaluation with the direct sum of the one-dimensional homogeneous-value fibers at every point of \(\mathbb P^1(\mathbb F_q)\). Indeed evaluation kernel is exactly divisibility by \(D_q\), and surjectivity follows by choosing, for each point \(\ell\), the product of the \(q\) linear forms vanishing at all other lines and multiplying by a linear form nonzero at \(\ell\) to reach degree \(n\). The action on homogeneous-value fibers includes the usual nonzero scalar weights from changing line representatives.

Every point whose projective stabilizer in \(\bar G_p\) is trivial gives an orbit of size \(s_p\); its sum of value fibers is equivariantly isomorphic to \(W_{p,n}\otimes\mathbb F_q\), since it is induced from the central stabilizer \(Z_p\), acting by \(\epsilon_n\). This assertion does not require the weighted fibers to be literally permutation matrices before choice of induced bases. Every nonidentity projective Möbius transformation defined over \(\mathbb F_p\) has at most two fixed lines, all rational over \(\mathbb F_{p^2}\). In particular for \(r\) odd the exceptional points belong to \(\mathbb P^1(\mathbb F_p)\), so at most \(p+1\) points are exceptional; for general \(r\), at most \(p^2+1\).

The \(D_q\)-power filtration is stable under \(M\). At each step its quotient is the preceding evaluation module in degree \(n-j(q+1)\). Since \(q+1\) is even, the central parity never changes. For a filtration-compatible linear map between filtered direct sums, its rank is at least the sum of the ranks of its associated-graded maps (apply the filtration to the image, or choose independent output vectors by their first nonzero graded component). Thus if \(r_{p,n}\) denotes rank of the reduction of \(M\) acting on \(W_{p,n}^{u}\to W_{p,n}^{v}\), each full block contributes at least
\[
 \frac{q+1-(p^2+1)}{s_p}\; r_{p,n}
\]
to rank, with \(p+1\) replacing \(p^2+1\) for odd \(r\). The final residual block has dimension less than \(q+1\). Reduction modulo \(p\) cannot increase rank of an integral characteristic-zero matrix. Taking \(n\to\infty\) first with fixed \(p,q\), then \(q\to\infty\), proves, separately for each parity,
\[
 \liminf_n\frac{\operatorname{rank}_{\mathbb Q}M(\rho_n)}{n+1}
 \ \ge\ \frac{r_{p,n}}{s_p}.
 \tag{1}
\]
Here the right-hand side is independent of \(n\) within the fixed parity. The estimate uses absolutely free finite projective orbits, not the finite-convolution/Følner-set bound.

## 2. Changing characteristic and von Neumann rank

In this section assume \(F\cap\{\pm I\}=\{I\}\); e.g. an actual free subgroup. One can instead apply the even-degree statement to its projective image in general. Any fixed nonidentity rational element of \(F\) reduces to neither \(I\) nor \(-I\) for all sufficiently large good primes. On the signed regular module above, normalized trace is zero for every noncentral element, one for \(I\) and \(\epsilon_n(-I)\) for \(-I\). Consequently each fixed polynomial spectral moment of \(M_{p,n}^{*}M_{p,n}\) on the complexification of \(W_{p,n}\), normalized by \(s_p\), equals for all sufficiently large \(p\) its counterpart on \(\ell^2(F)^u\). Here \(M_{p,n}\) is the characteristic-zero integer matrix obtained by the signed permutation representation of the finite quotient; use the ordinary transpose for real coefficients. The finite supports of fixed powers of \(M^*M\) justify eventual agreement term by term. All operator norms are uniformly bounded by the sum of the norms of the fixed coefficient blocks, since the signed permutation matrices are unitary.

The spectral measures therefore converge weakly on a common compact interval, by polynomial approximation of continuous functions. The limiting atom at zero is the group von Neumann dimension of the kernel of \(M:\ell^2(F)^u\to\ell^2(F)^v\). Portmanteau for the closed set \(\{0\}\) bounds the limsup of the finite normalized kernel dimensions by the limiting mass at zero. In particular
\[
 \liminf_{p\to\infty}\frac{\operatorname{rank}_{\mathbb C}M_{p,n}}{s_p}
 \ \ge\ \operatorname{rk}_{\mathcal N(F)}M,
 \tag{2}
\]
for either parity (the groups of finite images need not be nested; fixed words eventually separate). This only needs weak convergence and does not assume a modular Lück approximation theorem.

Here reduction modulo the changing prime is controlled directly. For a maximal-rank square minor \(B\) of the integer matrix \(M_{p,n}\), of size \(a\), suppose its rank mod \(p\) is \(a-k\). Smith normal form, or integer elementary divisors over \(\mathbb Z_{(p)}\), gives
\[
p^k\mid \det B,\qquad 1\le|\det B|\le C^a
\]
by Hadamard, with \(C\ge1\) independent of \(p\) (each block row of \(M_{p,n}\) has bounded Euclidean norm). Thus the rank loss from characteristic zero to characteristic \(p\) is at most \(a\log C/\log p=O(u s_p/\log p)\). This controls the very issue that finite-group rank over \(\mathbb C\) could differ substantially from rank over fixed characteristic; as \(p\to\infty\) the normalized discrepancy is zero.

Combining (1) and (2), taking the sequential limits just described, proves

**Rank approximation theorem.** For every fixed rational group-ring matrix \(M\) on an embedded \(F\le\mathrm{SL}_2(\mathbb Q)\) without \(-I\),
\[
 \boxed{\displaystyle
 \liminf_{n\to\infty}
 \frac{\operatorname{rank}_{\mathbb Q}M(\operatorname{Sym}^{n})}{n+1}
 \ge \operatorname{rk}_{\mathcal N(F)}M.}
\]
For a subgroup with center \(\{\pm I\}\), use even \(n\) and the group-ring matrix after passing to the projective quotient; the same proof applies there (choose arbitrary lifts at good primes). No NIU assumption, local density, or finite quotient of the entire ambient Springer group is required. Only the finitely generated subgroup containing the support is reduced; this is why it is compatible with absence of finite quotients for the full group.

The proof extends to a fixed number field of coefficients: scale to algebraic integers and reduce at any prime ideal above a good rational \(p\). In the minor argument, local elementary divisors show the norm of the nonzero determinant is divisible by \((\mathrm{N}\mathfrak p)^k\); Hadamard applied at all number-field embeddings bounds its absolute norm by \(C^{[K:\mathbb Q]a}\). Thus normalized loss still tends to zero. Enlarge \(q\) to powers containing the residue field. The trace moment argument uses the chosen complex embedding and its adjoint of the fixed coefficients (it is applied before reduction).

## 3. Exact free-group ranks

For a free group \(F\), the rational group algebra is a Sylvester domain and its universal division ring equals the Linnell division closure in the algebra of affiliated operators. See Jaikin–Zapirain, *Free groups are L²-subgroup rigid*, §2.5 (open preprint https://arxiv.org/html/2403.09515v2; JEMS publication https://ems.press/journals/jems/articles/14300159), and Linnell, *Division Rings and Group von Neumann Algebras*, Forum Math. 5 (1993), 561–576. The Sylvester-domain property means the division-ring rank of a finite matrix is its **inner rank**—the minimum integer \(a\) for a factorization over the original group algebra as a matrix of width \(a\) times one of height \(a\). This is the standard rank-preserving embedding of the Sylvester domain into its universal division ring (Cohn, *Free Ideal Rings and Localization in General Rings*, Chapter 7, §7.5). The division-ring rank equals the group von Neumann rank.

Thus if the rank is \(a\), a factorization over the rational group algebra gives \(\operatorname{rank}M(\rho_n)\le a(n+1)\) for every \(n\). Together with the theorem:
\[
 \boxed{\displaystyle \lim_{n\to\infty}\frac{\operatorname{rank}M(\rho_n)}{n+1}
 =\operatorname{rk}_{\mathcal N(F)} M=\operatorname{irk}_{\mathbb Q[F]}M\in\mathbb Z.}
\]
In particular for a nonzero scalar group-ring element this limit is \(1\), because a nonzero element of the Linnell division ring is invertible as an affiliated operator and has zero \(\ell^2\)-kernel.

For a scalar with arbitrary fixed complex coefficients, choose a finitely generated \(\mathbb Q\)-algebra generated by those coefficients and the inverse of one nonzero coefficient, and specialize at a maximal ideal. Its residue field is a number field and the chosen coefficient stays nonzero. For every \(n\), rank over the original coefficient field is at least rank after this single specialization, since each nonzero specialized minor was nonzero before specialization. The number-field version of the theorem then gives limit \(1\) also for these complex scalar coefficients. This specialization is not a claim that a prescribed arbitrary matrix keeps its original inner rank.

## 4. Exact Fox restriction rank from compressed rank

Let \(A\) be a finitely generated free group rationally embedded in \(\mathrm{SL}_2(\mathbb Q)\) without central torsion, and let \(F_0\le A\) be a fixed finitely generated free subgroup. Let \(R\) be its Fox restriction matrix in chosen free bases, as in the earlier note, and put
\[
 m=\min\{\operatorname{rk}(C):F_0\le C\le A\}.
\]
Jaikin–Zapirain's Theorem 1.1 and Corollaries 1.2, 1.5 in the cited JEMS paper show that \(A\) is \(L^2\)-subgroup rigid, that compressed subgroups are \(L^2\)-independent, and that the \(L^2\)-closure \(C\) of \(F_0\) is a maximal containing subgroup of minimal rank \(m\). In the rational group algebra, the induced augmentation ideal of \(C\), modulo that of \(F_0\), is precisely the division-ring torsion submodule of the larger augmentation-ideal quotient. Consequently the division-ring spans of these two induced ideals in the division-ring scalar extension of \(I_{\mathbb Q[A]}\) coincide. The former span has dimension \(m\) by compressed \(L^2\)-independence.

Using the free left augmentation basis \(x_j-1\) for \(A\), the rows of the Fox restriction matrix are the coordinates of \(w_i-1=\sum_j(\partial w_i/\partial x_j)(x_j-1)\) for a free basis of \(F_0\). Its division-ring row rank (equivalently its usual matrix rank over the division ring) is precisely the dimension of the preceding span. Therefore its von Neumann rank is \(m\). The approximation theorem gives the lower bound; independently, Fox chain rule through an overgroup of rank \(m\) gives \(\operatorname{rank}R(\rho_n)\le m(n+1)\) for every \(n\). Thus
\[
 \lim_{n\to\infty}\frac{\operatorname{rank}R(\rho_n)}{n+1}=m.
\]
For adjoint module \(\mathrm{Ad}(\operatorname{Sym}^{d-1})=\bigoplus_{j=1}^{d-1}\operatorname{Sym}^{2j}\), summing and discarding a fixed initial segment gives
\[
 \lim_{d\to\infty}\frac{\operatorname{rank}R(\mathrm{Ad}(\operatorname{Sym}^{d-1}))}{d^2-1}=m.
\]

This is an exact replacement for the earlier triangular-minor/full-rank condition. For a *fixed* finitely generated free amalgam \(A*_E B\), core \(F_0\le A\), \(e=\operatorname{rk}E, b=\operatorname{rk}B\), previous dimension argument implies genuine core-character variation in all sufficiently large dimensions if \(m>e\), or if \(m+b>e+1\) and restriction on \(H^1(B,\mathrm{Ad})\) to \(E\) is injective. The new theorem computes the controlling rank asymptotic even for compressed cores not free factors.

**Remaining uniformity gap.** Full Springer supplies for each fixed degree a sufficiently large finite stage pinning the core; this stage can depend on the degree. Neither the exact compressed rank nor the asymptotic theorem forces either strict rank inequality for the actual degree-dependent free amalgams. Edge generator counts can grow, and the proof fixes the group-ring matrix before taking \(n\to\infty\); it does not give an estimate uniform in changing presentations. No inference that abstract group-ring injectivity guarantees analytic injectivity is used: arbitrary free-ideal embeddings can increase module rank. The Fox argument expressly uses the separate \(L^2\)-subgroup rigidity result.

## 5. An explicit rate for a fixed injective rational operator

The lower-bound argument also yields a crude effective rate for rational coefficients when \(M\) is injective on \(\ell^2(F)^u\) (in particular a fixed nonzero scalar in a free group). Scale once to integer coefficients. Write \(T_p=M_{p,n}^{*}M_{p,n}\) for the finite integer self-adjoint matrix and \(T=M^*M\) on \(\ell^2(F)^u\). Choose a fixed \(C>1\) larger than the common spectral bound. The product of all nonzero eigenvalues of \(T_p\) is a nonzero integer (up to sign, the first nonzero coefficient of its characteristic polynomial), so at least one. Thus, with the normalized spectral measure of total mass \(u\), the number of eigenvalues in \((0,\eta)\) divided by \(s_p\) is \(O(1/|\log\eta|)\), uniformly for \(0<\eta<1/2\): splitting the product into small and other eigenvalues and using \(\log\lambda\le\log C\) gives this directly. Weak convergence gives the same bound for the limiting measure on the open interval \((0,\eta)\). Injectivity says its mass at zero is zero, so
\[
 \int(1-x/C)^k\,d\mu_T(x)=O(1/\log k)
\]
by splitting at \(k^{-1/2}\).

For fixed rational generators, integer numerator and denominator heights of words of length \(L\) are bounded exponentially in \(L\), by multiplying matrices with a common generator denominator. Consequently all noncentral words of length \(O(\log p)\) (with a suitable positive constant) reduce to neither \(I\) nor \(-I\): a nonzero entry of the numerator difference from \(\pm I\) is smaller in absolute value than \(p\). Powers of \(M^*M\) have support length at most a fixed constant times degree. Hence moments agree exactly through \(k\ge c\log p\) for some fixed \(c>0\). Since \((1-T_p/C)^k\) is positive and equals identity on the kernel, its normalized trace bounds the normalized kernel dimension by \(O(1/\log\log p)\). The additional characteristic-change loss \(O(1/\log p)\) was proved above.

For each large \(n\), choose a good odd prime \(p\asymp n^{1/5}\) (Bertrand, ignoring finitely many bad primes), take \(q=p^3\), and use the filtration. Free projective orbit fraction is at least \(1-(p+1)/(q+1)\); residual degree contributes at most \(O(q/n)\) normalized loss. Thus
\[
u-\frac{\operatorname{rank}M(\operatorname{Sym}^n)}{n+1}
=O_M(1/\log\log n)
\]
for fixed \(M\) injective on the regular Hilbert module. Constants depend on the rational generators, matrix coefficients and lengths, so they do not resolve the above varying-stage issue. No general assertion of bounded kernel dimension is made.
