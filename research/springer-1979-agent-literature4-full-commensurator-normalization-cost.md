# Full rational commensurator, 2026 Margulis–Zimmer boundary, and exponential normalization cost

Let \(H\leq SL_2(\mathbb Q)\) be a hypothetical Springer NIU image, and assume \(\Lambda=H\cap SL_2(\mathbb Z)\) is infinite (therefore Zariski dense because H commensurates it). This note concerns the additional condition that some rational unipotent commensurates \(\Lambda\).

## 1. The extra condition is actually very strong

The rational commensurator \(C=\operatorname{Comm}_{SL_2(\mathbb Q)}(\Lambda)\) contains \(H\). Hence it is locally unbounded at every prime and real dense. The already independently replayed Wang arithmeticity statement applies to **C**, not just H: if \(C\) contains any nonidentity unipotent then
\[
 C=SL_2(\mathbb Q).
\]
Here the reason is unbounded primes all primes and real density, not an unsupported assertion that C has no finite quotients. In particular if \(\Lambda\) is commensurated by even a finite-index subgroup of \(SL_2(\mathbb Z)\), it has the full rational commensurator. (The finite-index subgroup contains a positive power of \(E(1)\).)

This is not itself a contradiction: the arithmeticity theorem applies to the commensurator, not to \(\Lambda\).

## 2. The exact recent primary theorem does not apply

Shalom–Venkataramana–Willis, *The Margulis Zimmer Conjecture for Nonuniform Arithmetic Groups*, July 19, 2026, https://arxiv.org/pdf/2607.17078 , Theorem 4, explicitly requires the archimedean rank to be at least two. The authors explicitly identify the case of \(SL_2(\mathbb Z[1/p])\) as outside their result (page 2, immediately after Theorem 4). Thus even the full rational commensurator in Section 1 does not permit invoking their new classification.

There is nevertheless an exact positive point in their **Remark 3, p. 8**: an integral unipotent element normalizes some subgroup commensurable with a given commensurated subgroup of \(SL_2(\mathbb Z[1/p])\). Their reason is that it has \(p^n\)-th roots for all \(n\), and Willis's Proposition 4 then yields normalization of a compact open subgroup in the corresponding totally disconnected completion.

If Section 1 holds, conjugating this observation by rational diagonal matrices and taking powers gives: for every rational unipotent \(u\), there is a subgroup \(N_u\) commensurable with \(\Lambda\) normalized by \(u\). For example, for \(u=E(p^{-k})\), choose \(\ell\) with \(2\ell\ge k\), apply the remark to \(E(p^{2\ell-k})\) in \(SL_2(\mathbb Z[1/p])\), then conjugate by \(\operatorname{diag}(p^{-\ell},p^\ell)\). The conjugate of the resulting subgroup is still commensurable with \(\Lambda\), since the entire rational group commensurates \(\Lambda\). General rational \(q\) follows using a rational diagonal with denominator a multiple of the denominator of \(q\), and conjugating a normalized integer upper root; any rational unipotent is rationally conjugate to such an upper root.

Each \(N_u\) is discrete in \(SL_2(\mathbb R)\) because it is a finite extension of a finite-index subgroup of \(\Lambda\); it is NIU because a unipotent in \(N_u\) would have a nontrivial power in \(\Lambda\). Thus \(M_u=\langle N_u,u\rangle\) is an infinite discrete Fuchsian group and \(M_u/N_u\cong\mathbb Z\). Discreteness follows from \(M_u\) lying in the normalizer of the non-elementary discrete group \(N_u\): any normalizing sequence tending to identity eventually centralizes two noncommuting elements of N, hence is central. Infinite cyclic quotient follows since no nonzero power of \(u\) belongs to N.

