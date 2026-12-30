# No weak containment in ordinary local representations: uniform real endpoint argument

**Status:** rigorous strengthening of the previous arithmetic-stage extension obstruction. Does not prove a spectral gap for the actual permutation representation; it rules out every ordinary continuous local/adelic representation model for it, even by weak containment.

Setup: finite nonempty or empty T of primes, \(\Gamma_T=\mathrm{SL}_2(\mathbb Z[1/T])\), \(L_T=\mathrm{SL}_2(\mathbb R)\times\prod_{p\in T}\mathrm{SL}_2(\mathbb Q_p)\). The full-Comm maximal primitive NIU action X=G/M of G=SL₂(Q), H⊂M finite-adelically dense, basepoint o=M. The fixed finitely generated ZD subgroup Λ₀⊂Λ⊂H∩SL₂(Z) has full congruence closure in K=∏_p SL₂(Z_p), as established in the previous arithmetic-stage note. Fix its finite symmetric generating set S₀. Λ₀ is nonamenable (ZD in SL₂). It is discrete in SL₂(R). Its modular images have uniform spectral gap by [Bourgain–Varjú, Expansion in SL_d(Z/qZ), q arbitrary](https://arxiv.org/abs/1006.3365). Denote the quasi-regular permutation representation on ℓ²(X) by π_X.

**Theorem.** For every finite T, \(\pi_X|_{\Gamma_T}\) is **not weakly contained in the restriction of any continuous unitary representation of \(L_T\)**. The same holds for continuous unitary representations of the full ordinary real–finite-adelic product. This includes arbitrary direct sums/families of such local representations.

The key missing ingredient from the earlier note was a uniform real-factor almost-invariance assertion, including complementary series approaching the trivial endpoint.

## 1. Complementary series: explicit norm-continuous endpoint model

Use the classical unitary dual classification of SL₂(R) (e.g. [Casselman, Representations of SL₂(R), §13](https://personal.math.ubc.ca/~cass/research/pdf/Irr.pdf)). The nontrivial non-tempered irreducible unitary representations are the even complementary series with parameter 0<s<1. Other nontrivial irreducibles are tempered. The s=0 even principal endpoint is tempered. We construct a single Hilbert space model for the complementary family including its reducible s=1 endpoint.

Let kθ be rotation by θ and a_t=diag(e^t,e^{-t}). In the compact picture take functions of θ modulo π, with \(e_n(\theta)=e^{2in\theta}\), \(n\in\mathbb Z\). The action has formula
\[
(\pi_s(g)f)(\theta)=\|g^{-1}u_\theta\|^{-(1+s)} f(\arg(g^{-1}u_\theta)),\qquad u_\theta=(\cos\theta,\sin\theta).
\]
For 0<s<1 its invariant Hilbert norm has orthogonal Fourier basis, with \(w_n=\|e_n\|_s^2>0\) normalized by w₀=1 and
\[
\frac{w_{n+1}}{w_n}=\frac{n+(1-s)/2}{n+(1+s)/2}.
\]
This follows either from the standard intertwining norms (Casselman §13) or directly from skew-adjointness of the following generator. Differentiate at t=0: the angle derivative is \(\sin(2\theta)\) and the norm multiplier derivative is \((1+s)\cos(2\theta)\). Thus the infinitesimal a_t action is
\[
A_s f=(1+s)\cos(2\theta)f+\sin(2\theta)f',
\]
raising e_n with coefficient \(n+(1+s)/2\) and lowering with coefficient \((1+s)/2-n\). In the normalized basis \(u_n=e_n/\sqrt{w_n}\) identify every Hilbert space with \(\ell^2(\mathbb Z)\). We obtain the skew tridiagonal operator
\[
A_su_n=c_n(s)u_{n+1}-c_{n-1}(s)u_{n-1},\qquad
c_n(s)=\frac{\operatorname{sgn}(2n+1)}{2}\sqrt{(2n+1)^2-s^2}.
\]
The rotation action in this basis is independent of s: \(k_\theta u_n=e^{-2in\theta}u_n\).

At s=1 the same formula gives c₀=c₋₁=0, thus three invariant chains: n=0 trivial, n≥1 positive discrete series D₂⁺, n≤−1 negative discrete series D₂⁻. For explicit endpoint verification, conjugate SL₂(R) into SU(1,1) by
\[
C=\frac1{\sqrt2}\begin{pmatrix}1&i\\1&-i\end{pmatrix}.
\]
Then kθ maps to diag(e^{iθ},e^{-iθ}) and a_t to \(\begin{pmatrix}\cosh t&\sinh t\\\sinh t&\cosh t\end{pmatrix}\).
In the usual holomorphic Bergman model on the unit disk (normalized area norm), the action for \(g=\begin{pmatrix}a&b\\\bar b&\bar a\end{pmatrix}\) is
\[
f(z)\longmapsto (-\bar b z+a)^{-2}f\left(\frac{\bar a z-b}{-\bar b z+a}\right).
\]
It is unitary by the change of variables formula for disk automorphisms. The generator of a_t is \(2zf+(z^2-1)f'\). The orthonormal basis \(\sqrt n z^{n-1}\), n≥1, has raising coefficient \(\sqrt{n(n+1)}\), lowering coefficient \(-\sqrt{n(n-1)}\), and K weight e^{-2inθ}, exactly the positive endpoint chain. The conjugate Bergman model gives the negative chain. Both are tempered: the constant vector is cyclic (the generator connects all adjacent K-types, and K separates types), and its diagonal coefficient on a_t is \(\cosh^{-2}t\), square-integrable with Cartan Haar density proportional to \(\sinh(2t)\,dt\). This is the usual lowest/highest weight two discrete series. Thus \(\pi_1=1\oplus D_2^+\oplus D_2^-\) is the actual endpoint representation on the same \(\ell^2(\mathbb Z)\).

The norm estimate is now elementary. For s,r∈[0,1],
\[
\sup_n|c_n(s)-c_n(r)|\le \tfrac12\sqrt{|s^2-r^2|}.
\]
Consequently A_s−A_r extends to a bounded operator of norm at most \(\sqrt{|s^2-r^2|}\) (sum of two weighted shifts). The finite K-type span is a common core: each finite basis vector is analytic for the generators, since applying A_s repeatedly yields a support growing by at most one index at each step and a norm bound
\[
\|A_s^j u_n\|\le\prod_{k=1}^j 2(|n|+k+1),
\]
uniform in s. The analytic-vector criterion for skew-adjoint generators gives essential skew-adjointness on that common core; the endpoint generators are those of the explicit unitary representations just described. Bounded perturbation therefore identifies the skew-adjoint closures' difference with the bounded shift difference. The unitary Duhamel formula then gives
\[
\|\pi_s(a_t)-\pi_r(a_t)\|\le |t|\sqrt{|s^2-r^2|}.
\]
Since K-actions are identical and every g has K a_t K decomposition, for each fixed g we have **operator-norm continuity for the whole complementary family including endpoint**:
\[
\|\pi_s(g)-\pi_r(g)\|\le |t(g)|\sqrt{|s^2-r^2|}.
\]
This is stronger than mere convergence of K-finite matrix coefficients or Fell convergence, which alone would not control varying almost invariant vectors.

## 2. Uniform Λ₀-gap away from endpoint, with arbitrary compact twists

Let κ>0 be a spectral-gap constant for the regular representation of the nonamenable finitely generated discrete group Λ₀ with respect to S₀, expressed in the sum-of-squared-displacements norm. A tempered real representation restricts to a tempered Λ₀-representation because the local left regular representation restricted to a discrete subgroup is a multiple of its regular representation. Tensoring with **any** unitary Λ₀-representation preserves this weak containment by Fell absorption. Thus all tempered real types with arbitrary multiplicity/twist have the same gap κ.

For each fixed s<1, a finite tensor power of \(\pi_s\) is tempered. For completeness, on a_t the compact picture formula bounds any fixed K-finite coefficient by a constant times
\[
I_s(t)=\int_0^\pi
(e^{-2t}\cos^2\theta+e^{2t}\sin^2\theta)^{-(1+s)/2}\,d\theta.
\]
Near θ=0 (and similarly π), substitute y=e^{2t}θ to bound the integral by
\(C_s e^{-(1-s)t}\int_0^{O(e^{2t})}(1+y^2)^{-(1+s)/2}\,dy\);
the middle region has faster decay. Thus \(I_s(t)\le C_s(1+t)e^{-(1-s)t}\) for all fixed 0≤s<1. Normalized Fourier coefficient bounds differ only by fixed factors depending on K-types and s. With Cartan Haar density \(O(e^{2t})\), for n>1/(1−s) the n-fold tensor power has square-integrable matrix coefficients on a dense finite K-type tensor span. The Cowling–Haagerup–Howe criterion implies this tensor power is tempered (see [Almost L² matrix coefficients](https://doi.org/10.1515/crll.1988.387.97)). More explicitly apply the cyclic-vector criterion to each coefficient from that dense span and use density.

If τ is any unitary twist of Λ₀, the n-fold tensor power of \(\pi_s|_{\Lambda_0}\otimes\tau\) is tempered on Λ₀ by regular absorption. Hence the original twist has gap at least κ/n: an ε-almost invariant unit vector would yield an nε-almost invariant tensor power vector (telescoping the product). This lower bound depends on s but **not on τ**.

By the operator-norm continuity in §1, the gap persists with at least half its size for nearby parameters, uniformly under τ (tensoring with unitary operators does not alter the norm difference). A finite cover of the parameter interval [0,1−η] yields a uniform positive gap κ_η away from s=1 for all such twists. This argument uses no endpoint-uniform matrix coefficient estimate beyond our explicit generator calculation. It also avoids any additional closed-set unitary-dual topology issue.

## 3. Uniform real-factor almost invariance despite arbitrary compact p twist

**Proposition.** Let C be a compact second-countable group, and let Λ₀ act via its given real embedding and any fixed homomorphism into C. In any sequence of continuous unitary representations σ_i of SL₂(R)×C, any unit vectors v_i almost fixed by the finite diagonal generator set S₀ satisfy
\[
\|\sigma_i(g,1)v_i-v_i\|\longrightarrow 0\quad\text{for every fixed }g\in\mathrm{SL}_2(\mathbb R).
\]
Here representations and vectors may vary arbitrarily; no uniform bound on multiplicities or on compact types is assumed.

Proof. By Peter–Weyl, decompose into C-isotypic components \(V_\tau\otimes W_\tau\), where the real factor acts on the multiplicity space. Decompose those real representations over their irreducible real dual (SL₂(R) type I). All estimates below apply fiberwise with the C action as a unitary twist of Λ₀, and are integrated with uniform constants in τ. One can restrict to separable cyclic subspaces since the product is second countable.

For fixed η>0, split the vectors into real-trivial, bad (tempered + complementary s≤1−η), and near-endpoint complementary s>1−η parts. These are invariant under the diagonal Λ₀ action. By §2 the bad part's norm tends to zero, using the uniform gap κ_η and the sum-of-squared-displacements estimate integrated over the fibers.

On each near-endpoint fiber compare to the endpoint \(1\oplus D_2^+\oplus D_2^-\), keeping the identical compact multiplicity/twist. For each λ∈S₀, the difference in operator norm is at most \(C_\lambda\sqrt{2\eta}\) by §1. The endpoint action preserves the orthogonal projection Q to \(D_2^+\oplus D_2^-\), and on Q has uniform Λ₀-gap κ by temperedness and arbitrary-twist absorption. Hence on the integrated near-endpoint part v_i^{near},
\[
\|Qv_i^{near}\|\le \kappa^{-1}
\left(D_i+C_0\sqrt{2\eta}\|v_i^{near}\|\right),
\]
where \(D_i=(\sum_{\lambda\in S_0}\|\sigma_i(\lambda)v_i-v_i\|^2)^{1/2}\to0\) and \(C_0=(\sum_{\lambda\in S_0}t(\lambda_\infty)^2)^{1/2}\). This estimate holds by the triangle inequality for the endpoint defects, then the uniform endpoint gap; direct integration is valid because the endpoint identification uses the explicit common Fourier basis.

The complementary constant-line projection (1−Q) is fixed by the endpoint real factor. Its displacement under the actual real g is at most \(|t(g)|\sqrt{2\eta}\|v_i^{near}\|\) by §1. The Q part's displacement is at most twice its norm. The real-trivial part has zero displacement and bad part contributes at most twice its norm. Therefore
\[
\limsup_i\|\sigma_i(g,1)v_i-v_i\|
\le (|t(g)|+2C_0/\kappa)\sqrt{2\eta}.
\]
Let η→0. QED.

This proposition addresses **specific vectors** rather than merely saying that some almost invariant vectors exist in the real representation; that distinction is needed for coefficient approximation.

## 4. From the real-factor estimate to contradiction for local weak containment

Suppose \(\pi_X|_{\Gamma_T}\) were weakly contained in a direct sum/family of ordinary continuous unitary L_T-representations. By the positive-definite coefficient characterization of weak containment, there are continuous representations σ_i (amplify or sum as necessary) with unit vectors v_i such that their Γ_T-coefficients converge pointwise to the coefficient of δ_o:
\[
\langle\sigma_i(g)v_i,v_i\rangle\to\mathbf1_{M\cap\Gamma_T}(g).
\]
The group Γ_T is countable, so a sequence may be chosen by exhausting its finite sets. In particular all fixed h∈H∩Γ_T have displacement tending to zero; Λ₀⊂H∩Γ_T provides the finite generating test.

Restrict σ_i to the real factor times \(C=K_T=\prod_{p\in T}\mathrm{SL}_2(\mathbb Z_p)\). Λ₀ has its finite components in C. Apply §3: every fixed real-factor element almost fixes v_i.

For h∈H∩Γ_T, strip off its fixed real component using the triangle inequality. Its finite local projection h_p therefore almost fixes v_i. In particular the finite S₀ generators do so in K_T. Their image in K_T has full congruence closure; all continuous irreducibles of this compact profinite group have finite image and factor through a finite product of p-power congruence quotients. (Finite-dimensional continuous image has no small subgroups in U(d), so open kernel; Peter–Weyl then gives the assertion for all unitary compact representations.) Bourgain–Varjú uniform all-modulus expansion gives a uniform gap on the orthogonal complement of K_T-invariants, for precisely those finite S₀ projections. Thus v_i has distance tending to zero from the K_T-invariant space, implying uniform almost invariance under **all** k∈K_T, not merely the dense rational generators.

By finite-adelic density of H, its subgroup H∩Γ_T projects densely to \(\prod_{p\in T}\mathrm{SL}_2(\mathbb Q_p)\): for any desired nonempty open set there, take its product with outside-T integrality, an open finite-adelic set; a rational H element in it has denominators only in T. This proves the joint density needed here directly, not merely factorwise density.

For each p∈T, let d_p be diag(p,p⁻¹) in that factor and identity elsewhere. Choose one fixed \(h^{(p)}\in H\cap\Gamma_T\) whose finite component belongs to the nonempty open double coset K_T d_p K_T, by the preceding joint density. That finite component almost fixes v_i after stripping the real factor. Uniform K_T-almost invariance then gives almost invariance under d_p itself. The Cartan decomposition of each SL₂(Q_p) gives every local element as \(k_1D(p)^n k_2\). Thus K_T and these finitely many d_p generate the full finite-factor product; subadditivity of displacement gives almost invariance under every fixed element of that product.

Combining with real-factor almost invariance, every fixed g∈Γ_T now has coefficient tending to 1. But any nonidentity unipotent g∈Γ_T moves o since M is NIU, and the required δ_o coefficient is 0. Contradiction.

When T is empty omit the compact-factor step; §3 directly gives the contradiction for real restrictions.

The argument also works for a representation of the **full ordinary real × finite-adelic product** restricted to Γ_T. Take C=∏_p SL₂(Z_p), a compact second-countable profinite group, whose continuous irreducibles factor through finitely many finite congruence quotients; Bourgain–Varjú covers all of them uniformly. Outside T every rational element of Γ_T is integral. For h^{(p)} choose its desired inside-T double coset and outside-T integral components by the same finite-adelic density. Uniform C almost invariance and the same d_p give all fixed finite-adelic components of Γ_T. Thus the conclusion excludes ordinary continuous adelic representations, and consequently arbitrary families of ordinary finite-local-product representations (pull back via projections to those factors).

## 5. What this proves, and what it does not

This is a **weak containment** obstruction, strictly stronger than the earlier honest-extension theorem via Howe–Moore. It uses:

* Nonamenability of the fixed finitely generated rational integral Λ₀, not property T.
* Explicit operator-norm endpoint continuity of real complementary series, including the two tempered discrete series summands.
* Regular absorption for arbitrary compact twists, not an assumption that finite p-types are already fixed.
* Uniform all-modulus congruence expansion on compact p factors.
* Joint finite-adelic density of H with outside-T integrality explicitly used.

It excludes a candidate permutation representation arising as a coefficient limit of ordinary local or adelic reps. It does **not** establish that the actual exotic Schlichting-completion permutation representation is weakly contained in those local reps, nor does it prove a spectral gap for that representation intrinsically. Such a weak-containment or local approximation theorem would now be enough to close this geometric branch, but is not established here; the extra effective kernel from the previous note is precisely the unresolved obstruction.


## 6. Equivalent finite-test separation in the local operator norm

The proof yields an explicit qualitative finite-test assertion, stronger than just ruling out one coefficient limit. Fix g∈Γ_T and δ>0. Let F⊂H∩Γ_T be the fixed generators S₀ and one chosen h^(p) per p∈T from §4. There exists ε>0 such that for **every** continuous unitary representation σ of L_T (or ordinary full adelic product), every unit vector v with
\[
\max_{h\in F}\|\sigma(h)v-v\|<\varepsilon
\]
satisfies \(\|\sigma(g)v-v\|<\delta\). Otherwise take a counterexample sequence with defects→0; the uniform real-factor proposition, compact uniform gap and fixed Cartan words give a contradiction. Thus the same finite F works for every target g, with ε depending on g and δ.

Equivalently, writing \(B_h=(\sigma(h)-I)^*(\sigma(h)-I)\), the universal ordinary-local operator inequality
\[
 B_g\ \le\ \delta^2 I+\frac{4}{\varepsilon^2}\sum_{h\in F}B_h
\]
holds (if the defect hypothesis fails, the norm-squared displacement is at most 4 times the vector norm squared; otherwise use δ²). For any nonidentity root g and δ<√2 this separates the actual permutation representation on δ_o, since all h∈F fix it but its displacement under g equals √2.

The finite test is a useful concrete separation of representation classes, not an inequality proved in the full discrete group C*-norm of Γ_T. In fact the hypothetical residual permutation representation is exactly a witness to failure of that inequality in the full discrete norm.

## 7. Unconditional rational countermodel to universal ordinary-adelic weak density

The endpoint proof uses only a subgroup P≤Γ_T fixing the cyclic vector, containing a finitely generated integral congruence-dense nonamenable Λ₀, and with dense projection into the compactly generated finite local factors at T (to choose the requisite d_p-double-coset elements). It does **not** use primitivity or real density of P for that conclusion. This makes it possible to construct a concrete reductive-rank-two countermodel unrelated to the unknown Springer subgroup.

**Claim.** There exists a finitely generated proper NIU free subgroup P≤Γ_{p}=SL₂(Z[1/p]) such that P contains a finitely generated integral subgroup Λ₀ whose congruence closure is all K=∏SL₂(Z_q), and P projects densely into SL₂(Q_p). In particular \(\ell^2(\mathrm{SL}_2(\mathbb Q)/P)\) is not weakly contained in restrictions of any ordinary continuous real–adelic representations. Thus universal ordinary-adelic weak density for the whole discrete rational group is **false**, not a viable blanket theorem for the remaining Springer step.

### A. Build a congruence-dense integral Schottky subgroup

We use classical projective ping-pong with finitely many pairwise disjoint closed intervals I_i⁺,I_i⁻ on the rational real projective circle, leaving an unused open interval. A family of loxodromics satisfying maps of complements of one repelling interval strictly into the attracting interval, and vice versa for inverses, generates a discrete free group with all nonidentity projective elements loxodromic. Indeed reduced words move a basepoint outside the intervals into one of them (identity isolated, freeness); a cyclically reduced word and its inverse have disjoint trapping intervals, providing two distinct fixed real projective points, hence no repeated-eigenvalue unipotents. Every nontrivial word conjugates to a cyclically reduced one.

First construct any nonabelian integral Schottky F by choosing four disjoint real endpoint neighborhoods and strong integral hyperbolics therein. Hyperbolics with endpoints in any two prescribed disjoint open intervals, even in a prescribed principal congruence subgroup Γ₀(m), are obtained as follows. Choose distinct rational v,w in the two intervals, and integral nonidentity unipotents \(u_v=I+N_v\), \(u_w=I+N_w\) fixing them (conjugate an elementary matrix by integral SL₂ element whose primitive first-column vector represents the line). Their kernel/image lines are v,w. For large positive k the product
\[
a_k=u_v^{mk}u_w^{mk}\in\Gamma_0(m)
\]
has leading rescaled limit \(a_k/(mk)^2\to N_vN_w\), rank one with nonzero trace, image v and kernel w. Indeed N_vw≠0 and N_wv≠0, so trace of their product is nonzero. Thus for large k the determinant-one matrix a_k has two unequal-modulus real eigenvalues and attracting/repelling eigenlines tending to v,w. Taking a further positive power gives the strong ping-pong inclusions. This proves the claimed integral endpoint supply without needing any density-of-geodesics theorem.

By strong approximation, congruence closure of F is open in K. Choose a normal principal congruence subgroup \(C_m\triangleleft K\) contained in that closure. For each of finitely many cosets of K/C_m, choose a representative r∈SL₂(Z), possible by modular surjectivity. We add a generator of that same congruence class while retaining Schottky:

* Choose two new disjoint endpoint intervals in the unused part of the circle, disjoint from all other chosen intervals. Choose rational v,w therein with r(v)≠w; avoid the one forbidden partner for each v.
* The preceding construction supplies integral hyperbolic a∈Γ₀(m) with endpoints a⁺,a⁻ in these intervals and r(a⁺)≠a⁻, by choosing endpoints sufficiently near v,w.
* Define \(b_n=a^n r a^n\). It is congruent to r modulo m. Let λ be the dominant real eigenvalue of a, P₊ the rank-one spectral projector onto a⁺ along a⁻. Then \(a^n/\lambda^n\to P_+\), hence
\[
b_n/\lambda^{2n}\longrightarrow P_+rP_+=cP_+,\qquad c\ne0
\]
by r(a⁺)≠a⁻. The limit has nonzero trace, image a⁺, kernel a⁻. Thus for n large b_n is hyperbolic with eigenlines near the two chosen endpoints, and the projective maps approach the constant attracting direction uniformly off the repelling neighborhood; inverse maps have the reverse property by the inverse rank-one limit. Choose n giving the two required strong ping-pong inclusions.

There are only finitely many cosets, so choose all intervals disjoint and retain an unused gap. The resulting group Λ₀ generated by F and these b_n is integral Schottky, finitely generated, free and NIU. Its congruence closure contains C_m (already from F) and representatives of every coset, so equals all K.

### B. Adjoin one p-hyperbolic generator preserving real Schottky discreteness

Fix a prime p. The subgroup Γ_p=SL₂(Z[1/p]) is dense in SL₂(R), because Z[1/p] is dense in R, and elementary root matrices generate the real group. In the unused real gap pick disjoint small intervals and choose \(g_0\in\Gamma_p\) with \(g_0\infty,g_0 0\) inside the two intervals (an open condition realizable in SL₂(R), hence by density). For large n,
\[
b=g_0D(p)^n g_0^{-1}
\]
is strong real ping-pong in those intervals, and p-adically hyperbolic by conjugacy. Let P=⟨Λ₀,b⟩. It is still a discrete real Schottky group by the combined intervals, hence NIU, and proper in Γ_p since Γ_p is real-dense. Its p-adic closure contains K_p=SL₂(Z_p) by congruence density of Λ₀ and the hyperbolic b. Some power of b is outside K_p; Cartan decomposition then puts D(p^k), k>0, in the closure. Conjugating the integral upper/lower root groups by its powers gives the full Q_p root groups, which generate SL₂(Q_p). Thus P is p-dense.

### C. Apply the uniform endpoint obstruction and induce

Consider \(\lambda_{\Gamma_p/P}\) with basepoint δ_P. It is fixed by P, hence by Λ₀. Any hypothetical coefficient approximation by a continuous ordinary local or full adelic unitary representation would, by the real-factor proposition §3, force approximate invariance under each fixed real element. Compact congruence gap then forces approximate invariance under all ordinary compact finite factors. Since P is p-dense, choose its element in the required p Cartan-step double coset; all preceding arguments in §4 apply verbatim to force approximate invariance under every fixed member of Γ_p. Yet δ_P is moved by every nonidentity root element since P is NIU. Therefore this quasi-regular representation is excluded from all ordinary local/full-adelic weak-containment families.

Now \(\ell^2(\mathrm{SL}_2(\mathbb Q)/P)\), restricted to Γ_p, contains \(\ell^2(\Gamma_p/P)\) as the invariant subspace of the base Γ_p-orbit. Weak containment passes to restriction and subrepresentation. Thus the full rational group has an explicit unitary quasi-regular representation that is not weakly contained in any ordinary adelic restriction. This disproves universal ordinary-adelic approximation even in the full rational group with no nontrivial finite-dimensional unitary reps.

This countermodel P is not the hypothetical full-Springer H: it is finitely generated, real discrete, and has finite quotients. It does not disprove Springer. It establishes that any successful bridge from the specific primitive H-action to ordinary local weak containment would need additional full-uniqueness/commensuration arguments, not a blanket approximation theorem for SL₂(Q) or just NIU plus integral congruence density and p-adic density.


## 8. C*-algebraic interpretation and exact scope of the countermodel

By the Bekka–Valette restriction criterion (see [Lattices in semi-simple Lie groups, and multipliers of group C*-algebras](https://www.numdam.org/article/AST_1995__232__67_0.pdf)), the natural map from the full group C*-algebra of discrete SL₂(Q) into the multiplier algebra of its ordinary real–adelic group C*-algebra cannot be injective: §7 supplies a representation not weakly contained in the restriction of any ordinary adelic representation. Write I for this nonzero kernel. The ordinary family contains the trivial representation and a multiple of the rational left regular representation (restriction of the adelic regular representation to the discrete rational lattice), so
\[
I\subseteq \ker\epsilon\cap\ker\lambda.
\]
The same conclusion holds projectively for PSL₂(Q): adjoin −I to the Schottky subgroup P if needed, preserving NIU because the Schottky group has no noncentral parabolic elements of either trace sign. The coset action then descends to PSL₂(Q), and the same coefficient obstruction applies to restrictions from the corresponding projective ordinary adelic group. By character rigidity of PSL₂(Q), this nonzero ideal is invisible to all normalized traces on its full group C*-algebra (each trace is a convex combination of augmentation and regular trace).

The countermodel here is real-discrete Schottky. It supplies no claim of a coamenable exotic primitive action; indeed finite-generated convex-cocompact real-rank-one Schottky groups have spectral gap on their real homogeneous quotient. A much narrower assertion about ordinary-local approximation of the particular full-Springer primitive action, or of a restricted amenable representation class, is not contradicted by this construction. It remains a new mathematical burden rather than a general approximation theorem.
