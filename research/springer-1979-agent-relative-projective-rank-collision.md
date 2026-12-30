# Signed rank tests for short-block relative kernels: projective orbit collisions

Status: a concrete finite-rank bridge to the exact fixed-F short-alternation target. It gives a finite word-orbit configuration sufficient for a relation with small F-block length. No such configuration has been built under the additional Springer hypothesis.

Use the notation of the short-alternation note. Fix F≤SL₂(Q) real-dense with finite symmetric alphabet S, \(v=v_n=(1,n)^\mathsf T\), and \(W=W_n(1)\), so
\[
W_n(k)z=z+k\det(v,z)v.
\]
The natural map of projective groups is
\[
\operatorname{ev}_n:\overline F*\langle t\rangle\longrightarrow \overline{\langle F,W\rangle},
\quad t\mapsto\overline W.
\]
Both factors inject. An F-syllable of a formal reduced word has length measured by a shortest lift in the fixed alphabet (the bound only requires the chosen lift to have the indicated length). Write ℓ_F(n) as in the short-alternation note.

## 1. A projective orbit collision gives an actual short alternating relation

Take distinct right cosets \(w_i\langle t\rangle\) of the formal infinite cyclic free factor in the free product, with reduced representatives w_i whose F-syllable lengths are≤L. Evaluate these words in SL₂(Q), choosing actual lifts of their F factors, and write X_i for the resulting matrices. Put \(y_i=X_i v\ne0\). The line \(\mathbb Qy_i\) is independent of the lift sign or changing the representative by right t-power.

**Collision lemma.** If \(\det(y_i,y_j)=0\) for some distinct formal cosets, then
\[
\boxed{\ell_F(n)\le 2L}
\]
(with the safe bound 4L if one uses an unreduced representative convention).

Proof. Write w=w_i⁻¹w_j. It is not in \(\langle t\rangle\). Its reduced F-block lengths are≤2L: cancellations in a concatenation occur at the junction, and at the first noncancelling factor merge at most two original F blocks are concatenated. As a reduced free-product word write
\[
w=t^a u t^b
\]
where u starts and ends in nontrivial F syllables (possibly just one). In the evaluation, g=X_i⁻¹X_j preserves the rational line Qv by the determinant-zero equality. Thus \(gv=\alpha v\) with nonzero rational α. Since g has determinant one,
\[
gW_n(m)g^{-1}=W_n(\alpha^2m).
\]
Choose a nonzero integer m clearing denominators of α², and set k=α²m a nonzero integer. The formal cyclically reduced word
\[
u t^m u^{-1}t^{-k}
\]
evaluates to the identity projectively: \(t^a u t^b t^m t^{-b}u^{-1}t^{-a-k}\) is the equivalent relation before cycling. It is nontrivial in the formal free product because u has a nontrivial F syllable and the cyclic word alternates. Its F-syllable lengths are at most 2L, with no additional merges at the displayed t boundaries.

Lift the cyclically reduced relation to SL₂(Q) using the chosen actual F words; if its product is −I, repeat it twice. The F factors are nonscalar and their length bound is unchanged. This supplies the relation measured by ℓ_F(n). QED.

This is stronger than requiring an actual matrix collision or a trace-two difference in the enlarged group: the words may have distinct evaluations, and their relative matrix may be a nonunipotent triangular element. A rational line collision suffices because it commensurates the external cyclic shear. No claim that the external W belongs to H is needed.

## 2. Signed determinant rank yields a finite collision test

Let W be a finite family of m distinct formal right cyclic cosets as above. Assume all nonzero values of \(\det(y_i,y_j)\) for i≠j belong to a list \(s_1,\ldots,s_k\in\mathbb Q^\times\). If
\[
m>\sum_{r=0}^k(r+1)=\frac{(k+1)(k+2)}2,
\]
then ℓ_F(n)≤2L.

Indeed if no determinant vanishes off diagonal, let \(P(T)=\prod_{a=1}^k(1-T/s_a)\), a signed polynomial with P(0)=1 and P(s_a)=0. The m×m matrix \(P(\det(y_i,y_j))\) is the identity, rank m. But the kernel \(\det(y_i,y_j)^r\) is the invariant bilinear pairing of the symmetric-power vectors \(y_i^{\otimes r},y_j^{\otimes r}\) in Sym^r(Q²), so its rank is at most r+1 (also clear by binomial expansion). Therefore the whole polynomial kernel has rank at most the displayed sum. Contradiction; some offdiagonal determinant is zero and §1 applies.

Since determinants occur in ± pairs, it is convenient to count distinct **absolute nonzero values**. If these are \(a_1,\ldots,a_k>0\), take the even polynomial
\[
P(T)=\prod_{j=1}^k(1-T^2/a_j^2).
\]
Only even degrees 0,2,…,2k occur, giving the improved threshold
\[
\boxed{m>(k+1)^2\quad\Longrightarrow\quad\ell_F(n)\le2L.}
\]
In fact the same rank computation with determinants allowed to vanish shows that the number of distinct evaluated projective lines is at most (k+1)²: the matrix P(det) is block diagonal with all-ones blocks, one per line, whose rank is their count.

This is a concrete finite signed-rank witness **inside the relative presentation**, not only an abstract trace identity. In particular to prove the required sublog relation one could find along a sequence n→∞ finite families of distinct formal right cosets with F-block length \(L=o(\log n)\), whose number m exceeds \((k+1)^2\) where k counts their nonzero absolute determinant levels. Then the short-alternation theorem gives exactly the desired unipotent in F⊂H.

Neither the total number of alternating blocks per word nor the magnitudes of nonzero integer shear powers is restricted by this criterion.

## 3. Full matrix trace version (less sharp, useful for other configurations)

