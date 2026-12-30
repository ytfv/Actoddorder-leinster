# Polynomial rank-defect bound and constructive flat moment lemma

Status: quantitative strengthening of exact finite-rank pinning, with an explicit flat moment-to-representation construction. No actual singular-tail flatness construction has been established.

Use the finite-window exact rank theorem of the previous note: for fixed d,h₀∈H there is finite E containing e,h₀ such that a normalized Hermitian PSD kernel on E satisfying equal-difference constraints and rank≤d has \(K_{e,h_0}=1\). This uses actual full Springer uniqueness, including nonarchimedean finite-rank extraction.

## 1. Polynomial lower bound valid for arbitrarily small nonzero defects

For normalized Hermitian PSD K on E put
\[
t(K)=|K_{e,h_0}-1|^2,\quad
D(K)=\sum_{x^{-1}y=u^{-1}v}|K_{x,y}-K_{u,v}|^2,\quad
R_d(K)=\sum_{J\subset E,\ |J|=d+1}\det K_J.
\]
If |E|≤d let the last sum be zero; in that case all matrices already have rank≤d. All quantities are nonnegative real polynomials in the real and imaginary entries. For PSD K, \(R_d(K)=0\) exactly when its rank≤d (if |E|>d use Gram determinants). Thus exact finite-rank pinning gives
\[
D(K)+R_d(K)=0\ \Longrightarrow\ t(K)=0.
\]

**Polynomial quantitative pinning.** There exist \(c>0\) and an integer N≥1, depending only on this fixed window, such that
\[
\boxed{\quad D(K)+R_d(K)\ \ge\ c\, t(K)^N\quad}
\]
for every normalized Hermitian PSD K on E.

Here is an elementary semialgebraic proof, avoiding any unstated analytic regularity of singular traces. The set of such matrices is compact semialgebraic (PSD by principal minors and diagonal 1, all entries bounded by 1). For \(0<t\le t_{\max}\) minimize D+R over the nonempty subset \(t(K)\ge t\). Its minimum f(t)>0 by the exact theorem, and the graph of f is semialgebraic by real quantifier elimination: the assertions “there is an admissible K attaining s” and “there is no admissible K attaining a smaller value” are first-order polynomial conditions. If t_max=0 the desired result is automatic.

A semialgebraic graph of a function of one variable lies in the zero set of some nonzero two-variable polynomial P(t,s). Indeed in a quantifier-free description, remove identically zero polynomials; every point of the graph must have some polynomial vanish, because otherwise all signs are locally constant and the graph would contain an open neighborhood. Multiply the finite list of nonzero polynomials. Strip the maximal power of s dividing P; since f(t)>0 the remaining Q still satisfies Q(t,f(t))=0 and Q(t,0) is a nonzero one-variable polynomial. Near t=0 this polynomial obeys \(|Q(t,0)|\ge c_0t^m\) for some integer m≥0, by its first nonzero coefficient. The remaining coefficients of Q as a polynomial in s are uniformly bounded on the compact t interval. Since f is bounded by compactness of the original matrix domain,
\[
c_0t^m\le |Q(t,0)|=|Q(t,0)-Q(t,f(t))|\le C f(t).
\]
This proves a power lower bound near 0. Away from 0, f is positive uniformly (it is nondecreasing in t, or use compactness of the constraint set). Increasing the exponent to at least 1 and decreasing c yields the claimed bound on the whole interval.

This result is stronger than the earlier fixed-ε compactness gap. An approximate rank-d pinning construction cannot evade it just by making its nontriviality defect tend to zero. If a sequence of fixed-rank approximate positive kernels had nonzero t and \(D+R_d=o(t^n)\) for every fixed n on this window, it would contradict the inequality and hence the full Springer hypothesis. The constants are in principle obtainable by semialgebraic computation on the finite rational difference table.

## 2. A vector-level finite-rank compression leakage bound

Let π be any unitary representation of a stage containing E (or H itself), ξ a unit vector, and W a subspace of dimension≤d containing ξ with orthogonal projection P. Define
\[
\eta=|\langle\xi,\pi(h_0)\xi\rangle-1|,\qquad
\ell=\max_{x\in E}\|(1-P)\pi(x)\xi\|.
\]
Assume η>0. The polynomial theorem gives constants \(c_1>0,N\ge1\) depending only on E,d,h₀ such that
\[
\boxed{\quad\ell\ \ge\ c_1\,\eta^{N/2}.\quad}
\]
(Increase N or decrease c₁ harmlessly.)

