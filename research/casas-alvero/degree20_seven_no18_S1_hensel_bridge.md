# Degree 20, seven-support S1: second-order calculation and Hensel bridge

**Status:** exact finite-field arithmetic for one conditional second-order branch. This note does not claim an unconditional exclusion of S1.

Let
\[
S_1=(3,4,10,12,14,15,19),\qquad \pi=19.
\]
The script `degree20_seven_no18_S1_nonzero_audit.py` works with the six normalized witness-displacement coordinates in support order
\[
(a,b,c,d,e,f).
\]

## What the finite calculation verifies

The script checks the degree-14 modulus by the Rabin criterion, constructs
\(K=\mathbb F_{19^{14}}\), and splits
\[
P_0(Z)=Z^{17}+Z-2
\]
into its 17 distinct nonzero roots in \(K\). It verifies
\[
P_0'(u)=17u^{16}+1\ne0
\]
at every such root.

With each coordinate in \(\{0\}\cup\{u:P_0(u)=0\}\), exhaustive evaluation of the first centroid equation
\[
14a+12c+12d=0
\]
gives exactly the 18 triples \((a,c,d)=(u,u,u)\), including \(u=0\).

The normalized centroid expression \(G=f(1)/19\), expanded by total degree in the witness displacements, has first two homogeneous parts modulo 19
\[
G_1=14a+12c+12d
\]
and
\[
G_2=14a^2+8b^2+3ab+c^2+11ac+16ad+2cd+f^2+17ef.
\]
For the nonzero chart \(a=c=d=u\ne0\), the script checks all
\[
17\cdot18^3=99,144
\]
assignments of \((u,b,e,f)\), with \(b,e,f\) independently chosen from the same 18-element set, and verifies \(G_2\ne0\) in every case. This is an exact finite-field statement; the script asserts the field, root count, centroid fibre, Taylor coefficients, and final count.

The total-degree truncation is intentional: if the actual witness displacements are \(\pi\) times integral coordinates, terms of total degree at least three contribute only at order \(\pi^3\). They do not enter the order-\(\pi^2\) coefficient.

## The exact Hensel uniqueness lemma needed

Let \(\mathcal O\) be a discrete valuation ring with maximal ideal \(\mathfrak m\), residue field \(k\), and fraction field of characteristic zero. Let \(F\in\mathcal O[T]\), and let \(x,y\in\mathcal O\) satisfy
\[
F(x)=F(y)=0,\qquad \bar x=\bar y=u,\qquad \overline{F'}(u)\ne0.
\]
Then \(x=y\).

Indeed, write
\[
F(X)-F(Y)=(X-Y)Q(X,Y)
\]
with \(Q\in\mathcal O[X,Y]\). Modulo \(\mathfrak m\),
\(Q(u,u)=\overline{F'}(u)\ne0\), so \(Q(x,y)\) is a unit. Since
\((x-y)Q(x,y)=0\) in a domain, \(x=y\).

Consequently, if the actual witness roots represented by \(a,c,d\) are roots of **one and the same** integral local root polynomial \(F\), their normalized coordinates reduce to the same nonzero root \(u\) of \(P_0\), and \(\bar F=P_0\), then their exact lifts coincide. Their first corrections are therefore equal, say \(v\). The correction to the linear part is
\[
14v+12v+12v=38v=0\pmod{19},
\]
and the coefficients of \(b,e,f\) in \(G_1\) are zero. Under precisely these hypotheses, no first Hensel correction contributes to the order-\(19^2\) centroid equation, so the computed nonzero \(G_2\) would exclude the nonzero-\(a\) chart.

## The remaining bridge (not established by this script)

The script verifies that \(P_0\) is separable and performs the finite-field enumeration. It does **not** construct the common integral local polynomial \(F\), prove that its reduction is \(P_0\), or identify each of the three characteristic-zero witness roots with a root of that same \(F\) in the same scaled chart.

That identification is the critical characteristic-zero obligation. It must be derived from the actual normalized polynomial and its Newton polygon / root-cluster factorization, not inferred merely because three independently recorded residue coordinates happen to equal \(u\). If an existing normalization lemma supplies this common-polynomial correspondence, the proof should cite it explicitly and verify that all three witnesses lie in its domain. Otherwise the Hensel cancellation remains conditional.

The chart \(a=0\) is not treated here. Neither this calculation nor the conditional nonzero-chart argument settles the seven-support case or degree 20.

## Reproduction

\x60\x60\x60sh
python3 research/casas-alvero/degree20_seven_no18_S1_nonzero_audit.py
\x60\x60\x60
