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
