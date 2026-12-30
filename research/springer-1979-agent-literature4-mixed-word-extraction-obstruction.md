# Mixed-word extraction from rational near-identity elements is impossible in fixed finite terms

This directly addresses the proposed escape from the Bruhat topology obstruction cbfb1a2. Let \(G=PSL_2(\mathbb Q)\). For an element \(g\in G\), the squared trace \(T(g)=\operatorname{tr}(\widetilde g)^2\) is independent of its lift to \(SL_2(\mathbb Q)\). The unipotent cone including the identity is the Zariski-closed subset \(T(g)=4\).

## 1. A mixed-word trace theorem in rational projective rank one

**Theorem.** Let \(w\in G*F_m\) be a mixed word in m variables, with constants in G. The squared trace of the induced map \(w:G^m\to G\) is constant if and only if w is conjugate, **in the free product \(G*F_m\)**, to a constant element of G.

In particular, if \(w(1,\ldots,1)=1\) and all its values are projectively unipotent, then w is the trivial element of the free product. This also holds if those values are known only on a Zariski-dense subset of \(G^m\).

**Proof.** If w is conjugate to a constant the trace claim is immediate. For the converse replace w by a cyclically reduced conjugate in the free product; this does not change the squared trace upon evaluation. If this cyclically reduced conjugate lies in \(F_m\), cyclically reduce it as a free word as well.

If it is not a constant, write it cyclically as
\[
 v=x_{i_1}^{\epsilon_1}c_1 x_{i_2}^{\epsilon_2}c_2\cdots
 x_{i_r}^{\epsilon_r}c_r,\qquad \epsilon_j\in\{+1,-1\},\quad r>0,
\]
where each intervening constant \(c_j\in G\) is allowed to be identity inside a free-word syllable. There is no cyclically adjacent occurrence of opposite signs of the same variable separated only by the identity: that would be a cancellation. For a pure variable word take all \(c_j=1\), including the final one.

For each of the m variables choose a pair of distinct rational projective lines \(\ell_i^+,\ell_i^-\), and choose \(h_i\in GL_2(\mathbb Q)\) carrying standard coordinate lines to them. Let \(P_i^\epsilon\) be the rank-one projector onto \(\ell_i^\epsilon\) along \(\ell_i^{-\epsilon}\).

Choose these line pairs so that, for every cyclic adjacency j,
\[
 c_j\ell_{i_{j+1}}^{\epsilon_{j+1}}
 \ne \ell_{i_j}^{-\epsilon_j}.
\]
This is possible: each requirement excludes a proper algebraic subset in the product of projective-line parameter spaces. When the two line variables themselves are the same, the only way the requirement would be identically impossible is if \(c_j=1\) and the adjacent letters were opposite signs of the same variable, precisely the forbidden cancellation. If \(c_j\ne1\), its fixed projective points form a proper finite subset, so it causes no identically impossible condition. All other line-equality restrictions likewise are proper. There are finitely many, and rational points are Zariski dense in that product, so rational choices exist avoiding their union.

Now substitute, for real rational t tending to \(+\infty\),
\[
 x_i(t)=h_i\operatorname{diag}(t,t^{-1})h_i^{-1}\in SL_2(\mathbb Q).
\]
Choose arbitrary determinant-one lifts of each \(c_j\). Then
\[
 x_i(t)^\epsilon=tP_i^\epsilon+t^{-1}P_i^{-\epsilon}.
\]
The trace of the evaluated cyclic word is a Laurent polynomial in t. Its coefficient at the largest possible exponent \(r\) is
\[
 \operatorname{tr}\big(P_{i_1}^{\epsilon_1}c_1P_{i_2}^{\epsilon_2}c_2
 \cdots P_{i_r}^{\epsilon_r}c_r\big).
\]
Writing each projector as a column spanning its range times a row whose kernel is the opposite line, this coefficient is the cyclic product of the corresponding scalar transitions. The chosen line inequalities make every scalar factor nonzero. Hence \(\operatorname{tr}(v(x_1(t),\ldots,x_m(t)))\) is unbounded as \(t\to+\infty\). Its square cannot be constant. Changing determinant-one constant lifts affects at most the sign of the trace, not the square.

Thus the only constant-squared-trace words are free-product conjugates of constants. If \(w(1,\ldots,1)=1\), any such constant must be identity, since evaluation at the identity tuple conjugates that constant by a group element. Finally mixed word maps and squared trace are algebraic regular maps on the projective algebraic group, so equality on a Zariski-dense subset extends to the full group. \(\square\)

This proof is entirely elementary (generic rank-one projectors and free-product normal form). In particular it proves the absence of nontrivial mixed identities in this group, not just ordinary word identities. The strongest conclusion needed here is **constant squared trace**, which is more than absence of mixed identities.

## 2. No finite predetermined or finite-branch word extraction works

Return to the full-rational-commensurator NIU branch. In the Schlichting topology on \(G\) with compact open rational preimage \(L=H_S\), every identity neighborhood contains a finite-index subgroup of L (finite intersections of conjugates of L form the stabilizer neighborhood basis). Since L is infinite and commensurated by the Zariski dense full rational group, it is Zariski dense, and every finite-index subgroup of it is Zariski dense. Thus **every rational identity neighborhood is Zariski dense**. The same is true for products of independently varying neighborhood variables.

Suppose \(w_1,\ldots,w_k\in G*F_m\) are finitely many proposed output words with \(w_j(1,\ldots,1)=1\). Composition of finitely many fixed group operations, inversions, powers, conjugations and fixed rational constant insertions gives exactly such mixed words. Finite case splits, even if branches are chosen by arbitrary predicates, still have finitely many possible output words.

