# Complementary-prime factorization and exact rational conjugacy-packet saturation

**Status:** unconditional subgroup lemma under the hypotheses below; not a solution of rational cusp existence or Springer 19.79. This is a finite-coordinate simplification/generalization of the complementary restricted-product density argument in [springer-1979-agent-arithmetic2-complementary-depth.md](springer-1979-agent-arithmetic2-complementary-depth.md), which treats the minimal finite-adelically discrete support branch. The new useful conclusion is exact saturation of integral rational conjugacy packets, including in the real-discrete branch. No AI manuscript is needed for the lemma.

## 1. Factorization at the original arithmetic stage

Put \(G=\mathrm{SL}_2(\mathbb Q)\), \(\Gamma_S=\mathrm{SL}_2(\mathbb Z[1/S])\) for any finite set of rational primes \(S\). Suppose \(H\le G\) is Zariski dense and has dense image in \(\mathrm{SL}_2(\mathbb Q_p)\) for every \(p\notin S\). Assume \(A=H\cap\Gamma_S\) is infinite. Then
\[
\boxed{G=H\Gamma_S=\Gamma_S H}
\]
and, more precisely, \(H\cap\Gamma_{S\cup\{p\}}\) is dense in \(\mathrm{SL}_2(\mathbb Q_p)\) for every \(p\notin S\).

### Step 1: the arithmetic stabilizer is Zariski dense

For \(h\in H\), \(A\) and \(hAh^{-1}\) are commensurable: only finitely many complementary primes occur in the denominators of \(h\), and at each such prime the two corresponding compact open subgroups of \(\mathrm{SL}_2(\mathbb Q_q)\) have finite-index intersection. Taking their preimages in \(H\) proves both finite indices. The identity component of the Zariski closure of \(A\) is therefore normalized by \(H\), hence by \(\mathrm{SL}_2\). It is positive dimensional because \(A\) is infinite, and must be all of \(\mathrm{SL}_2\) by connected almost-simplicity. This does not require the no-unipotent hypothesis.

### Step 2: independent compact opens at any finite complementary set

For each prime \(q\notin S\), write \(K_q=\mathrm{SL}_2(\mathbb Z_q)\). The closure \(C_q\) of \(A\) in \(K_q\) is infinite and compact. Its Lie algebra is nonzero, by the closed subgroup theorem for \(q\)-adic Lie groups: a zero-dimensional closed subgroup would be discrete and hence finite if compact. The Lie algebra is invariant under \(\operatorname{Ad}(A)\). Zariski density over \(\mathbb Q\) implies Zariski density over \(\mathbb Q_q\) (polynomial equations of any fixed degree are linear conditions on coefficients), so the algebra is an ideal of \(\mathfrak{sl}_2(\mathbb Q_q)\). By simplicity it is the full Lie algebra, and \(C_q\) is open in \(K_q\).

Let \(T\) be any finite subset of the primes outside \(S\) and \(C_T=\overline{A}^{\prod_{q\in T}K_q}\). Choose standard open normal pro-\(q\) principal congruence groups \(K_q(r_q)\) for each \(q\in T\), and put \(B=C_T\cap\prod_{q\in T}K_q(r_q)\). This subgroup has finite index in \(C_T\); its projection to each \(q\)-coordinate is compact and finite index in \(C_q\), hence open.

A closed subgroup of a finite product of pro-\(q\) groups at distinct primes is the product of its projections. Indeed, pass to finite coordinate quotients, whose orders are pairwise coprime. A subgroup of their product contains each coordinate of each of its elements separately, by raising to a suitable CRT-selected power. Taking inverse limits and using closedness gives the assertion. Consequently \(B\), and thus \(C_T\), contains a *pure* open subgroup of each individual \(K_q\) with all other coordinates equal to the identity.

This argument uses only finite-coordinate \(q\)-adic Lie theory and coprimality. In particular it avoids enlarging \(S\) to absorb any strong-approximation exceptional primes. Alternatively Matthews–Vaserstein–Weisfeiler strong approximation supplies the entire compact product at all but finitely many primes for a finitely generated Zariski-dense subgroup of \(A\); the argument above also handles every exceptional coordinate directly.

### Step 3: a prescribed single new prime is fully accessible

Fix \(p\notin S\). By density choose \(h\in H\) such that \(v_p(\operatorname{tr}h)<0\). Its characteristic polynomial has two distinct roots in \(\mathbb Q_p\), inverse to one another and of distinct valuations. For example, scaling by \(t=\operatorname{tr}h\) gives the polynomial \(y^2-y+t^{-2}\), whose distinct simple roots modulo \(p\) lift by Hensel. Thus \(h_p\) is diagonalizable with eigenvalues \(a,a^{-1}\), \(|a|_p\ne1\).

