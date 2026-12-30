# Audit of finite-prime action and exclusion of its real-nondiscrete branch

Follow-up to cc9344d. Continue projectively (\(G=PSL_2(\mathbb Q)\)); use full lifts when invoking Wang's determinant-one matrix statement. Under full rational commensuration of the infinite integral \(\Lambda\), the finite-prime graph theorem produces a nonempty finite set S and
\[
 L=H_S=H\cap\{g:g_p\in K_p\ (p\in S)\},
\]
commensurated by G and locally dense at every p outside S.

## 1. Audit of the graph argument

The Cayley–Abels graph in cc9344d is valid: \(P=N\cap U\) is compact open in N, and compact generation produces a compact symmetric bi-P generating subset T (a finite union of double cosets). The graph on \(N/P\) is connected and has bounded finite degree. The action of \(D=\overline H\) is initially only a permutation action by conjugation; it is not assumed to preserve this graph. The subgroup \(D_0\) preserving the finite neighbor set at the basepoint is open, contains P, and preserves all edges because the action is by automorphisms of N normalizing P. Thus the graph automorphism argument correctly applies on \(D_0\), not all D.

The image of P is compact and normal in the full permutation image of D, and therefore normal in the closure of the image of \(D_0\). That closure is a subgroup of the compact automorphism stabilizer of the graph vertex, a pro-\(\pi\) group for finitely many primes bounded by the graph degree. The quotient by the image of P is also pro-\(\pi\). For \(p>\max(d,5)\), \(K_p\) has pro-p first congruence kernel and finite simple residual quotient \(PSL_2(\mathbb F_p)\), both excluded as nontrivial images into a pro-\(\pi\) group. This justifies triviality of the \(K_p\) action modulo the image of P whenever \(K_p\subset D_0/P\).

The full kernel needed here is indeed closed normal: it is the inverse image of the compact image of P under the continuous permutation homomorphism, then projected through the quotient \(D\to D/P=A\). Its normality follows because D normalizes that image. One does not need the whole image of D to be closed, or any global graph invariance. Normality and local simplicity then give all local factors outside finitely many places, as proved in cc9344d.

Finally finite orbit of \(H_S\) on \(G/H\) is a one-sided index assertion; intersecting with the additional finite-prime integrality condition and applying the same argument to \(g^{-1}\) genuinely gives both commensuration indices for \(H_S\). No missing finite-index implication was found in this audit.

## 2. New exclusion: a real-nondiscrete \(H_S\) is impossible

This is a consequence of the independently verified Wang statement, together with standard Willis scale theory and Margulis's normal subgroup theorem.

**Proposition.** Let \(L\le G\) be infinite, NIU, commensurated by all G, containing an infinite integral subgroup, and unbounded at some finite prime p. Then \(L\) is discrete in \(PSL_2(\mathbb R)\), assuming the verified Wang arithmeticity statement in the form already replayed in this repository.

**Proof.** Suppose L is real nondiscrete. Its real closed subgroup has nonzero connected Lie algebra; its connected component is unchanged by finite-index changes and is normalized by G, hence by the whole real group. Its Lie algebra is a nonzero ideal in \(\mathfrak{sl}_2(\mathbb R)\). Thus L is real dense. (Likewise any subgroup commensurable with L is real dense and has the same unbounded local places.)