For any identity neighborhood \(O\) in \(G^m\), there exists a tuple in O at which **every nontrivial \(w_j\) has squared trace different from 4**, while trivial words evaluate to identity at every tuple. Indeed by Section 1 each nontrivial word has a proper Zariski-closed locus \(T(w_j)=4\), and a finite union of these cannot contain the Zariski-dense neighborhood. We can choose a tuple not identically identity, by avoiding that additional proper closed subset. In particular no such finite collection can guarantee a nonidentity unipotent output on every nonidentity input arbitrarily close to identity, even if the root subgroup of the output is allowed to depend on the input.

For extraction into a **fixed rational root subgroup** \(U\), one can also normalize arbitrary words not satisfying \(w(1,\ldots,1)=1\). If \(w_j(1,\ldots,1)\notin U\), continuity and closedness of U exclude U outputs on a small neighborhood. If \(w_j(1,\ldots,1)\in U\), replace the output by \(w_j(1,\ldots,1)^{-1}w_j\); whenever the original value is in U the normalized value lies in U and tends to identity. Constant words then give only the identity normalized output, and nonconstant possibilities are excluded as above. Thus finite mixed words cannot yield nontrivial **small** rational-root elements in the proposed manner.

This defeats a strategy of forcing discreteness using a finite word extractor and the discreteness of the root subgroup. It does not defeat arbitrarily long input-dependent words, a countably infinite menu of words, or auxiliary choices satisfying existential equations which are not themselves fixed word functions. Those are different mathematical claims.

## 3. Literature and exact scope

* Gordeev–Kunyavskii–Plotkin, *Word maps, word maps with constants and representation varieties of one-relator groups*, https://arxiv.org/pdf/1801.00379 , Section 1, records absence of nontrivial identities with constants for simple type A over algebraically closed fields. Their general dominance theorem is for generic choices of constants, not every specified rational tuple.
* Gordeev–Kunyavskii–Plotkin, *Word maps on perfect algebraic groups*, https://arxiv.org/pdf/1801.00381 , Section 5.3–5.5, discusses mixed identities and quotient/class images. One must not assume that a mixed word map with constants is dominant in the group: a conjugate of a constant is a basic counterexample.
* Jacob–Rani, *Dominance and surjectivity of word maps with a single constant*, submitted December 28, 2026, https://arxiv.org/abs/2612.44346 , establishes full dominance on \(SL_2(\mathbb C)\) for a particular one-constant family exactly when the constant-free product word is nontrivial. This is recent but not a theorem about arbitrary mixed words with many constants or arbitrary completion topologies.
* The trace-leading projector argument above supplies directly the needed constant-squared-trace exclusion over rational rank one, rather than invoking a generic dominance statement.

**Remaining gap:** the escaping Bruhat sequences of cbfb1a2 cannot be ruled out by any finite predetermined mixed-word extractor. One would need a genuinely different operation: continuous existential coordinate selection, uniform compactness of a solution set, a suitable closedness theorem for the Bruhat product, or additional relations involving H itself. The theorem does not imply such a selection is impossible, nor establish discreteness of the completion, nor solve Springer.


## 4. Baire obstruction to extending existential rational coordinates

There is a separate precise result for existentially chosen root parameters, even without a finite menu of output words.

Every nonconstant rational map \(f:G\dashrightarrow U\) into a fixed rational root group is **nowhere continuous on its domain** for the rational Schlichting topology and the discrete topology of U. Indeed continuity at one rational point would make f constant on a rational neighborhood inside its algebraic domain. That neighborhood is Zariski dense, so the rational map would be constant globally. This applies in particular to nonconstant Gaussian coordinate functions followed by their rational root parametrization.

For an existential relation on the completion B, suppose the auxiliary variables range over finitely many rational root subgroups (or any countable set of rational tuples). For each fixed tuple of auxiliary values, assume at least one of the required group equations becomes a nontrivial element of \(G*F_m\) in the remaining input variables. Then the set of inputs \(b\in B^m\) satisfying the existential relation is **meagre**.

Indeed for any fixed nontrivial mixed word \(v\in G*F_m\), the solution set \(v(b)=1\) is closed by continuity of operations on B. It has empty interior: otherwise its intersection with rational tuples would contain a nonempty rational open set, which is Zariski dense, so v would be a mixed identity of G, contrary to Section 1. For each auxiliary tuple the required solution set therefore lies in a closed nowhere dense set. The union over the countably many auxiliary tuples is meagre. Additional inequations or finite predicates only shrink the relevant sets.

Consequently a genuinely algebraic existential selection of rational root coordinates cannot be a total relation on a nonempty open subset of the completion B. It may be total on the **countable dense rational subgroup alone** (the usual rational Gauss decomposition is such a relation), which is compatible with meagreness in B. This difference is why the observation is a topology obstruction, not a contradiction.

A related exact genericity consequence is worth recording. Since G is countable, for every finite m the set of \(b=(b_1,\ldots,b_m)\in B^m\) such that the natural evaluation homomorphism
\[
 G*F_m\longrightarrow B,\qquad x_i\longmapsto b_i
\]
is injective is comeagre: intersect the complements of the closed nowhere dense solution sets of all nontrivial mixed words. In particular one can find such independent tuples even in products of compact open neighborhoods. This uses only the mixed-word theorem, local rational Zariski density, and the Baire property of the locally compact completion. It is not surprising for familiar p-adic matrix completions either and does not distinguish the hypothetical completion on its own. It explicitly shows why compactness of the completion cannot force a fixed algebraic relation over the dense rational constants.
