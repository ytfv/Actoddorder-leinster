# Prime-power obstruction at deficiency \(q+1\)

**Status:** Exact all-degree p-adic lift obstruction, using the cluster-depth theorem in `padic_cluster_depths.md`. It excludes the next case after the two-block endpoint obstruction in `prime_power_deficiency_two_cluster_obstruction.md`. It is not a proof of the unrestricted Casas–Alvero conjecture.

## Theorem

Let \(f\) be a nontrivial monic characteristic-zero Casas–Alvero polynomial of degree \(n\), with distinct roots \(a_i\), multiplicities \(m_i\), maximum multiplicity \(M\), and deficiency
\[
\delta=n-M.
\]
Let \(q=p^a\parallel n\) be any exact prime-power divisor of \(n\). Then
\[
\boxed{\delta\ne q+1.}
\]
Together with the established p-adic lower bound \(\delta\ge q\) and the earlier exclusion \(\delta\ne q\), this gives \(\delta\ge q+2\) whenever \(q\) is the prime power under consideration and \(\delta\) is in this endpoint range.

After the standard algebraization, normalization, and cluster theorem from `padic_cluster_depths.md` have been applied to the full Casas--Alvero configuration, the new lift-level step uses the two marked zero-cover equations \(Y_q=0\) and \(Y_{q+1}=0\).

## 1. The two p-adic blocks

Assume for contradiction that \(\delta=q+1\). Write
\[
n=qm,\qquad u=m-1,\qquad M=qu-1.
\]
Since \(q\ge2\), we have \(q\le\delta<2q\). The cluster theorem at the depth \(\lambda_a\) from `padic_cluster_depths.md` partitions the roots into blocks whose total multiplicities are divisible by \(q\). The block \(A\) containing a root \(\alpha\) of multiplicity \(M\) has weight \(n-q=qu\); the complementary block \(B\) has weight \(q\). There are exactly two blocks.

The weight of \(A\) is \(M+1\). Consequently \(A\) consists of precisely:
- one root \(\alpha\) of multiplicity \(M=qu-1\);
- one further, distinct root \(\gamma\) of multiplicity \(1\).