Let \(T\) be the finite set of primes outside \(S\) where \(h\) is nonintegral. It includes \(p\). The group \(D=\langle A,h\rangle\) is integral outside \(S\cup T\). Its closure \(L\) in the finite product \(\prod_{q\in T}\mathrm{SL}_2(\mathbb Q_q)\) contains \(C_T\), hence a pure open \(p\)-coordinate subgroup. In an eigenbasis of \(h_p\), that open subgroup contains sufficiently small upper and lower root elements
\[
u(x)=\begin{pmatrix}1&x\\0&1\end{pmatrix},\qquad
v(y)=\begin{pmatrix}1&0\\y&1\end{pmatrix}.
\]
Conjugation by powers of \(h\) preserves the pure \(p\)-coordinate support and multiplies the root parameters by \(a^{2n}\) and \(a^{-2n}\), respectively. Allowing all integer \(n\), the conjugates of the small root groups cover both entire root groups over \(\mathbb Q_p\). These generate the whole \(\mathrm{SL}_2(\mathbb Q_p)\). This is the local Cartan/root-expansion step; no surjectivity of an individual marginal of a closed noncompact product is assumed.

Hence \(L\) contains \(\mathrm{SL}_2(\mathbb Q_p)\times\{1\}_{T\setminus\{p\}}\). Approximating an arbitrary prescribed \(p\)-coordinate and imposing integrality in the other \(T\) coordinates gives actual elements of \(D\) integral at every prime outside \(S\cup\{p\}\). Therefore \(H\cap\Gamma_{S\cup\{p\}}\) is \(p\)-adically dense.

### Step 4: remove denominators one prime at a time

Given \(g\in G\) and a prime \(p\notin S\) at which \(g\) is nonintegral, the preceding density supplies \(h_p\in H\cap\Gamma_{S\cup\{p\}}\) with \(h_p\in gK_p\) in its \(p\)-coordinate. Then \(h_p^{-1}g\) is integral at \(p\) and cannot acquire any new nonintegral prime outside \(S\), because \(h_p\) and \(h_p^{-1}\) are integral at every other such prime. Repeat for the finitely many nonintegral primes. This writes \(g=h_1\cdots h_m\gamma\) with \(\gamma\in\Gamma_S\). Inversion yields \(\Gamma_SH=G\).

The same proof gives full complementary restricted-product density. In Step 3, enlarge \(T\) to include any additional finite set of complementary coordinates at which one wants the element to be arbitrarily close to the identity (the extra places do not enlarge its possible denominator support). The same compact splitting and root-expansion proof realizes arbitrary prescribed \(p\)-neighborhoods while staying arbitrarily close to the identity at those additional places, and integral everywhere outside \(S\cup\{p\}\). Multiplying these elements for each of the finitely many coordinates specified in a basic restricted-product open box realizes that box, by choosing the neighborhoods sufficiently small for continuity of multiplication. In particular \(A\) is dense in the complementary compact product, since that product is open and \(A\) is its exact preimage in \(H\). For the factorization itself only Steps 1–4 are needed.

## 2. Exact rational conjugacy-packet saturation (no powers)

Let \(\lambda\in A\). Let \(g\in G\) and suppose
\[
\gamma=g\lambda g^{-1}\in\Gamma_S.
\]
Use the factorization \(g=\delta h\), \(\delta\in\Gamma_S\), \(h\in H\). Then
\[
\delta^{-1}\gamma\delta=h\lambda h^{-1}\in H\cap\Gamma_S=A.
\]
Thus **\(A\) meets every \(\Gamma_S\)-conjugacy class in the intersection of \(\Gamma_S\) with the rational determinant-one conjugacy class of each of its elements**. The exponent is exactly one, not a commensuration power. The same applies to every \(\lambda^n\). This is stronger than merely having a closed lift of a power of every geodesic in a rational torus family.

The determinant-one qualification matters: no assertion is made for distinct rational \(\mathrm{GL}_2\)-conjugacy classes or for orientation/determinant obstructions between \(\mathrm{GL}_2(\mathbb Q)\) and \(\mathrm{SL}_2(\mathbb Q)\). In the integral case the statement concerns ambient integral conjugacy classes in the rational \(\mathrm{SL}_2(\mathbb Q)\)-orbit. For arbitrary compact-open changes of stage, the exact intersection claim requires the actual \(\Gamma_S\) stabilizer, not an arbitrary abstract commensurate subgroup.

