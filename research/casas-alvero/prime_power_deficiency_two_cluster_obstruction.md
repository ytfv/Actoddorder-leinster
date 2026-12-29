# Prime-power two-cluster obstruction for the zero-cover system

**Status:** unconditional additional necessary condition, conditional only on the p-adic cluster theorem already recorded in \`padic_cluster_depths.md\` and the standard algebraization/embedding step used there. This is not a proof of the Casas--Alvero conjecture.

## Statement

Let \(f\) be a nontrivial monic characteristic-zero Casas--Alvero polynomial of degree \(n\), with distinct roots \(a_i\), multiplicities \(m_i\), maximum multiplicity \(M\), and deficiency
\[
\delta=n-M.
\]
Write
\[
G_i(T)=\prod_{j\ne i}(1+(a_i-a_j)T)^{m_j}
       =\sum_{k\ge0}g_{k,i}T^k,\qquad
Y_k=\prod_i g_{k,i}.
\]
Thus \(Y_1=\cdots=Y_\delta=0\).

Fix any prime power \(q=p^a\parallel n\), and write \(n=qm\). The p-adic argument below applies whenever
\[
q\le\delta<2q.
\]

Then:

1. The depth-\(\lambda_a\) p-adic partition has exactly two blocks, of total multiplicities \(n-q\) and \(q\). The block \(A\) containing a maximum-multiplicity root has weight \(n-q\); call the other block \(B\).
2. For every root label \(i\in A\), \(g_{q,i}\) is a p-adic unit.
3. For every \(i\in B\),
   \[
   g_{q,i}\equiv
   \binom{q(m-1)}q e_i^q
   \pmod{\mathfrak m},
   \]
   where \(e_i\) is a nonzero residue. In particular, if \(p\nmid(m-1)\), then every \(g_{q,i}\) is a unit, contradicting \(Y_q=0\).
4. Hence a zero-cover configuration with \(q\le\delta<2q\) must satisfy
   \[
   \boxed{p\mid(m-1).}
   \]
   Moreover, any root chosen to witness derivative order \(n-q\) must lie in block \(B\).

There is a strict endpoint improvement:

5. The case \(\delta=q\) is impossible even when \(p\mid(m-1)\). Consequently every zero-cover configuration satisfies
   \[
   \boxed{\delta\ne q.}
   \]

Combining this with the established lower bound \(\delta\ge q\), a hypothetical counterexample must have \(\delta\ge q+1\); if it has \(\delta<2q\), it must also satisfy \(n/q\equiv1\pmod p\).

The conclusion holds simultaneously for every prime power \(q=p^{v_p(n)}\) with \(q\le\delta<2q\). Thus, for a hypothetical deficiency \(\delta\), every prime \(p\) whose exact prime-power divisor \(q\) lies in \((\delta/2,\delta]\) must satisfy \(p\mid(n/q-1)\), and equality \(\delta=q\) is forbidden.

## Proof of the two-block structure

Use the same algebraization, p-adic embedding and unit-diameter normalization as in \`padic_cluster_depths.md\`: every root is integral and
\[
\max_{i,j}|a_i-a_j|_p=1.
\]
The cluster theorem gives a positive threshold
\[
\lambda_a=
\min_{\substack{1\le j<n\\q\nmid j}}
\frac{a-v_p(j)}{n-j}>0
\]
such that the total multiplicity of each closed depth-\(\lambda_a\) cluster is divisible by \(q\). The exact-threshold passage is the finite-distance argument in \`padic_cluster_depths.md\`.

Because \(\delta<2q\), the maximum root multiplicity is
\[
M=n-\delta>n-2q.
\]
Let \(A\) be the depth-\(\lambda_a\) cluster containing a root \(\alpha\) of multiplicity \(M\). Its total weight \(w_A\) is a multiple of \(q\), with
\[
n-2q<M\le w_A<n.
\]
The strict upper bound follows because the root diameter is one and \(\lambda_a>0\), so there is more than one cluster. Thus \(n-w_A\) is a positive multiple of \(q\) smaller than \(2q\), hence equals \(q\). Therefore \(w_A=n-q\), and all other clusters together have weight \(q\). Since every nonempty cluster has positive weight divisible by \(q\), there is exactly one other cluster \(B\), of weight \(q\).

Within either block, all root differences have positive valuation. Every cross-block difference is a unit: if one cross-block difference has absolute value one, the ultrametric inequality and the strict within-block bounds force every cross-block difference to have absolute value one; such a pair exists because the full root diameter is one.

## Reduction of the order-\(q\) coefficients

Let \(\mathcal O\) be the valuation ring and \(\mathfrak m\) its maximal ideal. For \(i\in A\), all factors in \(G_i\) coming from other roots in \(A\) reduce to \(1\). Every difference \(a_i-a_j\) with \(j\in B\) reduces to the same nonzero residue \(d_i\). Since the total multiplicity in \(B\) is \(q\),
\[
\overline{G_i(T)}=(1+d_iT)^q,\qquad i\in A.
\]
It follows that
\[
\overline{g_{q,i}}=d_i^q\ne0\qquad(i\in A).
\]

Likewise, for \(i\in B\), the within-\(B\) factors reduce to \(1\), and all roots in \(A\) have the same residue. The total multiplicity in \(A\) is \(n-q=q(m-1)\), so
\[
\overline{G_i(T)}=(1+e_iT)^{q(m-1)},\qquad i\in B,
\]
with \(e_i\ne0\). Thus
\[
\overline{g_{q,i}}=
\binom{q(m-1)}q e_i^q.
\]

The elementary Lucas congruence
\[
\binom{qu}{q}\equiv u\pmod p
\]
gives the stated obstruction. It can also be seen from
\[
\binom{qu}{q}
=u\prod_{\ell=1}^{q-1}\frac{qu-\ell}{\ell};
\]
each factor in the product is congruent to \(-1\) in the p-adic valuation ring, and \((-1)^{q-1}=1\) in the residue field. If \(p\nmid(m-1)\), all the \(g_{q,i}\) are units, so \(Y_q\ne0\), contrary to zero-cover.

For arbitrary \(m\), the same calculation shows that no label in \(A\) can witness \(n-q\). If zero-cover holds, its chosen order-\(q\) witness must therefore be a label in \(B\). This is a marked-witness localization, not merely an unmarked residue multiplicity statement.

## Exact exclusion of \(\delta=q\)

Now assume \(\delta=q\). Then \(M=n-q=q(m-1)\), and the block \(A\) has weight \(n-q=M\). It therefore consists of the single root label \(\alpha\), of multiplicity \(M\). The other block \(B\) has total multiplicity \(q\).

For \(j\in B\), put \(d_j=a_j-\alpha\), a p-adic unit, and write
\[
G_j(T)=(1+d_jT)^M H_j(T),\qquad
H_j(T)=\sum_{s=0}^{q-m_j}h_{s,j}T^s.
\]
All \(h_{s,j}\) are integral, because every root is integral. Also \(h_{0,j}=1\), and \(q-m_j<q\). Hence
\[
g_{q,j}
=\binom Mq d_j^q+
\sum_{s=1}^{q-m_j}
\binom M{q-s}d_j^{q-s}h_{s,j}.
\tag{*}
\]

Set \(u=m-1\), \(b=v_p(u)\), so \(M=qu\) and \(v_p(M)=a+b\).

First,
\[
v_p\binom{qu}{q}=b.
\tag{**}
\]
Indeed,
\[
\binom{qu}{q}
=u\prod_{\ell=1}^{q-1}\frac{qu-\ell}{\ell},
\]
and \(v_p(qu)>v_p(\ell)\) for \(1\le\ell<q\), so each displayed ratio is a p-adic unit.

Second, for every integer \(1\le s<q\),
\[
s\binom Ms=M\binom{M-1}{s-1}
\]
implies
\[
v_p\binom Ms\ge v_p(M)-v_p(s)
\ge a+b-(a-1)=b+1.
\tag{***}
\]
In \((*)\), each \(q-s\) with \(s\ge1\) lies between \(1\) and \(q-1\). Since \(d_j\) and \(h_{s,j}\) are integral, every term in the sum has valuation at least \(b+1\), while the first term has valuation exactly \(b\) by \((**)\). The first term is therefore the unique term of minimum valuation, and
\[
g_{q,j}\ne0\qquad(j\in B).
\]

For the remaining label \(\alpha\), \(G_\alpha\) has degree \(n-M=q\), and its leading coefficient is
\[
g_{q,\alpha}=\prod_{j\ne\alpha}(a_\alpha-a_j)^{m_j}\ne0.
\]
Thus \(g_{q,i}\ne0\) for every distinct-root label \(i\), so \(Y_q\ne0\). This contradicts \(Y_1=\cdots=Y_\delta=0\), since \(\delta=q\).

This proves \(\delta\ne q\).

## Interaction with the marked-witness inequalities

Let \(\omega_q\) be a selected root witness for \(H_{n-q}f\), and let \(\kappa_i\) be the counts in a complete high-derivative witness assignment. In the two-block range, the coefficient calculation forces \(\omega_q\in B\), and the boundary-witness lemma forces \(\omega_q\) to be an interior root label.

If the maximum-multiplicity label \(\alpha\in A\) is also interior, the established pairwise interior-witness inequality in pairwise_pascal_witness_obstruction.md gives
\[
M+m_{\omega_q}+\kappa_\alpha+\kappa_{\omega_q}\le n,
\]
hence
\[
\kappa_\alpha+\kappa_{\omega_q}\le\delta-m_{\omega_q}.
\]
Since \(q\in K_{\omega_q}\), \(\kappa_{\omega_q}\ge1\). This is a load restriction on the marked order-\(q\) witness. If \(\alpha\) is a boundary label, this particular pairwise inequality is not supplied by the interior-only theorem. An all-label extension with the same conclusion appears in draft PR #157; I do not treat that draft as a merged dependency.

The all-anchor diameter theorem in all_anchor_witness_diameter.md says that the complete selected witness skeleton has the full root diameter at every finite place. In the two-block normalization it consequently meets both \(A\) and \(B\), consistently with the forced location of \(\omega_q\).

## What this does and does not close

The tensor observability theorem in \`effective_deficiency_bound.md\` still gives an upper bound depending on the number \(r\) (or the number of interior labels after convex-hull reduction). The present argument is an independent local obstruction: for the largest prime power \(q\), it raises the necessary deficiency from \(q\) to \(q+1\), and in the noncongruence case all the way to \(2q\). Combined with the tensor estimate \( \delta\le B_r\), it gives, for example,
\[
2q\le B_r
\quad\text{if }p\nmid(n/q-1),
\]
but this still does not bound \(r\) independently.

The unresolved case is now narrower but remains infinite:
\[
q+1\le\delta<2q,\qquad p\mid(n/q-1),
\]
or \(\delta\ge2q\). In the first range the p-adic reduction of the order-\(q\) coefficient vanishes on \(B\), so the mod-\(p\) argument cannot decide whether one of those coefficients is exactly zero. This is a genuine lift-level issue, not a missing binomial congruence. The dyadic marked-lift file \`marked_dyadic_mod8_lift.md\` is an example of the additional precision needed in a special family; its own noted marker-induction obstruction remains.

No rank-independent tensor compression, no upper bound \(\delta<q\), and no proof of the unrestricted conjecture is claimed.


## Reproducibility

The companion integer audit was executed with its default bounds. It checked 2,800 prime-power parameter tuples (p,q,u) with q=p^a≤256 and 1≤u≤40, and 294,720 tuples (p,q,u,s) for the lower-index valuation inequality. All assertions passed. These calculations audit the binomial identities only; the all-size proof is the valuation argument above, while the p-adic cluster theorem remains a separate dependency documented in padic_cluster_depths.md.
