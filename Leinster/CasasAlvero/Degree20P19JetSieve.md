# Degree 20: the 19-adic first-jet support sieve

**Status:** exact necessary-condition sieve, not a full Casas–Alvero exclusion. It is self-contained apart from the valuation-and-integrality lemma proved in [Degree20CentroidSimpleRoot.md](Degree20CentroidSimpleRoot.md). The reproducible enumerator uses integer arithmetic modulo 19 only.

## 1. Set-up

Let \(P\) be a hypothetical nontrivial degree-20 Casas–Alvero polynomial, in the centroid-centred monic normal form
\[
P(X)=X^{20}+\sum_{j\in S}a_jX^j,\qquad
S\subseteq\{1,\ldots,18\}.
\]
The centroid-simple-root proposition in [Degree20CentroidSimpleRoot.md](Degree20CentroidSimpleRoot.md) gives \(a_1\ne0\), so \(1\in S\).

Since \(P\) and \(P^{[1]}\) have a common root, choose \(\beta\) with
\[
P(\beta)=P^{[1]}(\beta)=0.
\]
Because \(P^{[1]}(0)=a_1\ne0\), we have \(\beta\ne0\). Thus \(\beta\) is a repeated root; write \(M\ge2\) for its multiplicity.

We use the 19-adic valuation-and-integrality lemma from the centroid note, but retain the first-order coefficient information that was discarded in the simple-root argument.

## 2. Normalisation and the congruence \(Q=X^{20}-X+19R\)

Translate \(\beta\) to zero and apply the valuation-and-integrality lemma at \(p=19\). In the resulting number field, choose a valuation above 19 and scale a root of minimum valuation to 1. The lemma shows that all roots and all derivative witnesses are integral, and that the reduction of the scaled polynomial is
\[
X^{20}(X-1)=X^{19}(X-1).
\]
The centroid is also a root and reduces to 1. As the root 1 has multiplicity exactly one in this reduction, it is the unique root reducing to 1. Consequently the scaled root is the centroid itself. Since the original polynomial was centred and the chosen repeated root was \(\beta\), the scaling factor is \(-\beta\).

Put
\[
Q(Y)=\beta^{-20}P(\beta Y),\qquad g(X)=Q(1-X).
\]
Then \(Q\) is integral, has centroid zero, has a repeated root at \(Y=1\), and has the same coefficient support \(S\). The polynomial \(g\) is Casas–Alvero, all its roots and chosen witnesses are integral, and \(X=0\) is a root of multiplicity \(M\).

Write its integral binomial normal form as
\[
g(X)=\sum_{i=0}^{20}\binom{20}{i}b_iX^i,
\qquad b_i\in\mathcal O,
\]
where \(\mathcal O\) is the valuation ring. The integrality lemma supplies \(b_i\in\mathcal O\). Since zero is a root of multiplicity at least two, \(b_0=b_1=0\). The centroid of \(g\) is 1, and
\[
g^{[19]}(X)=20(X+b_{19}),
\]
so \(b_{19}=-1\). Therefore
\[
g(X)=X^{20}-20X^{19}
+\sum_{i=2}^{18}\binom{20}{i}b_iX^i.
\]

For \(2\le i\le18\), \(19\mid\binom{20}{i}\). Also, in characteristic 19,
\[
(1-Y)^{20}-20(1-Y)^{19}
\equiv (1-Y)^{20}-(1-Y)^{19}
\equiv Y^{20}-Y.
\]
The first congruence uses \(20\equiv1\pmod{19}\); the second is the Frobenius identity \((1-Y)^{19}=1-Y^{19}\). Substituting \(1-Y\) into the displayed expression for \(g\) gives
\[
\boxed{Q(Y)=Y^{20}-Y+19R(Y)}
\]
for some \(R\in\mathcal O[Y]\) of degree at most 18.

Moreover, the coefficient support of \(R\) is contained in \(S\). Indeed, for \(2\le j\le18\), the coefficient of \(Y^j\) in \(Y^{20}-Y\) is zero, so the coefficient of \(R\) at \(j\) is the coefficient of \(Q\) divided by 19; it vanishes whenever \(j\notin S\). The constant and degree-19 coefficients vanish as well. The only other potentially nonzero coefficient is the degree-one coefficient, and \(1\in S\).

## 3. Every active witness reduces to 1

We have
\[
\overline Q(Y)=Y^{20}-Y=Y(Y-1)^{19}.
\]
All roots of \(Q\) are integral. Hence exactly one root, counted with multiplicity, reduces to zero; it is the known simple root \(Y=0\). For \(i\in S\), the coefficient of \(Y^i\) in \(Q\) is \(a_i\beta^{i-20}\ne0\), so
\[
Q^{[i]}(0)\ne0.
\]
Thus a common root of \(Q\) and \(Q^{[i]}\) cannot be zero. Every active witness \(\theta_i\) therefore satisfies
\[
\overline{\theta_i}=1.
\]