## 3. What the AI arithmetic statements could and could not add

The packet saturation statement helps isolate the missing bridge. If \(S=\varnothing\) and \(A\) is real discrete, it gives representatives upstairs of the ambient integral rational conjugacy classes with the identical trace. For \(S\ne\varnothing\), the ambient integral structure is instead S-arithmetic. In both cases an equidistribution statement on an ambient finite-volume quotient does not transport to chosen lifts on an infinite-volume quotient by \(A\); there is no control of their location, uniform multiplicity, tightness, or escape of mass upstairs. The [OpenAI family 015 scope](https://github.com/openai/math/blob/main/lean/docs/015.md) concerns complete volume-weighted torus packets of totally real fixed prime degree at least five (the broader manuscripts also concern primitive quartic and sextic fields). It does not concern quadratic eigenvalues, the present selected lifts, or \(\mathrm{SL}_2\) infinite-volume surfaces. Even classical degree-two Duke equidistribution on a modular surface leaves precisely this upstairs escape gap.

An independent conditional arithmetic estimate comes from the claimed [rational abc statement](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/main/statements/AbcInequalityRationals.lean). If a matrix in \(\Gamma_S\) is rationally split and has positive eigenvalues \(\alpha,\alpha^{-1}\) near \(1\), both are \(S\)-units. Write \(\alpha=a/b\) coprime and \(m=|a-b|>0\). Applied to \(m+\min(a,b)=\max(a,b)\), abc gives
\[
 b\ll_{S,\epsilon}|m|^{1+\epsilon},
 \qquad
 |\alpha-1|\gg_{S,\epsilon}b^{-\epsilon/(1+\epsilon)},
 \qquad
 |\operatorname{tr}\gamma-2|\gg_{S,\epsilon}b^{-2\epsilon/(1+\epsilon)}.
\]
Here \(\operatorname{rad}(ab)\le\prod_{p\in S}p\). Thus a power saving in the eigenvalue height for a fixed-\(S\) sequence of rationally split matrices approaching trace \(2\) would force a trace-\(2\) exception. Neither the local density nor the packet saturation supplies such a sequence, and trace \(2\) still requires excluding the identity.

For nonsplit eigenvalues of \(t=a/b\), the field \(\mathbb Q(\sqrt{a^2-4b^2})\) varies and its discriminant term in number-field abc can be as large as the height of the eigenvalue even when \(a-2b\) is fixed. Indeed the actual matrices
\[
 M_n=\begin{pmatrix}1&2^{-n}\\1&1+2^{-n}\end{pmatrix}\in\Gamma_{\{2\}},\quad n\ge2
\]
are nonsplit with traces tending to \(2\) at denominator rate. The discriminant numerator \(2^{n+2}+1\) is not a square: an odd square \(k^2\) of that form would give two powers of two \(k-1,k+1\) differing by two, hence \(k=3,n=1\). This is an obstruction to an unconditional arithmetic trace gap for nonsplit single matrices, not a cusp-free group counterexample (the displayed matrices themselves generate unipotent differences).

The [EffectiveRidout statement](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/main/statements/EffectiveRidout.lean) assumes an irreducible polynomial of degree at least two with one fixed real algebraic root, and a denominator threshold depending on its polynomial coefficients and the prime set. It neither controls arbitrary varying quadratic fields uniformly without height restrictions nor approximates a rational eigenline by arbitrary rationals with a new exponent. The claimed effective Faltings statement concerns abelian varieties and algebraic subvarieties, and Serre uniformity concerns Galois representations of elliptic curves; neither applies directly to the abstract subgroup \(H\). Independent Lean checks of the announced statements are described [here](https://math.mit.edu/~drew/alpoge-anon-claude/), with a distinction between checking the formal statements and showing that each formalization captures the intended classical theorem.

## 4. Real-place split-torus consequence: many periodic axes provably escape

The same fixed-vertex counting mechanism as [springer-1979-agent-growth2-split-torus-conjugacy-escape.md](springer-1979-agent-growth2-split-torus-conjugacy-escape.md) also has a real-discrete version, independent of AI equidistribution. Assume now \(A\) is discrete in \(\mathrm{SL}_2(\mathbb R)\), and let \(a\in A\) be rationally split with \(|\lambda|=r/s\ne1\) for one eigenvalue, \(r,s\) coprime positive integers **both greater than one**. Both are supported on \(S\). Set
\[
N_m=\prod_{q\notin S}q^{v_q(r^{2m}-s^{2m})}.
\]
At primes in \(S\) dividing \(rs\), the difference has valuation zero. At each of the other finitely many primes in \(S\), the usual lifting-the-exponent bound (apply it after passing to the fixed multiplicative order of \(r^2s^{-2}\) in the residue field, with the usual 2-adic variant) gives \(v_q(r^{2m}-s^{2m})=O_{r,s,q}(1+\log m)\). Therefore
\[
\log N_m=2m\log\max(r,s)-O_{r,s,S}(\log(2+m)).
\]

Let \(X_m\) be the fixed set of \(a^m\) acting on the complementary vertex space \(G^S/K^S=H/A\), with \(G^S=\prod_{q\notin S}'\mathrm{SL}_2(\mathbb Q_q)\). There is an exact correspondence
\[
C_H(a)\backslash X_m\ \cong\ \{\text{\(A\)-conjugacy classes in } (H\cdot a^m)\cap A\}.
\]
Indeed write a fixed coset as \(h^{-1}A\), so \(ha^mh^{-1}\in A\), and check that changing coset representative or conjugating by \(A\) corresponds exactly to multiplying by the centralizer on the left. The centralizer is constant in \(m>0\).

For every \(q\notin S\) with \(k_q=v_q(N_m)>0\), the fixed subtree of \(a^m\) includes the radius-\(k_q\) tube around its split apartment: in the eigenbasis the off-apartment coordinate at distance \(k_q\) is taken modulo \(q^{k_q}\), and multiplication by \(\lambda^{2m}\) fixes it. Choose one apartment vertex of parity \(k_q\), and all \((q-1)q^{k_q-1}\) branches at distance \(k_q\) from it projecting to that vertex. These vertices have even parity and thus belong to the \(\mathrm{SL}_2(\mathbb Q_q)\)-orbit of the standard vertex. At the other places choose the standard vertex, fixed since \(a\in A\). This gives a finite set \(Y_m\subseteq X_m\) of size \(\varphi(N_m)\).

Every centralizer element sending two members of \(Y_m\) to each other has zero eigenvalue valuation at each exterior prime: it translates along that local apartment and must preserve the chosen projection vertex (or, where \(k_q=0\), actually fixes the standard vertex). The exterior-unit subgroup of \(C_H(a)\) has \(C_A(a)\) as a subgroup of finite index independent of \(m\): in a fixed rational eigenbasis the exterior units are integral automatically except at finitely many primes, where the compact local unit torus has a finite orbit on the standard vertex. Finally \(C_A(a)\) is cyclic modulo finite center by real discreteness, since it is in the real split torus. Thus \(C_A(a)/\langle a^m\rangle\) has size \(O_a(m)\). The centralizer correspondence and the fact that \(a^m\) fixes \(X_m\) give the lower bound
\[
\#\{\text{such \(A\)-conjugacy classes}\}\ \geq
\frac{\varphi(N_m)}{C m}
=\exp((2\log\max(r,s)-o(1))m)
\]
where the displayed exponential is a lower-bound scale (the actual count may be larger or infinite).

All these classes represent closed axes of the same hyperbolic translation length \(L_m=2m|\log(r/s)|\). Discreteness of \(A\) implies that the number of elements moving a chosen point \(o\in\mathbb H^2\) by at most \(D\) is \(O_{A,o}(e^D)\): the orbit of \(o\) is uniformly separated, with finite stabilizer, and disjoint equal-radius balls fit in a ball of radius \(D+O(1)\). A conjugacy class with an axis meeting the radius-\(R\) ball about \(o\) has a representative moving \(o\) by at most \(L_m+2R\). Thus the number of classes with such an axis representative is at most \(O_{A,o}(e^{L_m+2R})\).

For any \(0<\delta<\log\min(r,s)\), the ratio of this upper bound at \(R=\delta m\) to the lower-bound scale of the fixed-vertex family is exponentially small, since
\[
\log\max(r,s)-|\log(r/s)|=\log\min(r,s)>0.
\]
In particular one can select finite families of the size in the lower bound whose overwhelming proportion have axes escaping at least linearly far from the chosen basepoint in \(A\backslash\mathbb H^2\). This is a genuine escape conclusion, not a contradiction. It reinforces why ambient packet equidistribution cannot be silently promoted to tightness of arbitrary lifted axes. The argument does not force the existence of a split element; if one of \(r,s\) equals one, its strict exponent gap is absent.

**Remaining gap:** neither exact ambient conjugacy-packet saturation nor the claimed Diophantine inequalities imply real discreteness forces a cusp. In particular no new finite-volume theorem, finite-generation assertion, or uniform upper bound on the complexity of a chosen lift has been established.
