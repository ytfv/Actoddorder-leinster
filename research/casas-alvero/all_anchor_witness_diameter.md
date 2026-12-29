# All-anchor witness diameter and a small witness skeleton

**Status:** New all-degree reduction; the valuation argument is proved on paper. The abstract recurrence is formalized in AllAnchorWitnessDiameter.lean without sorry or new global axioms; CI is pending. The archimedean estimate below is an elementary analytic consequence, not yet Lean-formalized. This does **not** prove the unrestricted conjecture.

## 1. Arbitrary-anchor non-Archimedean recurrence

Let \(K\) be a characteristic-zero splitting field with a non-Archimedean absolute value satisfying \(|m|\leq1\) for every integer \(m\). Let \(f\in K[X]\) be monic of degree \(n\), and choose a complete labelled witness list
\[
w_k\in K,\qquad f(w_k)=H_k f(w_k)=0\quad(1\leq k<n),
\]
where \(H_k\) is the \(k\)-th Hasse derivative. Since \(f(w_k)=0\), every \(w_k\) is a root of \(f\).

Fix **any** root \(\alpha\) of \(f\), and write
\[
f(\alpha+X)=\sum_{j=0}^n c_jX^j,\quad c_0=0,\quad c_n=1,\qquad d_k=w_k-\alpha.
\]
Taylor expansion of the Hasse derivative at \(w_k\) gives
\[
0=H_kf(w_k)=\sum_{j=k}^n {j\choose k}c_jd_k^{j-k}.
\]
Therefore, for \(1\leq k<n\),
\[
c_k=-\sum_{j=k+1}^n {j\choose k}c_jd_k^{j-k}. \tag{1}
\]
Let \(D_\alpha=\max_{1\leq k<n}|w_k-\alpha|\). Descending induction on \(k\), using (1), the ultrametric inequality, and \(\left|{j\choose k}\right|\leq1\), proves
\[
\boxed{|c_k|\leq D_\alpha^{\,n-k}\quad(1\leq k\leq n).} \tag{2}
\]
The \(k=n\) endpoint is \(|c_n|=1\).

If \(z\) were another root with \(|z-\alpha|>D_\alpha\), then each lower term in
\[
0=f(\alpha+z)=z^n+\sum_{k=1}^{n-1}c_kz^k
\]
would have absolute value at most
\[
D_\alpha^{n-k}|z|^k < |z|^n.
\]
The leading term would be the unique term of maximal absolute value, impossible in a non-Archimedean sum equal to zero. Thus
\[
\max_{\rho:f(\rho)=0}|\rho-\alpha|
=\max_{1\leq k<n}|w_k-\alpha|. \tag{3}
\]
The reverse inequality is immediate because every \(w_k\) is itself a root.

Now take the maximum over anchors. If \(\alpha,\beta\) realize the full root diameter, (3) produces a witness \(w\) at distance \(\operatorname{diam}(\mathrm{Roots}(f))\) from \(\alpha\). Apply (3) again with anchor \(w\): some witness is at least that far from \(w\). Since witnesses are roots, it cannot be farther. Hence
\[
\boxed{\operatorname{diam}_v(W)=\operatorname{diam}_v(\mathrm{Roots}(f))}
\]
at every non-Archimedean place \(v\), for every complete selected witness set \(W=\{w_1,\ldots,w_{n-1}\}\).

The branch already records the weaker diameter identity by translating to one selected witness (cross_prime_marked_witness_sieve.md). The additional statement here is the pointwise radius identity (3) for **every** root anchor, together with the explicit coefficient estimate (2). The finite-place diameter corollary itself should therefore be viewed as a strengthened proof and a bridge to the archimedean comparison, not as a first discovery of witness-diameter equality.

## 2. Only deficiency-many witness labels are needed