Choose fixed \(A_1,\ldots,A_4\in F\) spanning M₂(Q), possible by Zariski density or Burnside. For each of the four linear trace tests \(q_j(g)=\operatorname{tr}(g A_j)\), let S_j be the set of values at all evaluated differences \(X_i^{-1}X_j\) that differ from its identity value \(q_j(I)\). (Rename the word-index j independently of the four tests.) Put \(k_j=|S_j|\) and D=Σk_j. The regular polynomial
\[
P(g)=\prod_{a=1}^4\prod_{s\in S_a}
 \frac{\operatorname{tr}(g A_a)-s}{\operatorname{tr}(A_a)-s}
\]
equals 1 at I and vanishes at every nonidentity evaluated difference, since the four trace tests together separate matrices by the nondegenerate trace pairing.

The span of polynomial functions on SL₂ of degree≤D in the matrix entries has dimension at most
\[
\sum_{r=0}^D(r+1)^2.
\]
For example each homogeneous product of degree r is a coefficient of a tensor power of the defining representation, decomposing into the symmetric powers of degrees r,r−2,… by the standard SL₂ tensor decomposition. Repeated multiplicities do not increase the span of coefficients of a given irreducible, and that coefficient span has dimension≤(r+1)². Left translation of P stays in this finite-dimensional space, so the matrix P(X_i⁻¹ X_j) has rank at most the displayed sum. It is the identity if there are no matrix collisions. Therefore m bigger than this bound implies an evaluated matrix collision, which in turn gives the desired short-block relation (or directly the line collision of §1).

The determinant/projective version is preferable when available: it detects relative relations from line collisions rather than demanding matrix equality and has quadratic rather than cubic rank growth in the number of recorded levels.

## 4. Where the actual configuration remains missing

The criteria give usable **negative certificates** too: if ℓ_F(n)>2L, every family of distinct formal right cyclic cosets with F blocks≤L has distinct evaluated lines and at least \(\sqrt m-1\) distinct nonzero absolute determinant values. Thus a putative short-block-free relative presentation imposes quantitative determinant diversity on its marked orbit of v.

A single-layer family \(w_j=t^{a_j}f\) does not help. For fixed f not stabilizing the line and distinct integers a_j, its evaluated vectors are \(fv+a_j\gamma v\), \(\gamma=\det(v,fv)\ne0\). Their pairwise determinants are nonzero multiples of \(\gamma^2(a_j-a_i)\). There are at least m−1 distinct absolute differences (fix the smallest a_j), so the quadratic rank threshold cannot be exceeded. More layers might conceivably give determinant collisions, but the naive count using total height only permits determinant ranges growing rapidly with the number of blocks and with n. It does not achieve the required few-level configuration.

The existing short-alternation lower bound itself means no such configuration can occur at sublog L for any real-dense NIU F. Hence a proof that a suitable fixed F⊂H contains the needed configuration must genuinely exploit the additional global Springer hypotheses on H, not just real density, local approximation, or the fact that the enlarged groups are arithmetic. At present those global hypotheses have not been converted into such a word-family determinant concentration statement.

No relation of sublog F-block length has been proved.


## 5. Approximate-level variant: determinant spread instead of a finite list

The word-family line test is insensitive to rescaling the evaluated vectors y_i by any nonzero scalars (real scalars suffice for the rank test, since a resulting zero determinant is still a rational line collision in the original vectors). Suppose after any such rescaling all **nonzero** determinant absolute values lie in a real interval \([a,B]\) with 0<a≤B. Let m be the number of distinct formal cosets, and choose integer k≥1.

If no projective line collision occurs, put \(P(t)=(1-t^2/B^2)^k\). Then diagonal entries P(det) are 1; off-diagonal absolute values are bounded by \((1-a^2/B^2)^k\). If
\[
m>(k+1)^2,\qquad (m-1)(1-a^2/B^2)^k<1,
\]
strict row diagonal dominance makes this m×m matrix invertible (apply a hypothetical nullvector's maximal absolute coordinate row). But its even-degree determinant-pairing rank is at most \((k+1)^2\), contradiction. Thus these two inequalities also suffice for ℓ_F(n)≤2L, without exact trace/determinant levels.

A sharper variant uses the ordinary real Chebyshev polynomial \(T_k\). If B>a set
\[
P(t)=\frac{T_k((2t^2-B^2-a^2)/(B^2-a^2))}
 {T_k(-(B^2+a^2)/(B^2-a^2))}.
\]
This even polynomial of degree 2k has P(0)=1. The numerator has modulus≤1 on the specified nonzero determinant interval, while the denominator has modulus
\[
\cosh\!\left(k\log\frac{B+a}{B-a}\right)
\ge\tfrac12 e^{2ka/B}.
\]
(The identity follows by the standard Chebyshev cosh formula and \(\log((1+x)/(1-x))\ge2x\) for 0<x<1.) Hence it suffices that
\[
m>(k+1)^2,\qquad 2(m-1)e^{-2ka/B}<1.
\]
If B=a the degree-two polynomial \(1-t^2/a^2\) already works. For m large the Chebyshev condition needs only k on the order of \((B/a)\log m\), rather than \((B/a)^2\log m\) for the elementary power polynomial. Thus without a collision, the determinant spread B/a of such a family must grow at least on the order of \(\sqrt m/\log m\).

This is a somewhat more flexible quantitative configuration target: no exact repeated determinant levels are needed; instead one needs many short-block formal cosets with controlled relative spread of their evaluated rational wedge products (after arbitrary nonzero scaling). The single-layer family t^j f still fails: its spread is already at least m−1 at equal scaling, and arbitrary rescaling cannot violate the proved rank test. No way to construct a large short-block family meeting these spread inequalities from global Springer uniqueness is presently known.
