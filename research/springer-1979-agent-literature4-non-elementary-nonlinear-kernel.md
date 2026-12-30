# Completion kernel: non-elementarity, simple quotient, and exclusion of local linearity

This note continues the full rational commensurator branch. Use projective notation \(G=PSL_2(\mathbb Q)\), \(\Gamma=PSL_2(\mathbb Z)\), \(C=G//\Lambda\), and the adelic quotient \(q:C\to A=\prod_p'PSL_2(\mathbb Q_p)\). The kernel \(N=\ker q\) is noncompact, compactly generated, closed normal in C, and contained in \(\overline{\Gamma}^{C}\), by b0887e6c. That note also proves that any quotient \(N/J\) which is discrete, for \(J\le N\) closed normal in C, is finite. We now strengthen this necessary condition.

## 1. Every discrete quotient of N is finite, even without C-invariance

Let \(R=N/\operatorname{Res}(N)\), where the discrete residual is the intersection of all open normal subgroups. This quotient is compactly generated and residually discrete. By Caprace–Monod, *Decomposing locally compact groups into simple pieces*, https://arxiv.org/pdf/0811.4101 , Corollary 4.1, R admits a compact open normal subgroup V.

The C-conjugates of V are compact open normal subgroups of R, since \(\operatorname{Res}(N)\) is characteristic in N. Their finite products form a directed family of compact subgroups. Let L be their union. It is open (hence closed), normal in C in the quotient sense, and locally elliptic. Thus \(R/L\) is a discrete quotient of N by a C-normal subgroup, and is finite by b0887e6c.

Consequently L has finite index in the compactly generated R, hence is compactly generated. A compactly generated locally elliptic group is compact: since the directed union is by open compact subgroups, one of those contains any chosen compact generating set. Therefore L and then R are compact.

Any discrete quotient of N kills \(\operatorname{Res}(N)\), so is a quotient of compact R and finite. This removes the C-invariance requirement from the earlier discrete quotient conclusion.

## 2. Non-elementarity and a noncompact simple section

Set \(M=\operatorname{Res}(N)\). Caprace–Monod's same paper, Theorem F and Corollary G, now apply exactly: M is characteristic, cocompact, compactly generated and has no nontrivial compact or discrete quotient. M is noncompact because N is noncompact and the quotient is compact. In particular \(\operatorname{Res}(M)=M\).

Wesolek's elementary class comprises tdlc second-countable groups built from profinite and discrete groups under extensions and directed unions of open subgroups. For nontrivial compactly generated elementary M his decomposition rank satisfies
\[
 \xi(M)=\xi(\operatorname{Res}(M))+1
\]
(Wesolek, *Elementary totally disconnected locally compact groups*, https://arxiv.org/pdf/1405.4851 , Lemma 4.12). Since \(\operatorname{Res}(M)=M\), this is impossible. Consequently M is non-elementary and so is N (the elementary class is closed under taking closed subgroups, Theorem 1.3).

In particular N cannot have a solvable open subgroup (Wesolek Theorem 1.11), cannot be [A]-regular (Theorem 1.12), and cannot be locally elliptic or compact-by-discrete.

There is also an exact positive structural consequence of Caprace–Monod, Theorem A(iii) combined with Corollary G: applying Theorem A to M, its cocompact normal subgroup must equal M (because M has no nontrivial compact quotient). Thus M itself has finitely many noncompact topologically simple Hausdorff quotients, all compactly generated and nondiscrete. Here finiteness means finitely many distinct corresponding maximal closed normal subgroups, as in Theorem A's proof. Conjugation by C permutes this finite set of kernels since M is characteristic in N. The dense rational simple G has trivial permutation action; stabilizers of the closed kernels are closed in C, so all C preserves each kernel. Consequently **each of these simple quotients is compatible with the entire C-action**. This is stronger than the existence of an arbitrary simple section.

## 3. Elementary rational representation bound

The following useful lemma applies to any finite-dimensional abstract representation \(\rho:PSL_2(\mathbb Q)\to GL_d(k)\) over a nonarchimedean local field k.

For each \(t\in\mathbb Q\), \(E(t)\) is rationally conjugate to \(E(n^2t)\) for every positive integer n. Thus the eigenvalue multiset of \(\rho(E(t))\) is invariant under taking \(n^2\)-th powers. This forces every eigenvalue to be a root of unity (otherwise the powers of a non-root-of-unity yield infinitely many distinct values), and choosing n divisible by all their orders forces all eigenvalues to equal 1. Similarly every lower root image is unipotent.

If k has positive characteristic p, such unipotent matrices have exponent dividing one fixed power of p depending only on d. But the additive rational root groups are divisible, in particular divisible by that power of p. Their images are trivial, hence \(\rho\) is trivial because the two root subgroups generate G.

If k has characteristic zero, the unipotent logarithm is a finite polynomial and additive on commuting unipotents. Therefore
\[
 \rho(E(t))=\exp(tX),\qquad \rho(F(t))=\exp(tY)
\]
where \(X=\log \rho(E(1)), Y=\log\rho(F(1))\) are nilpotent. These are polynomials in t and are uniformly bounded for rational t integral at the residue prime of k. Every integral determinant-one matrix has a uniformly bounded length root factorization with rational coefficients integral at that prime: one of the entries in its first column is a p-adic unit, interchange rows by a fixed Weyl word if necessary, and use Gaussian elimination
\[
 \begin{pmatrix}a&b\\c&d\end{pmatrix}
 =F(c/a)\operatorname{diag}(a,a^{-1}) E(b/a).
\]
The diagonal is a product of two Weyl words (each three root factors) with parameters a and \(a^{-1}\), which are p-integral. This proves that \(\rho(\Gamma)\) is bounded (has compact closure in \(GL_d(k)\); inverses satisfy the same bound). No abstract Borel–Tits theorem is needed for this assertion.

## 4. The kernel cannot be p-adic analytic

Suppose N is a p-adic Lie group. The conjugation action of C induces a continuous representation \(C\to GL(\operatorname{Lie}N)\). Continuity of the derivative can be checked directly: choose a basis of sufficiently small vectors \(v_i\) in a log chart around identity in N. For c sufficiently close to identity, conjugates of \(\exp v_i\) remain in that chart. Taking their \(p^n\)-th powers and logarithms shows
\[
 d(\operatorname{Int}(c)|_N)v_i=\log(c\exp(v_i)c^{-1}),
\]
so the derivative varies continuously.

Restriction to dense rational G is a finite-dimensional abstract representation. Section 3 implies the derivative image of \(\Gamma\) is bounded. Since \(N\subset\overline\Gamma^C\), the derivative image of N is precompact as well.

Let J denote the closed kernel of the adjoint representation of N. Every element of J centralizes some open subgroup of N (an analytic automorphism with identity derivative is identity locally). Choose a compact torsion-free uniform pro-p subgroup U of N. If \(j\in J\cap U\) and \(x\in U\), then \(x^{p^n}\) lies in an open subgroup centralized by j for sufficiently large n. Since both \(jxj^{-1}\) and x are in U and have the same \(p^n\)-th power, uniqueness of p-power roots in U gives \(jxj^{-1}=x\). Hence \(J\cap U\) is abelian, so J is locally abelian and elementary.

The quotient N/J admits a continuous injective homomorphism into the compact profinite linear closure of the adjoint image. Wesolek's Theorem 1.3(2) says a tdlcsc group continuously injecting into an elementary group is elementary, even if the image is not closed. Thus N/J is elementary, implying N elementary, contradiction.

This already excludes a compact open subgroup linear over any characteristic-zero nonarchimedean local field, by the closed subgroup theorem.

## 5. The kernel cannot be locally linear in positive characteristic either

In fact the obstruction extends to local linearity over **any** nonarchimedean local field. Suppose N has a compact open subgroup continuously linearly represented over a local field k of positive characteristic.

Use Caprace–Stulemeijer, *Totally disconnected locally compact groups with a linear open subgroup*, https://arxiv.org/pdf/1409.8184 , Corollary 1.2. It yields a characteristic elementary subgroup \(E\lhd N\), a characteristic finite-index open subgroup \(N_0\), and a finite set of minimal nontrivial closed normal subgroups of \(N_0/E\), each a noncompact topologically simple algebraic group over a local field of the same characteristic as k; their product has elementary quotient. There must be at least one such factor because N is not elementary.

Conjugation by rational G permutes this finite set, necessarily trivially. Since the stabilizer of each closed subgroup is closed in C and G is dense, every factor \(T\) is C-invariant, with a continuous conjugation map \(C\to\operatorname{Aut}_{cts}(T)\).

Here \(T=H(k')/Z(H(k'))\) with H simply connected absolutely simple isotropic over the local field \(k'\) of positive characteristic. Every continuous automorphism of T is induced by an algebraic isomorphism of H over a unique topological automorphism of \(k'\). To justify this exact assertion for the central quotient, restrict the automorphism to sufficiently small compact open subgroups over which the central quotient map is injective in the source and target, and apply Pink's Corollary 0.3 (stated in Caprace–Stulemeijer Theorem 4.2, with Corollary 4.3). It supplies an algebraic isomorphism over a unique field automorphism, lifting the local isomorphism. The resulting automorphism of T agrees with the original on an open subgroup; they then agree globally, since their discrepancy at an arbitrary element centralizes an open subgroup, Zariski dense in the adjoint algebraic group. Uniqueness on open restrictions ensures that the associated field automorphism is a homomorphism on the automorphism group of T.

The group of topological automorphisms of \(k'\) is abstractly residually finite: every such automorphism preserves the valuation ring and powers of its maximal ideal, hence acts on all finite residue rings, and those actions separate automorphisms. Therefore rational G has trivial image in it. Consequently the G-action on T uses only algebraic automorphisms over \(k'\). The algebraic diagram quotient is finite, so the action of G also has trivial diagram image and lies in the inner adjoint algebraic group, a linear algebraic group over \(k'\) (or its algebraic closure, of the same characteristic). Section 3 shows its action is trivial. By continuity and density all C acts trivially on T, contradicting the inner conjugation action of \(N_0/E\) on its nonabelian simple factor T.

Thus N is not locally linear in positive characteristic either. Together with Section 4:
\[
 \boxed{N\text{ is non-elementary, not locally linear over any nonarchimedean local field,
 and }\operatorname{Res}(N)\text{ is a noncompact characteristic cocompact core.}}
\]

## 6. Why these restrictions do not yet give a contradiction

Caprace–Monod give a finite set of simple quotients of the core, and the preceding argument makes their kernels C-invariant. Each quotient T must itself be nonlinear locally: if it were locally linear, Caprace–Stulemeijer Corollary 1.4 would identify it as a noncompact simple algebraic group over a local field. In positive characteristic, the same Pink/field-automorphism argument of Section 5 makes the G-action trivial, contradicting the inner M-action. In characteristic zero, it makes the G-action algebraic and inner, so Section 3 bounds the image of \(\Gamma\) in the adjoint algebraic group. Its compact closure acts continuously on T; all \(M\subset\overline\Gamma\) then acts through a compact group of automorphisms. But the image of M on T is the entire inner automorphism group of the noncompact simple algebraic T, which embeds as a closed subgroup of its automorphism group (Caprace–Stulemeijer Proposition 2.1 and Proposition 4.10, and their application in the proof of Theorem 5.1). Contradiction. Thus even the finitely many canonical simple quotients are nonlinear locally. If N were amenable then any of these quotients would be an amenable nondiscrete compactly generated topologically simple tdlc group, a separate unresolved existence question; this implication does not show N nonamenable. No theorem cited here forces these quotients to be locally linear. There are compactly generated topologically simple nonlinear tdlc groups with finite valency Cayley–Abels graphs; finite local prime content alone is not a linearity theorem. Nor does non-elementarity imply nonamenability by any applicable general theorem; do not infer that. The recent discussion of elementary amenable counterexamples is not needed for our proof. The local-analytic exclusions rely on actual linear compact-open structure, not merely on the bounded prime set of finite graph stabilizers.

The unresolved step is to prove that the special arithmetic origin of this kernel, or the uniqueness of finite-dimensional irreducibles of H, excludes the remaining nonlinear non-elementary possibility. No such primary theorem was located.