Let \(\alpha\) be a root of maximum multiplicity \(M\), and put \(\delta=n-M\). For derivative orders \(1\leq k<M\), the Hasse derivative \(H_k f\) vanishes at \(\alpha\) automatically. Choose \(w_k=\alpha\) for these orders, and choose any Casas–Alvero witness for the remaining \(\delta\) orders \(M\leq k<n\). Then
\[
W_\alpha=\{\alpha\}\cup\{w_M,\ldots,w_{n-1}\},\qquad |W_\alpha|\leq\delta+1.
\]
The preceding theorem applies to this complete witness list. Thus, at every finite place, a set of at most \(\delta+1\) root labels already has the full root diameter.

This is a genuine root-count-independent reduction when the maximum multiplicity is large. It does **not** assert that the number of distinct roots is at most \(\delta+1\); the other roots can lie inside the same local disks.

A useful assignment constraint also follows from sparse Taylor support. For any non-maximum root label \(b\) of multiplicity \(m_b\), let \(K_b\subseteq\{1,\ldots,\delta\}\) be the high derivative indices whose chosen witness is \(b\). Then
\[
m_b+|K_b|\leq\delta.
\]
Indeed, in the Taylor expansion at \(b\), the first \(m_b\) coefficients and the \(|K_b|\) distinct coefficients of degrees \(n-k\geq M\) vanish. If their number were at least \(\delta+1\), at most \(M\) monomials would remain, yet the distinct maximum-multiplicity root would still be a nonzero root of multiplicity \(M\), contradicting the sparse-root multiplicity lemma. This works whether or not the maximum root is on the hull boundary; see nonmax_root_witness_load_bound.md. It constrains each allocation bin, but summing over an unbounded number of labels does not close the problem.

There is an independent geometric strengthening already established elsewhere on this branch. The centroid \(c\) is the unique witness for derivative order \(n-1\), and the centroid-plus-one-witness theorem rules out a complete witness set with only two labels. Consequently
\[
3\leq |W_\alpha|\leq\delta+1.
\]
Moreover, every \(w_k\) with \(k\geq M\) is an interior root of the root convex hull (the boundary-witness lemma). Thus, if \(\alpha\) is interior, \(W_\alpha\) contains at least three distinct interior labels; if \(\alpha\) is on the boundary, it contains at least two distinct interior witness labels, including the centroid. See centroid_two_label_obstruction.md, at_least_two_interior_root_labels.md and pairwise_pascal_witness_obstruction.md for the independent proofs.

## 3. Archimedean comparison

There is also a weaker but uniform comparison at a complex embedding. Keep the same arbitrary anchor \(\alpha\), and write the binomially normalized Taylor expansion
\[
f(\alpha+X)=\sum_{k=0}^n {n\choose k}b_kX^{n-k},\qquad b_0=1.
\]
The witness equation of derivative order \(n-k\), after division by \({n\choose k}\), is
\[
b_k=-\sum_{j=0}^{k-1}{k\choose j}b_jd_{n-k}^{\,k-j},\qquad 1\leq k<n. \tag{4}
\]
Let \(A_0=1\) and \(A_k=\sum_{j<k}{k\choose j}A_j\). With
\(D_\alpha=\max_k|d_k|\), induction in (4) gives
\[
|b_k|\leq A_kD_\alpha^k.
\]
The exponential generating function of the exact majorant sequence is
\[
\mathcal A(t)=\sum_{k\ge0}\frac{A_k}{k!}t^k
=\frac{1}{2-e^t}.
\tag{5}
\]
Indeed, after putting \(a_k=A_k/k!\), the recurrence becomes
\(a_k=\sum_{h=1}^k a_{k-h}/h!\). Multiplying by \(t^k\) and summing gives
\(\mathcal A(t)-1=(e^t-1)\mathcal A(t)\), which proves (5) as a formal
power-series identity and hence for \(0\le t<\log2\).

For any other root \(z\ne0\), set \(y=nD_\alpha/|z|\). The root equation and
\({n\choose k}k!\le n^k\) imply
\[
1\leq\sum_{k=1}^{n-1}{n\choose k}|b_k||z|^{-k}
\leq\sum_{k=1}^{n-1}\frac{A_k}{k!}y^k
<\mathcal A(y)-1
\]
whenever \(0<y<\log(3/2)\). But for that range
\[
\mathcal A(y)-1=\frac{e^y-1}{2-e^y}<1,
\]
a contradiction. Thus \(y\geq\log(3/2)\), so every root lies within
\(nD_\alpha/\log(3/2)\) of \(\alpha\).

