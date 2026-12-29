# Multinomial perturbation bounds for normalized witness systems

**Status:** Direct general p-adic stability lemma; application to an unconditional contradiction remains open.

Choose a sequence of witnesses \(w_1,\dots,w_n\), including \(w_n=0\) if a root has been translated to the origin. Define \(b_0=1\) and
\[
b_m=-\sum_{i<m}\binom mi b_i w_m^{m-i}.
\]
This is the normalized triangular Hasse recurrence. Iterating gives a chain expansion: for each nonempty chain \(0=i_0<i_1<\cdots<i_s=m\), increments \(d_j=i_j-i_{j-1}\), its contribution to \(b_m\) is
\[
(-1)^s\binom m{d_1,\ldots,d_s}\prod_{j=1}^s w_{i_j}^{d_j}.
\]
Hence \(F_w(X)=\sum_{m=0}^n\binom nm b_m X^{n-m}\) is a sum of signed monomials of degree n with full multinomial coefficients \(\binom n{d_1,\ldots,d_s,n-m}\).

Perturb \(w_i=v_i+\epsilon_i\) over an algebraic p-adic field, with integral \(v_i,X\), and all \(v_p(\epsilon_i)\ge\delta\ge0\). Expand each monomial binomially. For a term using perturbation multiplicities \(r_j\le d_j\), let \(\ell=\sum r_j\). Its integer coefficient is divisible by
\[
\frac{n!}{\prod d_j!(n-m)!}\prod_j\binom{d_j}{r_j}
=\binom n\ell \binom{\ell}{(r_j)_j}\binom{n-\ell}{(d_j-r_j)_j,n-m}.
\]
In particular the total perturbation-homogeneous-degree \(\ell\) part has coefficients divisible by \(\binom n\ell\). The same holds if X is also perturbed, with that term included as another exponent. Therefore
\[
v_p(F_w(X)-F_v(X))\ge
\min_{1\le\ell\le n}\bigl[v_p\binom n\ell+\ell\delta\bigr].
\]
There is an analogous inequality for every normalized top degree k, with n replaced by k. If \(p^a\parallel n\) and \(\delta\ge1\), this lower bound is at least \(a+\delta\): \(v_p\binom n\ell\ge a-v_p(\ell)\), and \((\ell-1)\delta\ge v_p(\ell)\).

If the approximant witness labels are binary \(v_i\in\{0,1\}\), then \(F_v(1)=(-1)^{|T|}\beta_n(T)\), descent count of the indices T assigned1. If \(F_w(1)=0\) exactly, the integer descent count must have valuation meeting the same lower bound. The chain expansion also allows heterogeneous depths \(\delta_i\); each term is bounded by the valuation of its split multinomial plus \(\sum r_j\delta_{i_j}\). This is potentially sharper for selected marked witness indices known deeper than the global radius.

This does not imply exact coincidence or an unconditional upper bound on descent-count valuations. A viable continuation is to combine actual recursively refined cluster depths and binary witness assignments and derive incompatibility for a genuine infinite family.


## Heterogeneous coefficient factor and exact influence of one witness

If a perturbation term uses a witness at cut j and positive exponent ℓ, its coefficient contains \(\binom nj\binom j\ell\): split the chain multinomial across its prefix j, then split the witness block via \(\binom ji\binom{j-i}{\ell}=\binom j\ell\binom{j-\ell}i\). Hence
\[
v(\Delta)\ge\min_j\left[v_p\binom nj+\min_{1\le\ell\le j}(v_p\binom j\ell+\ell\delta_j)\right],
\]
with exact anchors omitted. Lower estimate inner min by \(\min_{0\le b\le v_p(j)}(v_p(j)-b+p^b\delta_j)\).

More precisely, change only w_j to v_j. Earlier coefficients unchanged, and \(\Delta b_j=-\sum_{i<j}\binom ji b_i(w_j^{j-i}-v_j^{j-i})\) with sign convention chosen consistently. For k≥j the linear recurrence gives
\[
\Delta b_k=\binom kj\Delta b_j c_{k-j},\qquad
c_0=1,\quad c_t=-\sum_{i<t}\binom ti c_i w_{j+t}^{t-i}.
\]
This follows immediately from \(\binom ki\binom ij=\binom kj\binom{k-j}{i-j}\). Therefore the evaluation influence is exactly
\[
\Delta f_w(1)=\binom nj\Delta b_j\,S_{n-j}(1)
\]
where S is the normalized suffix polynomial determined by later witnesses. A suffix can be highly divisible even when the changed witness is not especially deep in its cluster. Telescoping one-at-a-time changes permits using this additional factor in dyadic marker comparisons.

For the n=3·2^a dyadic z0 branch (see marked_dyadic_mod8_lift.md), specialist reports that marker depths and suffix structure make all perturbations strictly >3, hence the binary descent count divisible16. This is not enough by itself for the next marker: explicit binary word in n=24ℓ,ℓ=2^s, T={3ℓ,4ℓ,7ℓ,16ℓ,22ℓ}, respecting previous opposite markers, yields both new markers ℓ,23ℓ equal0 and β_n(T) divisible16 (exact checked ℓ=1,2,4,8). Additional geometry or higher-order equations needed; do not assume a binary-only induction.

**Audit correction (05:22):** The earlier binary word T={3ℓ,4ℓ,7ℓ,16ℓ,22ℓ} was mis-evaluated; at ℓ=1 its f_binary(1)=−16028597580424≡8 mod16, not0, and weighted expansion excludes it under the specified cluster bounds. A corrected simpler candidate T={4ℓ,16ℓ,22ℓ} satisfies the same old marker bits and passes the exact mod16 recurrence at ℓ=1; specialist checking all scales. Do not use the prior word as a mod16-surviving obstruction. Neither word is an actual CA counterexample.