Work in the relative completion \(G//L\), which has a compact open subgroup whose rational preimage is L. For \(u=E(1)\), the rational powers \(E(p^{-n})\) are \(p^n\)-th roots. The Willis scale of an element satisfies \(s(x^k)=s(x)^k\) and is a positive integer. Consequently both \(s(u)=1\) and \(s(u^{-1})=1\) in this completion. A tidy compact open subgroup for u is then normalized by u. Taking its rational preimage supplies a subgroup \(L'\) commensurable with L normalized by u. This is exactly the mechanism of Shalom–Venkataramana–Willis, July 2026, https://arxiv.org/pdf/2607.17078 , Remark 3, invoking Willis 1994 Proposition 4. It applies here to the homomorphism of \(SL_2(\mathbb Z[1/p])\) into \(G//L\); L itself need not be a subgroup of \(SL_2(\mathbb Z[1/p])\).

Let \(M=N_G(L')\). It contains L' and u, so it is real dense, unbounded at p, and contains a nonidentity unipotent. Taking its full inverse image \(\widetilde M\) in \(SL_2(\mathbb Q)\) preserves these properties, including real density: the inverse image of the dense subgroup in the real projective quotient under the finite covering is dense. Apply the verified Wang entrywise classification (see Springer/WangBridge.lean and upstream replay). It yields a rational matrix \(P_0\) of nonzero determinant, an integer principal level \(m>0\), and the set of unbounded primes T with \(p\in T\), such that
\[
 P_0\,\ker\big(SL_2(\mathbb Z[1/p])\to SL_2(\mathbb Z[1/p]/m\mathbb Z[1/p])\big)\,P_0^{-1}
 \;\subset\;\widetilde M .
\]
The displayed group is finite index in \(P_0SL_2(\mathbb Z[1/p])P_0^{-1}\), since the quotient ring is finite (it may be the zero ring). Its projective image \(\Delta\le M\) is a finite-index subgroup of a conjugated higher S-rank arithmetic lattice. Also \(\Delta\cap PSL_2(\mathbb Z)\) has finite index in \(PSL_2(\mathbb Z)\): rational conjugation commensurates the modular group, and principal congruence level only changes index finitely.

Let \(I\le L\cap PSL_2(\mathbb Z)\) be the given infinite subgroup. Then \(L'\cap I\) is finite index in I, as is \(\Delta\cap I\); their intersection is infinite. Hence \(L'\cap\Delta\) is an infinite normal subgroup of \(\Delta\) (normality follows because \(\Delta\le M\)). The Margulis normal subgroup theorem for the irreducible S-arithmetic lattice of total rank 2 in \(PSL_2(\mathbb R)\times PSL_2(\mathbb Q_p)\) makes \(L'\cap\Delta\) finite index in \(\Delta\). It therefore contains a nonidentity unipotent. But every subgroup commensurable with an NIU subgroup is NIU, since any nonidentity projective unipotent has infinite order and some nonidentity power would lie in the original subgroup. Contradiction. \(\square\)

In particular \(H_S\) from the graph theorem **must be real discrete**, since it contains \(\Lambda\) and is unbounded at every p outside S. Thus H is diagonally discrete in
\[
 PSL_2(\mathbb R)\times\prod_{p\in S} PSL_2(\mathbb Q_p).
\]
Indeed a neighborhood of 1 with finite-prime components in \(K_p\) restricts the rational elements of H to \(H_S\); shrinking its real component then excludes any nonidentity element.

## 3. Additional constraint in the Schlichting completion of \(H_S\)

Let \(B=G//H_S\). Every rational one-parameter root subgroup, e.g. \(\{E(q):q\in\mathbb Q\}\), is discrete **and closed** in B: its intersection with the basepoint compact open subgroup is trivial by NIU, so it is a discrete subgroup of the Hausdorff locally compact group. This is a useful exact boundary. The Willis uniscalarity argument normalizes some compact open subgroup for each individual root element but does not make the root group relatively compact, nor produce a common invariant compact open subgroup. A common normalized subgroup for all small real unipotents in the now real-discrete L case is impossible: its real normalizer would be discrete (centralizers of two noncommuting elements force this), yet contain a sequence of rational translations tending to identity.

One must also not deduce discreteness of B from bounded elementary generation of G by the two rational root subgroups. A finite product of closed discrete subgroups need not be closed. Compact generation and the algebraic product identity do not themselves prove closedness of that product.

## 4. Exact literature boundary and remaining gap

The original Shalom–Willis paper https://arxiv.org/pdf/0911.1966 explicitly identifies on p. 33 the unproved rational rank-one case: classification of all commensurated subgroups of \(SL_2(\mathbb Q)\) would follow from their bounded-denominator elementary generation question for the integral modular group. Their stronger adelic rigidity claim is Conjecture 7.7, not a theorem applicable here. The July 2026 Shalom–Venkataramana–Willis Theorem 4 again explicitly leaves \(SL_2(\mathbb Z[1/p])\) unresolved because its archimedean rank equals 1. Bounded elementary generation over \( \mathbb Z[1/p] \) as such does not answer the fixed denominator bound for matrices in \(SL_2(\mathbb Z)\).

The exact remaining problem for this branch is:

> Exclude an infinite discrete (real) subgroup \(L\le PSL_2(\mathbb Q)\) that is NIU, contains an infinite integral subgroup, is commensurated by all \(PSL_2(\mathbb Q)\), and is locally dense at all but a finite nonempty set S of primes, where \(L=H\cap\prod_{p\in S}^{-1}K_p\) for a hypothetical Springer subgroup H.

The new proof rules out its real-dense alternative, not the discrete one. It also forces the hypothetical H to be discrete in a finite mixed product. No known primary theorem located resolves the indicated discrete case, and no claim of proving Springer is justified.
