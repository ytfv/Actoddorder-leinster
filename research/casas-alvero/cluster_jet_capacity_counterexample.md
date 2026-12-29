# Exact obstruction to a naive cluster-capacity strengthening

**Status:** Exact p-adic configuration satisfying the Frobenius-quotient and Hasse–CA residue conditions, but violating the proposed first-residue jet-count strengthening. This is **not** a characteristic-zero Casas–Alvero counterexample.

## The proposed intermediate step

The rootwise Euler–beta theorem proves that if an actual nonzero root \(\alpha\) of \(Q\) has multiplicity \(m\), then at least \(m\) of
\[
H_jR(\alpha),\qquad 0\le j<\delta,\qquad
R=H_Mf,\quad f=X^MQ,
\]
are nonzero in characteristic zero.

A tempting strengthening was:

> If a nonzero p-adic residue cluster has total multiplicity \(W\), then after dividing the jets \(H_jR(\alpha)\) by their common p-adic valuation, at least \(W\) of the lower jets should remain nonzero in the residue field.

This is false even in the exceptional quotient setting relevant to the branch.

## The exact configuration

Work over \(\mathbb Q_2\), with
\[
n=10,\qquad p=2,\qquad q=2,\qquad N=n/q=5,
\]
and take
\[
f(X)=X^4(X-2)^4(X-1)^2.
\]
The maximum root multiplicity is \(M=4\), so \(\delta=6\). The roots and multiplicities are
\[
0^{(4)},\qquad 2^{(4)},\qquad 1^{(2)}.
\]
All roots are integral. The two residue clusters modulo \(2\) have masses \(8\) and \(2\), both divisible by \(q\). The nonzero cluster \(C=\{1\}\) has mass
\[
W=2.
\]

Reduction modulo \(2\) gives
\[
\bar f=X^8(X-1)^2=S(X)^2,\qquad
S(X)=X^4(X-1)=X^5-X^4
\]
over \(\mathbb F_2\). The quotient \(S\) is a nontrivial Hasse–Casas–Alvero polynomial of degree \(5\):
\[
H_1S=X^4,\qquad H_2S=0,\qquad
H_3S=0,\qquad H_4S=X-1.
\]
Every proper Hasse derivative therefore has a common root with \(S\). This is precisely the exceptional \(N\equiv1\pmod2\), deficiency-one quotient pattern.

## Exact jet calculation

Anchor the maximum-multiplicity root at zero and write
\[
Q(X)=(X-2)^4(X-1)^2,\qquad R=H_4f.
\]
At the light-cluster root \(\alpha=1\), put \(T=X-1\). Then
\[
Q(1+T)=(T-1)^4T^2
=T^2-4T^3+6T^4-4T^5+T^6.
\]
Thus
\[
x_i:=H_iQ(1)=
(0,0,1,-4,6,-4,1)
\qquad (0\le i\le6).
\]

The exact integer Pascal transform (20) gives
\[
\frac{H_jR(1)}{\binom{4+j}{4}}
=\sum_{h=0}^{6-j}\binom4h x_{j+h}.
\]
Evaluating these seven sums yields
\[
\bigl(H_jR(1)\bigr)_{j=0}^{6}
=(-4,\ 0,\ 90,\ 0,\ -280,\ 0,\ 210).
\]
For the lower jets \(j=0,\ldots,5\), the minimum finite 2-adic valuation is \(1\), attained at \(j=2\). Dividing all lower jets by \(2\) and reducing modulo \(2\) gives
\[
\boxed{(0,\ 0,\ 1,\ 0,\ 0,\ 0).}
\]
There is exactly **one** nonzero normalized lower jet, although the residue cluster mass is \(W=2\).

The ordinary characteristic-zero rootwise theorem is not violated: among the lower jets, the values at \(j=0,2,4\) are all nonzero over \(\mathbb Q_2\), so there are three nonzero jets. The failure is specifically in trying to turn that support count into a lower bound on the number of *unit* jets after p-adic normalization.

## Consequence for the proof strategy

This example satisfies all of the following structural data:

1. \(q=2\) is the exact prime-power divisor of \(n=10\);
2. the reduction is a Frobenius square \(\bar f=S^2\);
3. the quotient \(S\) is itself nontrivial Hasse–CA;
4. the nonzero residue cluster has total mass \(W=q=2\);
5. the maximum-multiplicity root is anchored in the other cluster.

Nevertheless, the first-residue jet support has size one. Therefore a block-level theorem of the form “cluster mass \(W\) forces at least \(W\) unit jets” cannot be the missing ingredient.

The valid information remains the full valuation vector
\[
v_2(H_0R(1))=2,\quad
v_2(H_2R(1))=1,\quad
v_2(H_4R(1))=3,
\]
with the other lower jets zero. Any successful cluster inequality must use these unequal valuations, the exact Pascal transform, and the actual marked zero indices together. The valuation-sensitive tail cancellation (22)–(23) in reduced_euler_beta_witness_capacity.md remains a viable formulation; replacing it by a plain residue-support count is now ruled out by this example.

Again, \(f\) is only a p-adic test configuration for an intermediate lemma. It is **not** a Casas–Alvero polynomial in characteristic zero, and no counterexample to the conjecture is claimed.