If \(\alpha\in W\), then \(D_\alpha\leq\operatorname{diam}(W)\), and the
triangle inequality gives
\[
\boxed{\operatorname{diam}_{\infty}(\mathrm{Roots}(f))
\leq \frac{2n}{\log(3/2)}\operatorname{diam}_{\infty}(W).}
\tag{6}
\]
For the small skeleton \(W_\alpha\) above, \(\alpha\in W_\alpha\), so (6) applies.

This is a **lower** comparison for the witness skeleton. The independent branch theorem in archimedean_witness_variance.md supplies the complementary **upper** comparison
\[
D_\infty(W_\alpha)\le
\varepsilon_{n,\delta}D_\infty(\mathrm{Roots}(f)),\qquad
\varepsilon_{n,\delta}=\frac{\delta}{n}
\left(1+\sqrt{\frac{\delta-1}{n-1}
\left(1-\frac{\delta+1}{2n}\right)}\right).
\]
Thus, at each complex embedding,
\[
\frac{\log(3/2)}{2n}D_\infty(\mathrm{Roots}(f))
\le D_\infty(W_\alpha)
\le\varepsilon_{n,\delta}D_\infty(\mathrm{Roots}(f)).
\]
The variance estimate is stronger as an upper concentration bound when \(\delta\ll n\). It is complementary to (6), not a height upper bound.

## 4. Product-formula consequence

The number-field reduction is legitimate for a hypothetical complex counterexample. Fix its finite root-multiplicity list and one witness-root label for each derivative order. Write the roots as variables, define \(f(X)=\prod_i(X-a_i)^{m_i}\), impose the polynomial equations \(H_kf(a_{i(k)})=0\), and impose pairwise distinctness using inverse variables. This is a finite-type system over \(\mathbb Q\) with a complex point, hence its defining ideal is proper and has a point over \(\overline{\mathbb Q}\) by the weak Nullstellensatz. Thus a hypothetical counterexample yields an algebraic one with the same fixed incidence pattern.

Let \(L\) be a number field containing the roots and witnesses. For a finite set \(S\subset L\) with at least two elements write \(D_S(v)=\operatorname{diam}_v(S)\), and define its homogeneous diameter height by
\[
h_{\rm diam}(S)=\sum_v\frac{n_v}{[L:\mathbb Q]}\log D_S(v),\quad n_v=[L_v:\mathbb Q_v],
\]
Here the local base field is \(\mathbb Q_p\) at a finite place and \(\mathbb R\) at an archimedean place (so a complex place has \(n_v=2\)). The diameter is positive at every place when \(S\) contains two distinct algebraic numbers. The finite-place equality and archimedean estimate (6), whose archimedean weights sum to one, imply
\[
\boxed{0\leq h_{\rm diam}(\mathrm{Roots}(f))
-h_{\rm diam}(W_\alpha)\leq\log(2n/\log(3/2)).} \tag{8}
\]
Thus the p-adic lower bounds in padic_cluster_depths.md transfer, up to an additive \(\log(2n/\log(3/2))\), to the height of at most \(\delta+1\) explicitly selected derivative witnesses.

For example, if \(m_i\) are the distinct-root multiplicities and
\(B=\sum_{i<j}m_im_j\), the single-threshold cluster term in the checkpoint is
\[
L_{\rm one}=
\frac1B\sum_{p^a\parallel n}
\frac{\log p}{n-p^{a-1}}
\max\left(0,\frac{n(p^a-1)}2-\sum_i {m_i\choose2}\right).
\]
For this particular term, use
\[
\frac{n(q-1)}2-\sum_i{m_i\choose2}\leq
\frac{n(n-1)}2-\sum_i{m_i\choose2}=B
\]
and \(n-p^{a-1}\geq n(1-1/p)\geq n/2\), to obtain
\[
L_{\rm one}\le
\frac{2}{n}\sum_{p\mid n}\log p
=\frac{2\log\operatorname{rad}(n)}n
\leq\frac{2\log n}{n}.
\]
This estimate concerns only the displayed single-threshold term. The stronger layered cluster-depth estimate is audited separately in witness_diameter_height_scale_audit.md, where it is shown to remain below \(\log(2n/\log(3/2))\), the full loss allowed by (8). Neither lower bound supplies the missing upper bound for the root-diameter height. A successful height argument needs stronger local information that interacts with the marked witnesses, not just a better constant in (6).