The repeated root itself is \(Y=1\), with multiplicity \(M\). In particular,
\[
Q(1)=0,\qquad Q^{[i]}(1)=0\quad(1\le i<M).
\]
The first identity gives \(R(1)=0\). The order-one identity gives
\[
0=Q^{[1]}(1)=20-1+19R^{[1]}(1),
\qquad\text{so}\qquad R^{[1]}(1)=-1.
\]

For \(2\le i\le18\), put
\[
c_i=\frac1{19}\binom{20}{i}\pmod{19},
\qquad c_1=1.
\]
If \(i\in S\), the witness equation \(Q^{[i]}(\theta_i)=0\), divided by 19 and reduced modulo the maximal ideal, gives
\[
\overline{R^{[i]}(1)}=-c_i.
\]
If \(i<M\), the exact repeated-root equation \(Q^{[i]}(1)=0\) gives the same congruence, including when \(i\notin S\).

Let \(r_j\) be the residue of the coefficient of \(Y^j\) in \(R\), for \(j\in S\). Since the coefficient support of \(R\) is contained in \(S\), the necessary conditions are
\[
\boxed{\sum_{j\in S}r_j=0}
\]
and
\[
\boxed{\sum_{\substack{j\in S\\j\ge i}}
\binom ji r_j=-c_i\quad\text{in }\mathbb F_{19}
\quad\text{for every }i\in S\text{ or }1\le i<M.}
\]
These equations are valid in the residue field of the chosen valuation, which may be an extension of \(\mathbb F_{19}\). Their coefficient matrix and right-hand side lie in \(\mathbb F_{19}\), and the triangular equations have a unique solution there. Thus consistency can be decided entirely over \(\mathbb F_{19}\).

## 4. Exact triangular sieve

For \(M=2\), the equations indexed by \(i\in S\) determine the coefficients uniquely by descending substitution:
\[
r_i=-c_i-\sum_{\substack{j\in S\\j>i}}\binom ji r_j
\pmod{19},\qquad i\in S.
\]
A support survives this first-jet sieve only if the final sum \(\sum_{j\in S}r_j\) is zero.

For a proposed multiplicity \(M>2\), retain the same equations at supported indices and add the consistency equations at every missing index \(i<M\). The script checks all \(M=2,\ldots,19\). The admissible values form an initial interval \(2,\ldots,M_{\max}\), when nonempty.

The enumerator is [degree20_p19_jet_sieve.py](degree20_p19_jet_sieve.py). It uses only exact integer arithmetic. Its survivors-only output is the full list of support sets and multiplicity ranges that pass this necessary test.

## 5. Enumeration

The number of supports of size \(k\) containing 1 is \(\binom{17}{k-1}\). The table records how many pass the \(M=2\) sieve.

| Support size \(k\) | Before sieve | Survive |
|---:|---:|---:|
| 1 | 1 | 0 |
| 2 | 17 | 0 |
| 3 | 136 | 4 |
| 4 | 680 | 25 |
| 5 | 2,380 | 122 |
| 6 | 6,188 | 302 |
| 7 | 12,376 | 622 |
| 8 | 19,448 | 997 |
| 9 | 24,310 | 1,268 |
| 10 | 24,310 | 1,268 |
| 11 | 19,448 | 997 |
| 12 | 12,376 | 622 |
| 13 | 6,188 | 302 |
| 14 | 2,380 | 122 |
| 15 | 680 | 25 |
| 16 | 136 | 4 |
| 17 | 17 | 0 |
| 18 | 1 | 0 |
| **Total** | **131,072** | **6,680** |

In particular, among the 2,380 supports of size five, only 122 survive. The multiplicity refinement further gives:

| Support size | \(M_{\max}\) | Number of supports |
|---:|---:|---:|
| 5 | 2 | 85 |
| 5 | 3 | 23 |
| 5 | 4 | 12 |
| 5 | 5 | 2 |
| 6 | 2 | 207 |
| 6 | 3 | 64 |
| 6 | 4 | 25 |
| 6 | 5 | 4 |
| 6 | 6 | 2 |

Thus this necessary condition alone shows that a size-five support can only occur with the repeated order-one witness having multiplicity at most five, and a size-six support can only occur with multiplicity at most six. It does not show that any of the surviving supports actually occurs.

## 6. What remains

This is a finite necessary-condition sieve, not an exclusion of the surviving supports and not a proof of degree 20. It does not replace the support-four resultant analysis, nor does it rely on the external \(M\le6\) preprint bound.

The immediate next target is the 122 surviving support-five sets. For each one, use the normalized order-one witness and an endpoint witness to reduce the coefficient equations, then eliminate the remaining free coefficient parameters with exact resultants or certified Gröbner bases. The multiplicity profile above may split this computation into smaller cases.

The CI workflow [cas-alvero-degree20-p19-jet-sieve.yml](../../.github/workflows/cas-alvero-degree20-p19-jet-sieve.yml) reruns the entire enumeration and uploads the 6,680-row CSV of surviving supports.
