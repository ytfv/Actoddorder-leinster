# Omitted-prime scale transfer and limitations of the arithmetic-prime-divisibility approach

Continue the finite-prime truncation branch. Let \(G=PSL_2(\mathbb Q)\), \(L=H_S\) full-rationally commensurated and NIU as in cc9344d/2390e9f, with finite nonempty control set S. Let \(B=G//L\), and let \(V=\overline L^B\) denote its canonical compact open point stabilizer. Let \(G_q=PSL_2(\mathbb Q_q)\), \(K_q=PSL_2(\mathbb Z_q)\).

The earlier result 4d47d66/ac672fa gives for every rational split nonidentity diagonal \(d=D(a)=\operatorname{diag}(a,a^{-1})\) the assertion \(s_B(d)=s_B(d^{-1})>1\). The new question was whether a prime q dividing a must divide the scale, so that infinitely many q would contradict finite local prime content of compactly generated B.

## 1. An exact product identity when an omitted prime is added

**Proposition.** For every prime \(q\notin S\), let
\[
 L_q=L\cap\{g\in G:g_q\in K_q\}.
\]
Then \(L_q\) is commensurated by G and
\[
 \boxed{G//L_q\ \cong\ B\times G_q}
\]
as a topological group, with the canonical rational map sent to the diagonal embedding.

**Proof.** The graph image of G in \(B\times G_q\) has dense individual projections. Let D denote its joint closure. The group
\[
 D_0=D\cap(V\times G_q)
\]
is closed. Its second projection is closed because V is compact, and contains the dense \(q\)-image of L (by the local density outside S). Hence it projects onto \(G_q\). Put
\[
 J=\{v\in V:(v,1)\in D_0\},\qquad V_0=\overline{\operatorname{pr}_B(D_0)}\le V.
\]
Then J is compact normal in \(V_0\): normality in the projected subgroup follows from conjugation in \(D_0\), and extends to its closure. There is a homomorphism
\[
 \theta:G_q\to V_0/J
\]
sending y to \(vJ\) for any \((v,y)\in D_0\); it is independent of the lift. It is continuous because the continuous surjective homomorphism \(D_0\to G_q\) is open by the locally compact sigma-compact open mapping theorem, and the composite map on \(D_0\) is continuous.

The target \(V_0/J\) is profinite, whereas \(G_q\) is infinite abstractly simple and has no nontrivial finite quotient. Therefore \(\theta\) is trivial. For each y its lift can be multiplied by \((v^{-1},1)\in D_0\) to obtain \((1,y)\), so \(D_0\) contains the entire pure local factor \(G_q\). Then D is a product and its B projection is all B: for each dense rational first coordinate, remove its second coordinate by the pure factor; closedness gives \(B\times\{1\}\). Hence \(D=B\times G_q\).

The compact open subgroup \(V\times K_q\) has rational preimage exactly \(L_q\), and so \(L_q\) is commensurated. Its normal core in the product is trivial (V is the core-free Schlichting stabilizer, and \(K_q\) has trivial core in simple \(G_q\)). The dense rational action on the cosets identifies its Schlichting completion with the product: the product acts faithfully with compact open stabilizer; the induced permutation topology agrees with its group topology by compactness on that stabilizer and openness of its cosets. This proves the claim. \(\square\)

The same construction can be iterated over any finite set \(F\) of primes outside S. Indeed \(L\) contains the congruence-dense integral subgroup \(\Lambda\) established in cc9344d. Its unilateral integrality restriction at previously adjoined primes still contains \(\Lambda\). For a new prime r, it is locally dense at r: the closure of L in the finite product over F and r contains the full compact integral product (from \(\Lambda\)), and each local projection is unbounded outside S. Conjugating each pure compact local factor by L gives an open unbounded local subgroup, hence the full local simple group. Thus the closure is the full product, and the preimage of compact opens at F still projects densely at r. Repeating the proposition yields
\[
 G//\left(L\cap\bigcap_{q\in F}\{g:g_q\in K_q\}\right)
 \;\cong\; B\times\prod_{q\in F}G_q.
\]

## 2. Scale accounting

For a product of tdlc groups the scale is multiplicative across the factors. This follows from the scale-minimization formula by taking compact open product minimizers (and equivalently from the formula using the module of the automorphism on the closure of the inverse contraction group). For \(G_q\), \(\operatorname{diag}(q,q^{-1})\) has scale \(q^2\) in both directions, since it scales one rational root parameter by \(q^2\) and the opposite by \(q^{-2}\). Thus the proposition gives the exact formula
\[
 \boxed{s_{G//L_q}(D(q))=q^2\,s_B(D(q)).}
\]

More generally, using the same elementary local computation,
\[
 s_{B\times\prod_{q\in F}G_q}(D(a))
 = s_B(D(a))\prod_{q\in F}q^{2|v_q(a)|}.
\]

This identifies precisely where the q-primary arithmetic contribution occurs when a formerly omitted prime is adjoined. The B-scale is the **other factor**; the added local scale can disappear entirely on passage back to B. Thus scale comparison with the enlarged completion cannot force q to divide \(s_B(D(q))\).

For q outside S, \(D(q)\) is bounded at all visible primes in S. The contraction closures associated to it lie in the invisible kernel, as proved in ac672fa. The Baumgartner–Willis scale formula (https://arxiv.org/abs/math/0302095 , Proposition 3.21(3)) computes its scale from their Haar modules, but those closures are nonlinear dynamical subgroups; no q-adic vector space structure of them has been proved. Their noncompactness alone does not determine any prescribed arithmetic prime divisor.

## 3. A countermodel to the local conjugation-relation inference

The bare scaling relation on a closed discrete rational root does not determine the prime factors of an ambient Willis scale, even when one imposes several geometric assumptions from the real problem.

Let q and r be distinct rational primes. Form the countable solvable group
\[
 A_0=\mathbb Q\rtimes\langle d_0\rangle,\qquad
 d_0u(t)d_0^{-1}=u(q^2t),
\]
where \(u(t)\) denotes the additive rational root. By the classical Higman–Neumann–Neumann embedding theorem (every countable group embeds in a 2-generated group; *Embedding theorems for groups*, J. London Math. Soc. 24 (1949), 247–254), choose a finitely generated discrete group E containing \(A_0\). Define
\[
 C=E\times PSL_2(\mathbb Q_r),\quad
 d'=(d_0,\operatorname{diag}(r,r^{-1})),\quad
 U=\{(u(t),1):t\in\mathbb Q\}.
\]

Then C is compactly generated, unimodular and one-ended (product of two noncompact compactly generated groups). U is closed discrete and divisible, and every root element is uniscalar (indeed every element of the discrete direct factor has scale 1). The exact rational conjugation law is
\[
 d'(u(t),1)d'^{-1}=(u(q^2 t),1).
\]
Nevertheless
\[
 s_C(d')=r^2>1,
\]
which is not divisible by q. Local prime content is finite: a compact open subgroup is \(\{1\}\times K_r\), and a small principal congruence subgroup is pro-r. Its noncompact contraction dynamics come entirely from the visible second factor, independent of the discrete root's scaling law. A simpler variant with the discrete Baumslag–Solitar group \(BS(1,q^2)\) has only q-power-divisible root group \(\mathbb Z[1/q]\), but already exhibits the same mismatch.

This is **not** a model of the entire Springer completion: it has no specified dense rational \(PSL_2(\mathbb Q)\) and no associated fully rationally commensurated NIU arithmetic subgroup. It only disproves deriving q-divisibility from the discrete-root scaling relation, uniscalarity of individual roots, compact generation, unimodularity, one-endedness and nonzero scale. It is necessary to use the missing rational-dense global structure to obtain any arithmetic prime-specific result.

## 4. Why tidy normalizers have not supplied arithmetic divisibility

The compact-open stabilizers and their finite intersection indices in B all have prime support inside a fixed finite set (up to choosing a core-free Cayley–Abels graph). Nevertheless a root \(E(q^{-n})\) can normalize a compact open subgroup different from the one normalized by \(E(1)\); the entire rational root group has no common tidy subgroup, as already proved in 4d47d66. Even when an automorphism acts on a compact pro-r group, its finite-order permutations of open subgroups can have prime orders other than r (finite automorphism groups of elementary abelian r-groups, or shifts permuting r-group factors). Thus q-power behavior of the rational conjugating automorphisms need not create q-primary intersection indices inside the compact group.

An actual q-divisibility proof would need an additional statement connecting the arithmetic scaling on the discrete root with the Haar-module scaling of the invisible contraction group, or imposing suitable simultaneous compact-open control that is not presently known. Standard scale restriction/quotient theory cannot do this: the rational root is discrete and its restricted automorphism scale is 1, while the local q-primary factor appears in the different completion of Section 1.

No primary theorem located bridges this gap. Finite local prime content remains a possible route to contradiction only if that additional arithmetic prime transfer is proved.
