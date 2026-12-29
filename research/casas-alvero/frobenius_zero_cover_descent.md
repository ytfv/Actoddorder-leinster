# Frobenius descent of the marked zero-cover

**Status:** Exact structural reduction derived from the positive-depth p-adic cluster theorem in `padic_cluster_depths.md`. It preserves the marked zero-cover at all indices divisible by an exact prime-power divisor of the degree. It is not a characteristic-zero counterexample or a proof of the unrestricted conjecture.

## 1. Setup and the p-adic block partition

Let \(f\) be a hypothetical nontrivial characteristic-zero Casas–Alvero polynomial of degree \(n\), with distinct roots \(a_i\) and multiplicities \(m_i\). Put
\[
M=\max_i m_i,\qquad \delta=n-M.
\]
For each \(i\), write
\[
G_i(t)=\prod_{j\ne i}(1+(a_i-a_j)t)^{m_j}
      =\sum_{k\ge0}g_{k,i}t^k.
\]
The zero-cover property is
\[
\forall\,1\le k\le\delta,\quad \exists i:\ g_{k,i}=0,
\qquad g_{0,i}=1.
\tag{1}
\]

Fix a prime power \(q=p^a\parallel n\) and write \(n=qm\), so \(p\nmid m\). Use the algebraic realization and p-adic normalization of `padic_cluster_depths.md`. Its positive-depth cluster conclusion, applied at exponent \(a\), gives a finite partition of the distinct root labels into nonempty blocks \(B\) such that:

- roots in one block have the same residue \(\alpha_B\);
- different blocks have distinct residues;
- the total original multiplicity in each block is divisible by \(q\).

Write that block weight as \(q u_B\). Then
\[
u_B\in\mathbb Z_{>0},\qquad \sum_Bu_B=m.
\tag{2}
\]
To make the blocks have distinct *ordinary* residues, not merely distinct points in a deeper cluster tree, choose the threshold below every positive root-difference valuation. The root set is finite. If some pair of distinct roots has positive valuation difference, let \(\eta>0\) be the minimum of all such positive valuations; otherwise impose no additional upper bound. Choose a rational \(t\) with
\[
0<t<\lambda_a,\qquad t<\eta\quad\text{when }\eta\text{ is defined}.
\]
All roots are integral, so two distinct roots have the same residue exactly when their difference has positive valuation. By the choice of \(t\), the equivalence classes \(v(a_i-a_j)\ge t\) are therefore exactly the ordinary residue classes. The cluster theorem applies at this \(t\), so each ordinary residue class has weight divisible by \(q\). There are at least two such classes because the normalized root set has diameter one: some pair has difference of valuation zero.

All reductions below are in the residue field \(\kappa\), which has characteristic \(p\). We use only the exact block divisibility (2), distinctness of the \(\alpha_B\), and the original exact zeros (1).

## 2. Exact Frobenius factorization of every root-indexed generating function

For a root label \(a_i\) in block \(B\), reduce each factor in \(G_i\). If \(j\) lies in the same block, then \(a_i-a_j\) has positive valuation, so its residue is zero and that factor reduces to \(1\). If \(j\) lies in a different block \(C\), its difference has residue \(\alpha_B-\alpha_C\). Multiplying over all roots in \(C\), including multiplicities, gives
\[
\begin{aligned}
\overline{G_i(t)}
&=\prod_{C\ne B}(1+(\alpha_B-\alpha_C)t)^{q u_C}\\
&=\prod_{C\ne B}
   \bigl(1+(\alpha_B-\alpha_C)^q t^q\bigr)^{u_C}\\
&=\widetilde G_B(t^q),
\end{aligned}
\tag{3}
\]
where the second equality is the characteristic-\(p\) identity
\((1+xt)^q=1+x^qt^q\), and
\[
\widetilde G_B(z)
  :=\prod_{C\ne B}(1+(\beta_B-\beta_C)z)^{u_C},
\qquad \beta_B:=\alpha_B^q.
\tag{4}
\]
The Frobenius map \(x\mapsto x^q\) is injective on a field, so the \(\beta_B\) are pairwise distinct.

Write
\[
\widetilde G_B(z)=\sum_{\ell\ge0}\widetilde g_{\ell,B}z^\ell.
\]
Equation (3) gives the coefficient identities
\[
\boxed{
\overline{g_{k,i}}=0\quad(q\nmid k),\qquad
\overline{g_{\ell q,i}}=\widetilde g_{\ell,B}
\quad(i\in B).
}
\tag{5}
\]
In particular, for indices divisible by \(q\), the reduced coefficient is constant on an entire original block. This is the marked information that is lost by an unmarked multiplicity-partition sieve.

