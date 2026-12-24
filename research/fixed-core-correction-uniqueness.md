# Uniqueness of the cyclic correction for the fixed 46,683-order core

Let
\[
H=(C_7\times C_{13}\times C_{19})\rtimes C_{27}
\]
be the core used in the 38,886,939-order candidate. Its normal-subgroup
sum and order are
\[
D(H)=75803,\qquad |H|=46683.
\]
A cyclic correction factor \(C_n\) can make \(H\times C_n\) Leinster
only if
\[
\frac{\sigma(n)}n=\frac{2|H|}{D(H)}
=\frac{1026}{833}.
\]

The existing construction uses \(n=833=7^2\cdot17\), for which
\[
\sigma(833)=57\cdot18=1026.
\]

## There is no larger cyclic correction for this fixed core

Suppose \(\sigma(n)/n=1026/833\). Since the fraction is reduced,
\(833\mid n\). Write \(n=\prod_p p^{e_p}\). Multiplicativity gives
\[
\frac{\sigma(n)}n
=\prod_{p\mid n}
\left(1+\frac1p+\cdots+\frac1{p^{e_p}}\right).
\]
The condition \(833\mid n\) forces \(e_7\ge2\) and \(e_{17}\ge1\).
For each fixed prime \(p\), the local factor
\[
I_p(e)=1+p^{-1}+\cdots+p^{-e}
\]
is strictly increasing in \(e\), and every newly introduced prime
contributes a factor strictly greater than one. Therefore
\[
\frac{\sigma(n)}n
\ge I_7(2)I_{17}(1)
=\frac{57}{49}\frac{18}{17}
=\frac{1026}{833},
\]
with equality only if \(e_7=2\), \(e_{17}=1\), and no other prime
divides \(n\). Hence \(n=833\).

So the known correction is the **unique cyclic correction** for this
fixed core. This is stronger than a bounded search: it rules out all
larger cyclic corrections without any computational cutoff.

## Consequence for the infinitude strategy

The 38,886,939-order example cannot be inflated to an infinite family by
keeping this core fixed and replacing \(C_{833}\) with a larger cyclic
group. A successful extension must change the core, use a noncyclic
correction group with the same normal-subgroup ratio, or use a genuinely
different construction.

This uniqueness result is only about cyclic correction factors. It does
not rule out noncyclic correction groups of the same ratio, nor does it
rule out varying the semidirect-product core.
