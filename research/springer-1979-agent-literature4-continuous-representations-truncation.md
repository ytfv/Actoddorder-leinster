# Continuous finite-dimensional representations of the full-rational truncation completion

Work in the full-rational-commensurator branch. Let \(G=PSL_2(\mathbb Q)\), and \(L=H_S\) for the finite nonempty set S supplied by cc9344d, so L is commensurated by G, bounded at each prime in S and unbounded at every prime outside S. Let \(B=G//L\), with its canonical compact open point stabilizer \(\overline L\). The rational G embeds densely in B.

**Proposition.** Every continuous finite-dimensional representation of B over a nonarchimedean local field k is trivial in positive characteristic. In characteristic zero it is trivial unless the residue prime p of k belongs to S, and if p belongs to S it factors through the continuous local projection
\[
 q_p:B\longrightarrow PSL_2(\mathbb Q_p).
\]
In particular the intersection of kernels of **all continuous finite-dimensional representations over nonarchimedean local fields** is exactly
\[
 \ker\left(q_S:B\longrightarrow \prod_{p\in S}PSL_2(\mathbb Q_p)\right).
\]

## 1. The topology of the local projection

Let \(G_p=PSL_2(\mathbb Q_p)\), \(K_p=PSL_2(\mathbb Z_p)\), and
\[
 L_S^{\rm ar}=G\cap \prod_{p\in S}K_p .
\]
The finite product \(A_S=\prod_{p\in S}G_p\) is a Schlichting completion of G relative to \(L_S^{\rm ar}\): rational G is dense by weak/strong approximation, its intersection with the product compact open subgroup is exactly \(L_S^{\rm ar}\), and that compact open subgroup has trivial normal core (each local projective group is centerless simple). The induced permutation action on its cosets identifies the topology because the compact open group embeds homeomorphically into the Hausdorff permutation group, and generated cosets are open.

The inclusion \(L\le L_S^{\rm ar}\) gives the continuous open surjection \(q_S:B\to A_S\) by Schlichting descent (Fisher–Mj–van Limbeek, https://arxiv.org/pdf/2202.04027 , Proposition 2.11; see also its explicit use in b0887e6c). Its restriction to rational G is the usual diagonal embedding. Surjectivity can also be checked directly in this branch: \(L\) contains the congruence-dense integral \(\Lambda\) (automatic density proved in cc9344d), so the compact point stabilizer maps onto \(\prod_{p\in S}K_p\); the image therefore is open and contains dense rational G, hence is all \(A_S\). Individual \(q_p\) are continuous surjections. No assertion of density of H itself in B is needed.

## 2. All characteristic-zero abstract rational representations are algebraic

Let \(\beta:G\to GL_d(k)\) be any abstract homomorphism, with k a nonarchimedean local field. Precompose with \(SL_2(\mathbb Q)\to G\). For a rational upper root \(E(t)\), conjugation by \(\operatorname{diag}(n,n^{-1})\) sends it to \(E(n^2t)\). Consequently the eigenvalue multiset of \(\beta(E(t))\) is invariant under taking \(n^2\)-th powers for every positive integer n. A non-root-of-unity eigenvalue would yield infinitely many distinct powers in a finite multiset. Taking n divisible by the orders of all eigenvalues then forces each eigenvalue to be 1. The same argument applies to lower roots.

If k has characteristic \(\ell>0\), every such unipotent matrix has exponent dividing \(\ell^a\) for some a depending only on d. Since \(\mathbb Q\) is divisible by \(\ell^a\), the images of both rational root groups are trivial. Those groups generate G, proving triviality of \(\beta\).

If k has characteristic zero, logarithms and exponentials of unipotent/nilpotent matrices are finite polynomials. Additivity of logarithm on commuting unipotent matrices gives
\[
 \beta(E(t))=\exp(tX),\quad \beta(F(t))=\exp(tY),\qquad
 X=\log\beta(E(1)),\quad Y=\log\beta(F(1)).
\]
Define polynomial maps \(U(t)=\exp(tX)\), \(V(t)=\exp(tY)\) for all \(t\in k\). For \(a\in k^\times\), set
\[
 W(a)=U(a)V(-a^{-1})U(a),\qquad D(a)=W(a)W(1)^{-1}.
\]
These match \(\beta\) on the corresponding rational Weyl and diagonal words because \(E(a)F(-a^{-1})E(a)=\left(\begin{smallmatrix}0&a\\-a^{-1}&0\end{smallmatrix}\right)\).

For \(g=\left(\begin{smallmatrix}a&b\\c&d\end{smallmatrix}\right)\) with \(a\ne0\), put
\[
 \widetilde\beta(g)=V(c/a)D(a)U(b/a).
\]
This is regular on the nonvanishing-a big cell with values in \(GL_d\), and agrees with \(\beta\) on its rational points by Gaussian elimination. On the nonvanishing-c chart use the same formula after left multiplication by the inverse of the fixed Weyl matrix \(w=\left(\begin{smallmatrix}0&1\\-1&0\end{smallmatrix}\right)\), namely \(\widetilde\beta(g)=W(1)\widetilde\beta(w^{-1}g)\). The formulas agree on the overlap because regular maps agreeing on its Zariski-dense rational points agree everywhere. These two open charts cover \(SL_2\) since the first column is nonzero. The glued regular map is an algebraic homomorphism
\[
 \widetilde\beta:SL_{2,k}\longrightarrow GL_{d,k}.
\]
Indeed the multiplicative law is an equality of regular maps on \(SL_{2,k}\times SL_{2,k}\), true on a Zariski-dense subset of rational pairs. Finally \(\widetilde\beta(-I)=I\), so it defines a continuous homomorphism on \(PSL_2(k)\), whose restriction to \(PSL_2(\mathbb Q)\) is \(\beta\).

This is a direct elementary extension argument specific to the rational group; it is not an assertion about arbitrary abstract representations of p-adic groups, nor about abstract representations of H.

## 3. Nontrivial algebraic representations detect every p-unbounded sequence

Let k have residue prime p; it is a finite extension of \(\mathbb Q_p\). If the representation in Section 2 is nontrivial, its restriction to the split diagonal torus has a nonzero integer weight: if all weights vanish, the torus acts trivially, so conjugation of \(E(t)\) and \(F(t)\) by the torus makes each root map constant, hence trivial. Equivalently the kernel of a nontrivial algebraic representation of \(SL_2\) cannot contain its split torus.

If \(g_i\) is p-unbounded in \(SL_2(\mathbb Q)\), choose a subsequence with p-adic Cartan decomposition
\[
 g_i=k_i\operatorname{diag}(p^{m_i},p^{-m_i})l_i,\qquad
 k_i,l_i\in SL_2(\mathbb Z_p),\quad m_i\to+\infty.
\]
The two integral sequences have images in a compact set under the algebraic map extended to \(SL_2(\mathbb Q_p)\). For the diagonal sequence the nonzero torus weight gives an eigenvalue \(p^{rm_i}\) for a nonzero integer r. The Weyl conjugation gives the opposite weight as well (or one may examine the inverse diagonal sequence), so the matrix sequence cannot have compact closure in \(GL_d(k)\). Multiplication by the two sequences in compact sets cannot restore compactness (if it did, multiply by their inverses). Thus \(\beta(g_i)\) is not precompact. Projectivization does not change the conclusion because the central element acts trivially.

## 4. Factorization

For a continuous representation \(\rho:B\to GL_d(k)\), restrict to densely embedded rational G, obtaining \(\beta\). If k has positive characteristic, Section 2 gives \(\beta=1\); continuity and density then give \(\rho=1\).

If k has characteristic zero and residue prime \(p\notin S\), L is p-unbounded. Since its closure in B is compact, its image under \(\rho\) is precompact. Section 3 forces \(\beta\) trivial, hence \(\rho\) trivial.

If \(p\in S\), the algebraic map \(\widetilde\beta\) supplied by Section 2, restricted to \(PSL_2(\mathbb Q_p)\), is continuous. The two continuous maps on B,
\[
 \rho,\qquad (\widetilde\beta|_{PSL_2(\mathbb Q_p)})\circ q_p,
\]
agree on dense rational G. They therefore agree on B. This proves the factorization.

Conversely the faithful three-dimensional adjoint representations of each \(PSL_2(\mathbb Q_p)\), composed with \(q_p\), are continuous finite-dimensional representations distinguishing the individual coordinates. Hence their joint kernel is \(\ker q_S\), proving the claimed equality of kernels.

**Limitation.** This result concerns **continuous** finite-dimensional representations of a particular totally disconnected completion of the full rational group. It does not identify the category of arbitrary abstract finite-dimensional representations of the hypothetical H, does not prove continuity of any such representation, and does not imply that the kernel vanishes. A nonlinear kernel can be invisible to all these representations.

## 5. Audit of the previous kernel result

The non-elementary/nonlinear adelic-kernel proof in d4a60dd1 is independent of this factorization. Its essential ingredients check as follows.

* The residual quotient \(N/\operatorname{Res}(N)\) is compactly generated and residually discrete; Caprace–Monod Corollary 4.1 supplies a compact open normal subgroup. Its C-conjugates are normal subgroups of the residual quotient, so finite products really are compact subgroups. The open locally elliptic union has finite index by the already proved C-compatible finite-discrete-quotient result b0887e6c. A finite-index subgroup of a compactly generated locally compact group is compactly generated; its compact generating set lies in one compact group of the directed open union. Thus the residual quotient is compact. This gives the hypothesis of Caprace–Monod Theorem F/Corollary G (https://arxiv.org/pdf/0811.4101 ) exactly; the core has no nontrivial compact/discrete quotient. Wesolek Lemma 4.12 (https://arxiv.org/pdf/1405.4851 ) then excludes elementary rank via \(\xi(M)=\xi(\operatorname{Res}(M))+1\).
* Caprace–Monod Theorem A(iii) applied to the core M produces a cocompact subgroup with finitely many noncompact simple quotients. Since M has no compact quotient, that cocompact normal subgroup is M. Their finitely many kernels are C-invariant because G acts trivially on a finite set and the setwise stabilizers are closed in C. No claim that arbitrary quotient kernels are C-invariant is required.
* The characteristic-zero kernel exclusion uses a genuine continuous adjoint representation induced by conjugation of the p-adic Lie kernel; the rational boundedness argument in Sections 2–3 is stronger than the earlier bounded-length calculation. Its derivative-trivial kernel has an abelian open subgroup by uniqueness of p-power roots in a uniform pro-p subgroup. The resulting quotient continuously injects into a compact profinite linear group, and Wesolek Theorem 1.3(2) explicitly allows continuous injections even with nonclosed image.
* Positive-characteristic local linearity is ruled out by Caprace–Stulemeijer Corollary 1.2 and Pink's theorem (https://arxiv.org/pdf/1409.8184 , Corollary 1.2 and Theorem 4.2). Passing from the central quotient of the simply connected local group to small compact open lifts is legitimate since its center is finite and sufficiently small compact opens avoid it; uniqueness on overlaps ensures the field-automorphism map is well defined. Its target is residually finite by its actions on finite valuation-ring quotients. The remaining algebraic diagram quotient is finite and all positive-characteristic linear maps from G are trivial by Section 2. The same reasoning applies to each C-invariant canonical simple quotient, excluding local linearity there too.

No missing mathematical hypothesis was identified in these arguments. The results remain conditional restrictions on the full-rational-commensurator NIU branch, not a proof that such a completion cannot exist.