## 5. Ideal-theoretic reformulation

The finite-place diameter equality also gives a global ideal identity. Let \(L\) be a number field containing the roots and the selected complete witness set, and form the fractional ideals
\[
I_R=(\rho-\rho':\rho,\rho'\in\mathrm{Roots}(f)),\qquad
I_W=(w-w':w,w'\in W_\alpha).
\]
At a prime ideal \(\mathfrak p\), the valuation of either generated ideal is the minimum valuation of its generators. Equality of the finite-place diameters therefore gives equality of these minimum valuations for every \(\mathfrak p\), hence
\[
\boxed{I_R=I_W.}
\]
Since the centroid \(c\) belongs to \(W_\alpha\), this can be rewritten as
\[
I_R=I_W=(w-c:w\in W_\alpha,\ w\ne c).
\]
In particular, every centered root \(\rho-c\) belongs to \(I_W\), and every centered coefficient of degree \(n-j\), being an elementary symmetric sum of products of \(j\) centered roots counted with multiplicity, belongs to \(I_W^j\).

This packages all finite-prime root-diameter data into at most \(\delta\) centroid-to-witness differences. It is a genuine global algebraic constraint, but not a contradiction: the ideal may be generated collectively by several differences, and those generators need not be associates or have a common prime divisor. For instance, two rational integers can generate the unit ideal without either being a unit.

## 6. Hostile checks and scope

- The arbitrary-anchor recurrence uses every derivative order. It is not inferred from only a few marked derivatives.
- The hostile family \(X^q(X-1)^{2q-1}(X+1)+tX^2(X-1)\) recorded in cross_prime_marked_witness_sieve.md satisfies selected high-order common-root conditions and cluster-mass constraints, but not the full Casas–Alvero system in general. It therefore does not contradict (3); it warns against dropping the missing derivative witnesses.
- If all selected witnesses coincide at one root \(\alpha\), (1) forces every \(c_k=0\) for \(k<n\), so \(f=(X-\alpha)^n\). Thus for a nontrivial CA polynomial the witness skeleton has at least two distinct points, and its diameter height is well-defined.
- The argument is characteristic-zero only where the usual Casas–Alvero hypotheses are identified with Hasse-derivative root conditions; the local recurrence itself only uses the displayed Hasse equations and \(|\mathbb Z|\leq1\).

## 7. Exact remaining obstacle

The new theorem reduces all finite-place root-diameter information to at most \(\delta+1\) marked roots, where \(\delta=n-M\) is the deficiency of a maximum-multiplicity root, and controls the archimedean loss by \(\log(2n/\log(3/2))\). It does **not** bound the projective height of those witnesses from above. Their algebraic heights can still grow, and the existing Hasse recurrence gives no contradiction with the p-adic lower bound.

A full proof by this route now needs a new global estimate on the witness skeleton—e.g. an upper bound for \(h_{\rm diam}(W_\alpha)\) in terms of \(n\) and the multiplicity profile that beats the p-adic lower bound, or an additional algebraic relation forcing the selected witnesses to collide at some place. Neither has been proved here. No full proof or counterexample is claimed.

## 8. Artifacts and verification

- AllAnchorWitnessDiameter.lean: abstract Lean proofs of the descending coefficient bound and non-Archimedean root-exclusion lemma, with #print axioms; no sorry or added global axioms.
- all_anchor_witness_diameter.md: this proof and the archimedean/height consequences.
- Source predecessor reviewed: cross_prime_marked_witness_sieve.md, padic_cluster_depths.md, and the latest branch checkpoint RESEARCH.md.