To prove it, if ℓ≥1/2 the bound is automatic after reducing c₁ since η≤2. Otherwise put \(v_x=P\pi(x)\xi/\|P\pi(x)\xi\|\) and use its Gram matrix K. It has rank≤d and diagonal one. Let K⁰ be the exact invariant uncompressed orbit Gram matrix. Orthogonal decomposition shows
\[
|\langle P\pi(x)\xi,P\pi(y)\xi\rangle-K^0_{x,y}|
\le\ell^2.
\]
The normalizing factors \((1-\|(1-P)\pi(x)\xi\|^2)^{-1/2}\) differ from 1 by O(ℓ²), uniformly for ℓ≤1/2. Consequently \(|K_{x,y}-K^0_{x,y}|\le C\ell^2\), and \(D(K)\le C_E\ell^4\). Also R_d(K)=0. If \(C\ell^2\ge\eta/2\) the desired power bound follows directly. Otherwise \(|K_{e,h_0}-1|\ge\eta/2\), and the polynomial inequality yields
\[
C_E\ell^4\ge c(\eta/2)^{2N},
\]
giving the bound.

This applies in particular to π the adjoint action on a tracial finite von Neumann algebra and W any local finite-dimensional adjoint type of Λ. If h₀ belongs to Λ and moves ξ in W, then compression does not even change its h₀ coefficient (h₀ stabilizes W). For a fixed such type there is a finite set of actual H operators with quantified leakage from its span. This is stronger than saying that its full H-orbit dimension is infinite: no superpolynomially flat finite-rank approximation retaining its nontrivial coefficient can exist under full Springer uniqueness.

Equivalently finite-dimensional U(d) assignments satisfying the finite equal-difference relators approximately must have polynomially bounded nontriviality defect in terms of their relation defects. This is independent of the ambient representation and does not assume any operator-norm expansion.

## 3. Constructive flat moment-to-representation lemma

There is an exact algebraic route from finite-stage moments to an actual finite-dimensional unitary representation of a finite relator approximation.

Let S be a finite symmetric subset of H, write B_r for its word-ball of radius r in the subgroup it generates, and let \(\mathcal R\) be a finite list of words in S representing e in H, all of length≤L. Let K be a normalized Hermitian PSD kernel on \(B_{R+L}\) satisfying all equal-difference constraints there. Suppose the **flatness condition**
\[
\operatorname{rank}K|_{B_R}=\operatorname{rank}K=d'
\]
holds, with L≥1.

Choose Gram vectors v_x spanning V of dimension d'. Vectors indexed by B_R already span V. For each s∈S define \(U_s v_x=v_{sx}\) for x∈B_R. Equal-difference invariance gives
\[
\langle v_{sx},v_{sy}\rangle=\langle v_x,v_y\rangle
\]
and therefore this is a well-defined isometry V→V; finite-dimensionality makes it unitary. For any z with z,sz in the larger ball, the same equality tested against \(v_{sy}\), y∈B_R, shows \(U_s v_z=v_{sz}\), because the v_sy span V. In particular this works for z∈B_{R+L-1}. Also \(U_{s^{-1}}=U_s^{-1}\) by testing on B_R. For a relator word w of length≤L, successively translating a vector v_x with x∈B_R stays inside the full ball. Thus
\[
U_wv_x=v_{wx}=v_x,
\]
so U_w=I. Hence the U_s are a well-defined degree-d' unitary representation of the finite presentation with generators S and relators \(\mathcal R\). Its coefficient at any word of length≤L (test at v_e) is the corresponding value of K.

This proves that genuine flatness of a local-core moment extension is a **constructive** route to finite-rank representations; no choice of abstract representation in a limit is needed. Taking \(\mathcal R\) to include the finite relation certificate from the earlier theorem shows why a rank-bounded flat kernel with nontrivial test coefficient cannot exist under full uniqueness.

## 4. What the rational matrix identities do and do not give for construction

The rational defining matrices span a vector space of dimension four, but the equal-difference constraints above involve **multiplicative equality of group elements**, not arbitrary rational linear relations among matrices. One cannot impose a linear dependence of the defining matrices on an arbitrary trace representation: its group-algebra kernel is unrelated to the defining linear-algebra kernel.

There is a direct demonstration with the hyperbolic rational matrix b∈H of trace t, |t|>2. In the defining representation
\[
b^2-tb+I=0.
\]
For a unitary U in any Hilbert space, including the actual trace and adjoint representations, the polynomial \(U^2-tU+I\) is boundedly invertible: the scalar polynomial has no zero on the unit circle. Indeed \(|z^2-tz+1|=|2\cos\theta-t|\ge|t|-2\) for z=e^{iθ}; functional calculus gives the same positive lower bound on every vector. Thus the defining rational linear relation cannot even approximately vanish on a unit vector of a trace representation. Any approach transporting such linear identities into finite-rank positive kernels must use a different argument, not the equality of rational matrices alone.

For the actual local adjoint type W, the finite-index core gives exact flatness only under Λ itself. Enlarging to H requires its orbit span to remain bounded or an exact flat moment extension on every finite relation window. Taking the ordinary orbit span always gives Gram kernels but grows rank; orthogonal projection lowers rank but changes equal-difference constraints, with a polynomial lower bound on the leakage just proved. The high-prime singular trace hypotheses do not presently supply a mechanism producing these exact flatness extensions or superpolynomially accurate fixed-rank compressions.

The construction lemma and polynomial inequality specify a stronger finite-rank target, but do not assert that it can be attained by the surviving nonregular trace. The original NIU existence problem remains unresolved.