Translate \(\alpha\) to \(0\). Normalize the p-adic diameter of the root set to \(1\). Then all roots are integral; within-block differences have positive valuation, and cross-block differences are units. In particular,
\[
v(\gamma)>0,\qquad
v(\eta)>0\quad(\eta\in B),\qquad
v(\eta-\eta')>0\quad(\eta,\eta'\in B,\ \eta\ne\eta').
\]
Here and below \(v\) is the extension of the usual \(p\)-adic valuation normalized by \(v(p)=1\).

For every label \(i\in A\), the reduction of \(G_i(T)\) is \((1+d_iT)^q\) with \(d_i\ne0\). Hence \(g_{q,i}=[T^q]G_i(T)\) is a unit. Since \(Y_q=\prod_i g_{q,i}=0\), some label \(\beta\in B\) satisfies
\[
g_{q,\beta}=0.
\]
All elements of \(B\), including \(\beta\), are units.

## 2. A marked order-\(q\) zero pins the extra root

Put
\[
x=v(\gamma),\qquad b=v_p(u).
\]
For the selected \(\beta\in B\), factor
\[
G_\beta(T)
=(1+\beta T)^{qu-1}(1+(\beta-\gamma)T)H_\beta(T),
\]
where
\[
H_\beta(T)=\prod_{\substack{\eta\in B\\\eta\ne\beta}}
 (1+(\beta-\eta)T)^{m_\eta}
=\sum_{s\ge0}h_sT^s.
\]
We have \(h_0=1\), and
\[
v(h_s)>0\qquad(s\ge1).
\tag{1}
\]
Indeed every coefficient of positive degree is a sum of products containing at least one within-\(B\) difference, all of positive valuation. If \(B=\{\beta\}\), then \(H_\beta=1\) and the assertion is vacuous for \(s\ge1\).

Let
\[
A_\ell(\beta)
=[T^\ell]\big((1+\beta T)^{qu-1}(1+(\beta-\gamma)T)\big).
\]
Pascal's identity gives, for \(\ell\ge1\),
\[
A_\ell(\beta)
=\binom{qu}{\ell}\beta^\ell
-\gamma\binom{qu-1}{\ell-1}\beta^{\ell-1}.
\tag{2}
\]
The following binomial valuations are exact:
\[
v_p\binom{qu}{q}=b,\qquad
v_p\binom{qu}{\ell}\ge b+1\quad(1\le\ell<q),
\tag{3}
\]
and
\[
\binom{qu-1}{\ell-1}\not\equiv0\pmod p
\quad(1\le\ell\le q).
\tag{4}
\]
For the first identity in (3), use
\[
\binom{qu}{q}
=u\prod_{j=1}^{q-1}\frac{qu-j}{j};
\]
each displayed factor is a p-adic unit because \(v(qu)>v(j)\). For the second, use
\[
\ell\binom{qu}{\ell}=qu\binom{qu-1}{\ell-1},
\qquad v_p(\ell)\le a-1.
\]
For (4), the lowest \(a\) base-\(p\) digits of \(qu-1\) are all \(p-1\), so Lucas's theorem applies to every \(\ell-1<q\).

Now
\[
0=g_{q,\beta}
=A_q(\beta)+\sum_{s=1}^{q-m_\beta}h_sA_{q-s}(\beta).
\tag{5}
\]
For \(1\le\ell<q\), equations (2)--(4), and the fact that \(\beta\) is a unit, show:
- if \(x<b\), then \(v(A_\ell(\beta))=x\);
- if \(x>b\), then \(v(A_\ell(\beta))>b\);
- if \(x=b\), then \(v(A_\ell(\beta))\ge b\).

Thus every term in the sum in (5) has valuation strictly greater than \(\min\{b,x\}\), by (1). On the other hand, if \(x\ne b\), the two summands in \(A_q(\beta)\) have unequal valuations \(b\) and \(x\), so
\[
v(A_q(\beta))=\min\{b,x\}.
\]
It would then be the unique term of least valuation in (5), impossible. Therefore
\[
\boxed{v(\gamma)=v_p(u)=b.}
\tag{6}
\]
In particular \(b>0\), so the zero-cover hypothesis itself forces \(p\mid(m-1)\).

There is also a useful first-lift identity. When \(x=b\), all terms in (5) with \(s\ge1\) have valuation strictly greater than \(b\), so \(v(A_q(\beta))>b\). Reducing (2) after division by \(p^b\), and using
\[
\frac1{p^b}\binom{qu}{q}\equiv\frac{u}{p^b}\pmod p,
\qquad
\binom{qu-1}{q-1}\equiv1\pmod p,
\]
gives
\[
\boxed{
\overline{\gamma/p^b}
=\overline{u/p^b}\,\bar\beta.
}
\tag{7}
\]
The main contradiction below needs (6); (7) records additional marked-witness information for possible higher-lift arguments.

## 3. No root can witness order \(q+1\)

We prove that
\[
g_{q+1,i}=[T^{q+1}]G_i(T)\ne0
\qquad\text{for every root label }i.
\tag{8}
\]
This contradicts \(Y_{q+1}=0\).

### The maximum-multiplicity root \(\alpha\)

The polynomial \(G_\alpha\) has degree
\[
n-M=q+1.
\]
Its leading coefficient is a product of nonzero root differences, hence
\[
g_{q+1,\alpha}\ne0.
\tag{9}
\]

### The extra root \(\gamma\)

Write
\[
G_\gamma(T)=(1+\gamma T)^M K_\gamma(T),
\qquad
K_\gamma(T)=\prod_{\eta\in B}(1+(\gamma-\eta)T)^{m_\eta}
=\sum_{j=0}^{q}k_jT^j.
\]
All \(k_j\) are integral, and \(k_q\) is a unit because every \(\gamma-\eta\) is a cross-block difference. Since \(M=qu-1\) is a p-adic unit by (6),
\[
g_{q+1,\gamma}
=M\gamma k_q+
\sum_{r=2}^{q+1}\binom Mr\gamma^r k_{q+1-r}.
\]
The first term has valuation \(b\). Every remaining term has valuation at least \(2b>b\). It is therefore the unique term of minimum valuation, and
\[
g_{q+1,\gamma}\ne0.
\tag{10}
\]

### Every root \(\eta\in B\)

For any \(\eta\in B\), factor
\[
G_\eta(T)
=(1+\eta T)^{qu-1}(1+(\eta-\gamma)T)H_\eta(T),
\qquad
H_\eta(T)=\sum_{s=0}^{q-m_\eta}h_{\eta,s}T^s.
\]
As in (1),
\[
h_{\eta,0}=1,\qquad v(h_{\eta,s})>0\quad(s\ge1).
\tag{11}
\]
Define \(A_\ell(\eta)\) by replacing \(\beta\) by \(\eta\) in (2). Then
\[
g_{q+1,\eta}
=\sum_{s=0}^{q-m_\eta}
 h_{\eta,s}A_{q+1-s}(\eta).
\tag{12}
\]

The term with \(s=0\) is
\[
A_{q+1}(\eta)
=\binom{qu}{q+1}\eta^{q+1}
-\gamma\binom{qu-1}{q}\eta^q.
\tag{13}
\]
Since \(p\mid u\), we have \(p\nmid u-1\) and \(p\nmid q+1\). The identity
\[
\binom{qu}{q+1}
=\binom{qu}{q}\frac{q(u-1)}{q+1}
\]
shows
\[
v_p\binom{qu}{q+1}=a+b.
\]
Lucas's theorem gives
\[
\binom{qu-1}{q}\equiv u-1\not\equiv0\pmod p.
\]
Thus the two terms in (13) have valuations \(a+b\) and \(b\), respectively. In particular,
\[
v(A_{q+1}(\eta))=b.
\tag{14}
\]

All other terms in (12) have valuation strictly greater than \(b\). For \(s=1\), if present, (2)--(3) show \(v(A_q(\eta))\ge b\), and (11) raises its valuation strictly. For \(s\ge2\), the index \(\ell=q+1-s\) satisfies \(1\le\ell<q\); the first term in (2) has valuation at least \(b+1\), while the second has valuation exactly \(b\), by (4) and (6). Hence \(v(A_\ell(\eta))=b\), and (11) again raises the valuation strictly.

Therefore (14) is the unique term of least valuation in (12), so
\[
g_{q+1,\eta}\ne0\qquad(\eta\in B).
\tag{15}
\]

Equations (9), (10), and (15) prove (8) for every label in \(A\cup B\). This contradicts \(Y_{q+1}=0\), completing the proof.

## Consequences and exact scope

For every exact prime-power divisor \(q=p^{v_p(n)}\) of \(n\), the known lower bound and the two endpoint exclusions now give
\[
\delta\ge q,\qquad \delta\ne q,\qquad \delta\ne q+1.
\]
In particular, if \(q\) is the largest prime-power divisor of \(n\), then a hypothetical counterexample must have
\[
\boxed{\delta\ge q+2.}
\]

The decisive new information is not just the two residue blocks: the order-\(q\) marked zero forces the *single extra root* \(\gamma\) in the large block to have the exact valuation \(v_p(m-1)\). That makes the order-\((q+1)\) coefficient have a unique lowest-valuation term at every possible witness label.

This argument does **not** handle \(\delta=q+s\) for \(s\ge2\). In that range the large block has \(s\) extra root occurrences rather than one, and their contributions can interact. The rootwise valuation inference is already false for \(s=2\): the exact rational model in `prime_power_deficiency_q_plus_two_marker_shadow.md` has the same two-block masses, \(Y_1=0\), and a marked zero \(g_{q,\beta}=0\), but its two extra roots each have valuation \(b/2\). The main next target is to find a higher-order analogue of (6) that controls the elementary symmetric coefficients of those \(s\) extra roots using the marked equations \(Y_q,\ldots,Y_{q+s}\). No uniform upper bound on \(\delta\), rank-independent tensor estimate, or proof of the unrestricted conjecture follows yet.

## Repository dependencies

- `padic_cluster_depths.md`: ramification-independent p-adic cluster divisibility and normalization.
- `prime_power_deficiency_two_cluster_obstruction.md`: two-block structure, order-\(q\) witness localization, and the separate exclusion of \(\delta=q\).
- `all_root_pairwise_witness_load.md`: exact characteristic-zero witness-load constraints; not required for this proof.
- `run_length_cluster_obstruction.md`: explains why block masses and count-only witness allocations do not force long consecutive witness runs.
