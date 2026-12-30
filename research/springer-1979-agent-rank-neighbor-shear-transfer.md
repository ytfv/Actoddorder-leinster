# Short-alternation target: cancellation-safe expression transfer

Status: new equivalent/sufficient expression targets for the user-selected fixed-F sublogarithmic alternation criterion; no construction of the requisite short expressions. Let F≤H be a single finitely generated real-dense subgroup with fixed finite symmetric alphabet, W=W_n(1)=V(n)U(1)V(−n). Work in the free product P=F*<t>, evaluated by t↦W. For a reduced word z∈P let b(z) denote the maximum word length of its F-syllables (zero if none). As in the main short-alternation note, a nontrivial cyclically reduced mixed kernel word gives an allowed relation, and doubling deals with a projective sign if necessary.

## 1. Finite concatenation does not amplify the maximal syllable unpredictably

For reduced words z₁,…,z_m in F*<t>, normal-form reduction of their product has maximal F-syllable length at most sum b(z_i). To see this for two words, cancel matching inverse suffix/prefix syllables until no more cancellation is possible. At the sole new boundary at most one F-syllable is a product of one syllable from each word, with word length at most the sum; if that product is identity it cancels and the process continues until the eventual sole merged boundary. Induct on m. Cyclic reduction/conjugation changes this maximum by at most a factor of two, for the same reason (cancel inverse ends, eventually at most one merge).

Thus substituting an expression with sublogarithmic maximal F-syllable length a bounded number of times into a fixed identity produces a relation with sublogarithmic maximal F-syllable length, provided the substituted relation is not already formally trivial in P. The number of F/W blocks in the substituted expression is unrestricted. The next two criteria guarantee the needed nontriviality by the exponent homomorphism P→Z (F→0,t→1), rather than assuming cancellation harmless.

## 2. Neighboring-shear expression criterion

Suppose along an unbounded sequence of positive integers n there is a word x_n∈P evaluating to W_{n+1}(1), with b(x_n)=o(log n). Then the selected criterion follows.

Indeed in the determinant-one basis (v_n,v_{n+1}) with v_j=(1,j)^T, the two respective shears are U(1),V(−1) (the determinant of the two vectors is one). Direct multiplication gives the actual identities
  (W_n(1) W_{n+1}(1))^6=I,
  (W_n(1) W_{n+1}(1) W_n(1))^4=I.
Both (t x_n)^6 and (t x_n t)^4 are therefore kernel words in P. If both were trivial as abstract words, the exponent homomorphism would give both 1+exp(x_n)=0 and 2+exp(x_n)=0, impossible. At least one is a nontrivial kernel word. It cannot cyclically reduce into F or <t>, since both embed faithfully in the matrix group. By section 1 its cyclically reduced mixed word has maximal F-syllable length O(b(x_n))=o(log n). This gives the desired contradiction to the NIU height lower bound.

In particular a sublogarithmic expression for the fixed external V(1) in <F,W_n> suffices, by conjugating W_n with it to get W_{n+1}. This criterion only needs one short expression relating consecutive arithmetic markings, not short presentations of the enlarged group.

## 3. Any fixed external lower shear expression suffices

More generally suppose for a fixed rational s≠0 and along unbounded n there exists x_n∈P evaluating to the fixed external lower shear V(s), with b(x_n)=o(log n). This also implies the selected criterion, even if s is not a reciprocal integer.

Let F'=⟨F,V(s)⟩ (not assumed contained in H). It is finitely generated real dense and has a nonidentity unipotent. Pick an elliptic rational-trace element of F with trace strictly between 0 and1, and a prime p dividing its denominator. Its powers give unboundedness at p by the trace recurrence. Wang's arithmeticity theorem, as used in the main short-alternation note, gives lower shears V(q/p^j) in F' for some integer q>0 and all j≥0 (clear the rational conjugation and congruence level). Fix j large such that x=q/p^j satisfies 0<x<1. Represent V(−x) by one fixed word B in the alphabet F∪{V(s)^{±1}}.

The subgroup L₀=⟨U(1),V(−x)⟩ is real dense: the product has rational trace 2−x strictly between1 and2, so elliptic of infinite order, and the shear conjugates its compact circle to a different circle. It is unbounded at p by the denominator of the same trace, and contains a unipotent. Wang gives U(q'/p^j)∈L₀ for all j with one positive integer q'. Taking j sufficiently large relative to v_p(q'), and combining its parameter with integral powers of U(1) by Bézout, gives U(1/p)∈L₀. Thus there is one fixed word Y in U(1),V(−x) evaluating to U(1/p).

Conjugating by V(n) leaves V(−x) unchanged and turns U(1) into W_n(1), so the word Y_n in W_n(1),V(−x) evaluates to W_n(1/p). Replace V(−x) by the fixed word B in F,V(s) and replace V(s) by x_n. This gives a word y_n∈P evaluating to the pth root W_n(1/p). The actual kernel relation y_n^p t^(−1) is nontrivial in P, because its exponent is p·exp(y_n)−1≠0. Its maximal F-block length is O_F,s,Y(b(x_n)+1) by finite concatenation, and after cyclic reduction it remains mixed with sublogarithmic syllables. Therefore the selected short-alternation criterion follows.

This argument extends to any fixed external matrix g such that the enlarged fixed F'=⟨F,g⟩ is real dense and has a nonidentity unipotent: a sublog expression of g allows substitution into the same fixed lower-shear word and pth-root certificate.

## 4. Short membership of a fixed element of H outside F

Another sufficient expression criterion is a fixed g∈(H∩Γ_T)\F and sublogarithmic words x_n in F*<t> evaluating to g. Enlarge the fixed alphabet by g (which remains in H). The word x_n g⁻¹ is nontrivial in the new free product: if x_n has a t-syllable, appending g⁻¹ cannot remove it; if it does not, it evaluates to an element of F, contrary to g∉F. Its maximal syllable length grows at most by one at the final boundary. Hence it gives the same desired criterion.

## 5. Why arithmetic marking and finite-core pinning have not yet provided the expression

For fixed arithmetic support T, equality Γ_T=⟨F,W_n⟩ gives these expressions with no bound on maximal F-block length. Bounded generation by elementary matrices bounds a number of root factors with rational parameters, not lengths in the fixed F alphabet, and roots in the moving v_n basis are not automatically integral powers of W_n. Finite presentation of Γ_T and finite-core character pinning give polynomial constraints or finitely many relators for each marking, but no uniform control on lengths of maximal F syllables in those relators. A polynomial trace identity cannot be converted merely by Cayley–Hamilton into one group-word equality; expansion of long F matrices into a fixed vector-space basis produces sums of word matrices, not an identity of a shorter word.

Even a nonzero-exponent relation (available because the arithmetic group has finite abelianization) only shows a power of W_n is in the image of a product of conjugate F copies W_n^k F W_n^-k. Decomposing each F word into individual generators may give adjacent equal conjugation exponents, which remerge into arbitrarily long F syllables. No actual mechanism controlling these runs has been obtained.

The external-shear expression criteria in sections 2–4 isolate a possible positive quantitative target distinct from bounding full arithmetic presentations. If such a sublog expression could be forced for one fixed lower shear, one neighboring external shear, or one fixed element of H outside F, the robust exponent obstruction guarantees a genuinely nontrivial short relation. Neither local profinite density nor current full-Springer finite-core character pinning has been shown to force one. The finite alphabet remains fixed throughout, and no result is claimed from varying it with n.