The normal-subgroup results of Fisher–Mj–van Limbeek (https://arxiv.org/abs/2202.04027) and Koberda–Mj (https://msp.org/agt/2024/24-4/agt-v24-n4-p10-s.pdf , Theorem 5.1) would exclude this extension **if \(M_u\) were a lattice**. Consequently \(M_u\) must have infinite covolume under the full-commensurator NIU scenario. The rank-one lattice hypothesis is essential. No finite covolume follows merely from \(M_u/N_u=\mathbb Z\).

## 3. New quantitative obstruction to strengthening Remark 3

For each prime p, let \(K=SL_2(\mathbb Z_p)\), \(L=\overline{\Lambda}^{\,p}\leq K\). Then \(L\) is open in K. Indeed L is an infinite compact p-adic analytic group, hence has nonzero Lie algebra; invariance under the Zariski dense subgroup \(\Lambda\) makes this an ideal in \(\mathfrak{sl}_2(\mathbb Q_p)\), hence full. Put \(d_p=[K:L]<\infty\).

For \(u_k=E(p^{-k})\), \(k\ge1\), the elementary local lower bound is
\[
 [\Lambda:\Lambda\cap u_k\Lambda u_k^{-1}]
 \;\ge\;[L:L\cap u_kKu_k^{-1}]
 \;\ge\;\frac{(p+1)p^{2k-1}}{d_p}. \tag{1}
\]
The first inequality follows by the continuous homomorphism into K and the density of \(\Lambda\) in L; the relevant subgroup \(L\cap u_kKu_k^{-1}\) is open and all of its L-cosets meet \(\Lambda\). The second follows by the index identity/inequality for \(L\le K\). The numerator is exactly \([K:K\cap u_k K u_k^{-1}]\): in the Bruhat–Tits tree \(u_k\) moves the standard vertex distance \(2k\) (Smith normal form has elementary divisors \(p^{-k},p^k\)); K is transitive on the sphere of size \((p+1)p^{2k-1}\), and the intersection is the stabilizer in K of that vertex.

Suppose now that \(N_k\) is any subgroup commensurable with \(\Lambda\) normalized by \(u_k\), as furnished by Remark 3 in the full-commensurator case. Write \(D_k=\Lambda\cap N_k\), \(a_k=[\Lambda:D_k]\), \(b_k=[N_k:D_k]\). Since \(u_k\) normalizes \(N_k\), both \(D_k\) and \(u_kD_ku_k^{-1}\) have index \(b_k\) in \(N_k\). Hence
\[
 [\Lambda:D_k\cap u_kD_ku_k^{-1}]\le a_kb_k.
\]
The intersection here lies in \(\Lambda\cap u_k\Lambda u_k^{-1}\), so (1) implies
\[
 \boxed{a_kb_k\ge (p+1)p^{2k-1}/d_p.}
\]
This disproves any attempt to obtain a *uniformly bounded commensuration-cost* family of normalizing subgroups from Willis's remark. In particular there is no single subgroup commensurable with \(\Lambda\) normalized by all \(E(p^{-k})\). This latter fact also follows directly from the discreteness of its real normalizer. The lower bound above is stronger and measures the necessary growth.

The argument only uses Zariski density, integrality, and commensuration; it does not require uniqueness of irreducibles. The uniqueness hypothesis does not currently supply an upper bound on \(a_kb_k\).

## 4. Representation rigidity and the unresolved step

Neither the finite-dimensional character pinning nor the virtual projective representation classification proved elsewhere in this repository yields a common compact open subgroup in the relative completion. The virtual-normalizer theorem produces one compact open subgroup for a *fixed element*, not one with bounded index under all p-power roots; (1) shows why that strengthened inference is impossible. Likewise, the finite BMS route was already audited separately: it would prove a lattice, but character rigidity has not yielded finite BMS mass.

This is a genuine extra obstruction in a possible full-commensurator scenario, not a proof that that scenario is impossible. The primary Margulis–Zimmer theorem is new as of July 2026 and explicitly leaves the relevant rank-one arithmetic setting unresolved.