## 3. The quotient itself satisfies the full zero-cover

Define the quotient configuration to have distinct roots \(\beta_B\) with multiplicities \(u_B\), total degree \(m\), and generating functions (4). Let
\[
u_{\max}=\max_Bu_B,\qquad \delta'=m-u_{\max}.
\]
A block containing an original root of multiplicity \(M\) has weight at least \(M\), so
\[
q u_{\max}\ge M,\qquad
\delta'=m-u_{\max}
 \le m-\left\lceil\frac Mq\right\rceil
 =\left\lfloor\frac{n-M}{q}\right\rfloor
 =\left\lfloor\frac\delta q\right\rfloor.
\tag{6}
\]

Fix \(1\le\ell\le\delta'\). By (6), \(\ell q\le\delta\), so (1) supplies an original root \(a_i\) with \(g_{\ell q,i}=0\). If \(i\in B\), (5) gives \(\widetilde g_{\ell,B}=0\). Hence
\[
\prod_B\widetilde g_{\ell,B}=0
\qquad(1\le\ell\le\delta').
\tag{7}
\]
For \(\ell>\delta'\), choose a block \(B_0\) with \(u_{B_0}=u_{\max}\). The degree of \(\widetilde G_{B_0}\) is
\(\sum_{C\ne B_0}u_C=\delta'\), so
\(\widetilde g_{\ell,B_0}=0\) automatically. Thus (7) in fact holds for every \(1\le\ell\le m-1\).

Therefore:

> **Frobenius zero-cover descent theorem.** Under the characteristic-zero-to-p-adic realization and cluster partition above, the distinct residue blocks, after applying Frobenius \(x\mapsto x^q\), form a Hasse–Casas–Alvero configuration over \(\kappa\), of degree \(m=n/q\) and deficiency \(\delta'\le\lfloor\delta/q\rfloor\). More precisely, every original exact witness at an index \(\ell q\le\delta\) maps to a quotient block witnessing the quotient coefficient at index \(\ell\).

The conclusion includes all quotient indices \(1,\ldots,m-1\), not merely those up to \(\delta'\): the later ones vanish at a maximum-weight quotient block by degree.

## 4. Unique marked centroid block at the first quotient index

For \(\ell=1\), the quotient coefficient at block \(B\) is
\[
\widetilde g_{1,B}
 =\sum_{C\ne B}u_C(\beta_B-\beta_C)
 =m\beta_B-\sum_Cu_C\beta_C.
\tag{8}
\]
The polynomial \(mX-\sum_Cu_C\beta_C\) is a nonconstant linear polynomial in \(\kappa[X]\), because \(p\nmid m\). The quotient zero-cover at index one guarantees that it vanishes at at least one \(\beta_B\). Since the \(\beta_B\) are distinct, it vanishes at exactly one of them.

Consequently, **every** original witness for \(g_{q,i}=0\) lies in this same unique block. This is a uniqueness statement about the residue block, not about the original root label: several original labels may lie in that block.

There is a higher-index version. Define
\[
\Phi_\ell(X):=[z^\ell]\prod_C(1+(X-\beta_C)z)^{u_C}
 \in\kappa[X].
\tag{9}
\]
Then \(\Phi_\ell(\beta_B)=\widetilde g_{\ell,B}\), and
\(\deg\Phi_\ell\le\ell\). Its coefficient of \(X^\ell\) is
\(\binom m\ell\). If \(\binom m\ell\ne0\) in \(\kappa\), then \(\Phi_\ell\) has degree exactly \(\ell\); hence at most \(\ell\) quotient blocks can witness index \(\ell q\). For \(\ell=1\), this recovers the unique block in (8).

This yields a marked cross-prime constraint: for every prime-power divisor \(q\parallel n\), the original marked witness at index \(q\) must lie in the unique block singled out by the \(q\)-cluster quotient. The same original witness labels must satisfy these constraints for every such prime.


## 5. A low-deficiency congruence obstruction

The quotient theorem gives a sharper consequence when \(\delta<2q\). By (6),
\[
1\le\delta'\le\left\lfloor\frac{\delta}{q}\right\rfloor=1,
\]
where the lower bound follows because the quotient has at least two distinct blocks. Thus \(\delta'=1\). A positive integer partition of \(m\) with maximum part \(m-1\) must be exactly \((m-1,1)\), so the quotient has exactly two blocks, of weights \(m-1\) and \(1\).

Let their distinct roots be \(\beta_H,\beta_L\), respectively. Formula (8) gives
\[
\widetilde g_{1,H}=\beta_H-\beta_L\ne0,\qquad
\widetilde g_{1,L}=(m-1)(\beta_L-\beta_H).
\]
The quotient zero-cover at index one therefore forces \(p\mid(m-1)\). We have proved the conditional strengthening
\[
\boxed{\quad n/q\not\equiv1\pmod p\quad\Longrightarrow\quad
       \delta\ge2q.\quad}
\tag{10}
\]
In the exceptional case \(m\equiv1\pmod p\), the pullback of the light quotient block has original total multiplicity exactly \(q\), is disjoint from every root label of maximum multiplicity, and contains every original marked witness for index \(q\). This is a labelled subset-sum condition on the original multiplicity profile, not merely a residue multiplicity condition.

The \(\mathbb F_2\) degree-12 example in the next section has \(q=4\), \(m=3\equiv1\pmod2\), and \(\delta=q\). Its two blocks have original weights \(8\) and \(4\), with the index-4 witness in the light block. Thus the exceptional congruence in (10) is real and the first-residue argument cannot be strengthened to \(\delta\ge2q\) without using additional lift or cross-prime data.

## 6. Exact obstruction: prime-to-p quotient degree does not imply monomiality

It would be tempting to finish by asserting that a Hasse–Casas–Alvero configuration in characteristic \(p\), whose degree \(m\) is prime to \(p\), must be monomial. That assertion is false.

Over \(\mathbb F_2\),
\[
Q(X)=X^3+X=X(X+1)^2
\]
has degree \(3\), prime to \(2\), and is nonmonomial. Its Hasse derivatives are
\[
D^{[1]}Q=X^2+1=(X+1)^2,\qquad
D^{[2]}Q=X.
\]
The first has the common root \(1\), and the second has the common root \(0\). Thus \(Q\) is a nontrivial Hasse–Casas–Alvero polynomial in characteristic \(2\).

The same obstruction occurs as an exact quotient of a degree divisible by the largest prime power:
\[
F(X)=X^{12}+X^4=X^4(X+1)^8\in\mathbb F_2[X].
\]
Its root multiplicities are \(4\) and \(8\), so its deficiency is \(4\), exactly the largest prime power dividing \(12\). By Lucas' theorem, among \(1\le j\le11\) the only nonzero Hasse derivatives are
\[
D^{[4]}F=X^8+1=(X+1)^8,\qquad
D^{[8]}F=X^4.
\]
All other Hasse derivatives in that range are zero. Hence \(F\) is Hasse–Casas–Alvero, and its quotient by \(q=4\) is precisely the nonmonomial degree-three configuration above.

This is a finite-characteristic obstruction only. It is **not** a characteristic-zero Casas–Alvero counterexample and does not contradict the target theorem. It shows exactly why the quotient descent cannot be followed by an unqualified prime-to-\(p\) monomiality claim, and why the exact lift or cross-prime marked-witness equations must still be used.

## 6. What this does and does not close

The descent adds three pieces of information to the existing repository results:

1. It descends the whole zero-cover at multiples of \(q\), not just cluster masses.
2. It forces the original witness at index \(q\) into a unique quotient centroid block.
3. At indices \(\ell q\), it gives an explicit degree-\(\ell\) polynomial whose roots contain all possible quotient witness blocks (when \(\binom m\ell\not\equiv0\pmod p\)).

These constraints can be intersected across the different prime-power divisors of \(n\), retaining the identities of the original witness labels as in `cross_prime_marked_witness_sieve.md`. They do not yet give an unconditional contradiction: the characteristic-\(p\) quotient can itself be nonmonomial, and no general theorem has been proved forcing the unique centroid blocks from different primes, or their higher-index marked blocks, into an impossible common pattern.

**Conclusion:** this is a proved structural descent conditional on the p-adic model-transfer and cluster theorem already recorded in the repository. The unrestricted characteristic-zero zero-cover gap remains open.

## 7. Cross-prime intersection of the same marked witness

The blockwise identity (5) is not restricted to the index \(q\). Fix one global witness label \(i_k\) for every original zero-cover index \(1\le k\le\delta\); this choice is made in the characteristic-zero algebraic incidence system, before choosing any prime. For each exact prime-power divisor \(q=p^a\parallel n\), let \(\Pi_q\) be its block partition, and for \(\ell\ge1\) put
\[
\mathcal W_{q,\ell}
=\{\,i:\ i\text{ lies in a block }B\in\Pi_q
               \text{ with }\Phi_{q,\ell}(\beta_B)=0\,\}.
\tag{11}
\]
Here \(\Phi_{q,\ell}\) is (9) for the quotient associated with \(q\). Then the same original label \(i_k\) satisfies
\[
\boxed{\quad
i_k\in\bigcap_{\substack{q\parallel n\\q\mid k}}
          \mathcal W_{q,k/q}
\quad(1\le k\le\delta).
\quad}
\tag{12}
\]
In particular, whenever the least common multiple of two distinct exact prime powers \(q,s\parallel n\) is at most \(\delta\), the corresponding two candidate block unions must contain a common original root label at that index. If \(\binom{n/q}{k/q}\) and \(\binom{n/s}{k/s}\) are nonzero in their respective residue fields, the two quotient candidate sets use at most \(k/q\) and \(k/s\) blocks, respectively.

There is also a canonical top-tail instance for each \(q\). Let \(\delta'_q\) be the quotient deficiency. By (6), \(q\delta'_q\le\delta\). At quotient index \(\ell=\delta'_q\), the maximum block \(B_{\max}\) cannot witness: its coefficient is the leading coefficient of \(\widetilde G_{B_{\max}}\), a nonzero product of differences of distinct \(\beta\)'s. Hence
\[
i_{q\delta'_q}\in
\bigcup_{B\ne B_{\max}}B,
\qquad
\sum_{B\ne B_{\max}}\sum_{i\in B}m_i=q\delta'_q.
\tag{13}
\]
Thus the top quotient index has a witness in a labelled tail of exactly \(q\delta'_q\) original multiplicity. If two prime-power descents happen to have the same top index,
\(q\delta'_q=s\delta'_s\), the same marked root label lies in both of their exact-mass tails.

For a degree with exactly two distinct prime divisors, the least common multiple of their exact prime powers is \(n\), so no common positive index in (12) is available below \(\delta<n\). This recovers the obstruction already noted in `cross_prime_marked_witness_sieve.md\). With three or more prime divisors, proper pairwise least common multiples can occur; when one is at most \(\delta\), (12) gives an actual same-label intersection condition rather than two unrelated residue-profile tests.

This is an all-degree, all-prime necessary condition. It is not yet contradictory in general: the sets \(\mathcal W_{q,\ell}\) can contain many original labels because a single quotient block may contain many roots. The outstanding step is to bound or characterize these intersections using the exact higher-lift equations, not merely count quotient blocks.


## Red-team obstruction to a naïve higher-index lift

After the deficiency-one quotient \(F(X)=X^{m-1}(X-1)\) is forced, it is tempting to argue that every original witness at an index \(q\ell\), \(\ell\ge2\), must reduce to the heavy residue block, because the derivative order \(m-\ell\) is below the heavy multiplicity \(m-1\). This inference is false: the light root can also witness these quotient derivatives.

For \(1\le\ell<m\), the quotient Hasse derivative is
\[
F^{[m-\ell]}(X)=\binom m\ell X^\ell-
                 \binom{m-1}{\ell-1}X^{\ell-1}.
\]
At the light root \(X=1\), Pascal's identity gives
\[
F^{[m-\ell]}(1)
=\binom m\ell-\binom{m-1}{\ell-1}
=\binom{m-1}{\ell}.
\tag{18}
\]
If \(h=v_p(m-1)\) and \(1\le\ell<p^h\), then
\(\binom{m-1}{\ell}\equiv0\pmod p\): the lower \(h\) base-\(p\) digits of \(m-1\) are zero, whereas \(\ell\) is nonzero in those positions. Thus the light root \(1\) witnesses every such quotient index. The heavy root \(0\) also witnesses them automatically because \(m-\ell<m-1\).

In particular, at quotient index \(2\) (when \(p^h>2\)), **both** residue blocks are possible for the original marked witness at index \(2q\). The quotient cannot tell us that this exact witness is in the heavy block, so the proposed valuation argument that would make its normalized root \(w_{2q}\) nonunit is invalid. An exact lift-level argument must distinguish these two possible marker branches using more than the first residue quotient.

This is an explicit counterexample to the *localization step*, not a characteristic-zero Casas–Alvero counterexample. It is the reason the deficiency spectrum dichotomy (17) cannot by itself be upgraded to \(\delta\ge q p^h\).
